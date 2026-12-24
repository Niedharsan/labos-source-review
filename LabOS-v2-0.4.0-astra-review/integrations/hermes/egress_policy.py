from __future__ import annotations

import logging
import re
import urllib.request as urllib_request
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from enum import StrEnum
from functools import wraps
from ipaddress import ip_address
from typing import Any, Callable, Iterable, Iterator, Mapping
from urllib.parse import parse_qs, urlparse
from urllib.request import Request, urlopen as _stdlib_urlopen

import httpx


logger = logging.getLogger(__name__)


class EgressClass(StrEnum):
    """Universal outbound-data classes used across LabOS molecular runtime."""

    NONE = "none"
    METADATA_QUERY = "metadata_query"
    PUBLIC_ACCESSION_FETCH = "public_accession_fetch"
    EXACT_SEQUENCE_EGRESS = "exact_sequence_egress"
    FILE_EGRESS = "file_egress"
    EXTERNAL_ACTION = "external_action"


class EgressPolicyError(PermissionError):
    pass


@dataclass(frozen=True)
class EgressPolicy:
    allowed_classes: frozenset[EgressClass]
    allowed_hosts: frozenset[str] | None = None
    source: str = "server_default"

    def public(self) -> dict[str, Any]:
        return {
            "allowed_classes": sorted(item.value for item in self.allowed_classes),
            "allowed_hosts": sorted(self.allowed_hosts) if self.allowed_hosts is not None else None,
            "source": self.source,
        }


@dataclass(frozen=True)
class EgressDecision:
    allowed: bool
    required_classes: tuple[str, ...]
    destination_host: str | None
    operation: str
    policy_source: str
    local_destination: bool

    def public(self) -> dict[str, Any]:
        return {
            "allowed": self.allowed,
            "required_classes": list(self.required_classes),
            "destination_host": self.destination_host,
            "operation": self.operation,
            "policy_source": self.policy_source,
            "local_destination": self.local_destination,
        }


_DEFAULT_ALLOWED = frozenset(
    {
        EgressClass.NONE,
        EgressClass.METADATA_QUERY,
        EgressClass.PUBLIC_ACCESSION_FETCH,
        EgressClass.EXACT_SEQUENCE_EGRESS,
        EgressClass.EXTERNAL_ACTION,
    }
)
_CURRENT_POLICY: ContextVar[EgressPolicy | None] = ContextVar(
    "labos_current_egress_policy", default=None
)
_CURRENT_OPERATION: ContextVar[str] = ContextVar(
    "labos_current_egress_operation", default="unspecified"
)

# Long uninterrupted IUPAC DNA/RNA strings are treated conservatively as exact
# molecular sequence. This catches primers/guides as well as longer constructs
# without inspecting or logging the sequence itself.
_SEQUENCE_TOKEN = re.compile(r"(?i)(?<![A-Za-z])[ACGTURYSWKMBDHVN]{18,}(?![A-Za-z])")

# Keep immutable references before installing process-wide guards.
_ORIGINAL_HTTPX_METHODS: dict[str, Callable[..., Any]] = {
    name: getattr(httpx, name)
    for name in ("get", "post", "put", "patch", "delete")
}
_HTTPX_GUARD_INSTALLED = False
_URLLIB_GUARD_INSTALLED = False


def _parse_class_values(value: Any) -> frozenset[EgressClass] | None:
    if value is None:
        return None
    if isinstance(value, str):
        raw_values = [item.strip() for item in value.split(",") if item.strip()]
    elif isinstance(value, Iterable) and not isinstance(value, (bytes, bytearray, Mapping)):
        raw_values = [str(item).strip() for item in value if str(item).strip()]
    else:
        raise ValueError("Egress classes must be a comma-separated string or list.")
    parsed: set[EgressClass] = {EgressClass.NONE}
    for item in raw_values:
        try:
            parsed.add(EgressClass(item))
        except ValueError as exc:
            allowed = ", ".join(member.value for member in EgressClass)
            raise ValueError(f"Unknown egress class {item!r}; allowed values: {allowed}.") from exc
    return frozenset(parsed)


def _parse_hosts(value: Any) -> frozenset[str] | None:
    if value is None:
        return None
    if isinstance(value, str):
        values = [item.strip().lower() for item in value.split(",") if item.strip()]
    elif isinstance(value, Iterable) and not isinstance(value, (bytes, bytearray, Mapping)):
        values = [str(item).strip().lower() for item in value if str(item).strip()]
    else:
        raise ValueError("Egress hosts must be a comma-separated string or list.")
    return frozenset(values) if values else None


def server_egress_policy() -> EgressPolicy:
    from app.config import settings

    configured = _parse_class_values(
        getattr(settings, "molecular_egress_allowed_classes", None)
    )
    hosts = _parse_hosts(getattr(settings, "molecular_egress_allowed_hosts", None))
    return EgressPolicy(
        allowed_classes=configured or _DEFAULT_ALLOWED,
        allowed_hosts=hosts,
        source="server_default",
    )


def resolve_request_egress_policy(action_payload: Mapping[str, Any] | None) -> EgressPolicy:
    """Resolve one request policy; request data may restrict but never elevate it."""

    server = server_egress_policy()
    payload = dict(action_payload or {})
    requested_classes = _parse_class_values(
        payload.get("egress_allowed_classes", payload.get("_egress_allowed_classes"))
    )
    requested_hosts = _parse_hosts(
        payload.get("egress_allowed_hosts", payload.get("_egress_allowed_hosts"))
    )

    allowed_classes = server.allowed_classes
    source = server.source
    if requested_classes is not None:
        allowed_classes = frozenset(server.allowed_classes.intersection(requested_classes))
        allowed_classes = frozenset({*allowed_classes, EgressClass.NONE})
        source = "server_intersect_request"

    allowed_hosts = server.allowed_hosts
    if requested_hosts is not None:
        if allowed_hosts is None:
            allowed_hosts = requested_hosts
        else:
            allowed_hosts = frozenset(
                host for host in requested_hosts if _host_allowed(host, allowed_hosts)
            )
        source = "server_intersect_request"

    return EgressPolicy(
        allowed_classes=allowed_classes,
        allowed_hosts=allowed_hosts,
        source=source,
    )


@contextmanager
def egress_scope(policy: EgressPolicy, *, operation: str) -> Iterator[None]:
    policy_token = _CURRENT_POLICY.set(policy)
    operation_token = _CURRENT_OPERATION.set(str(operation or "unspecified"))
    try:
        yield
    finally:
        _CURRENT_OPERATION.reset(operation_token)
        _CURRENT_POLICY.reset(policy_token)


def current_egress_policy() -> EgressPolicy:
    return _CURRENT_POLICY.get() or server_egress_policy()


def destination_is_local(destination: str) -> bool:
    parsed = urlparse(str(destination or ""))
    host = (parsed.hostname or "").strip().lower()
    if not host:
        return parsed.scheme in {"", "file", "unix", "scripted"}
    if host == "localhost":
        return True
    try:
        return ip_address(host).is_loopback
    except ValueError:
        return False


def _host_allowed(host: str, allowed_hosts: frozenset[str]) -> bool:
    candidate = str(host or "").strip().lower()
    for pattern in allowed_hosts:
        normalized = str(pattern).strip().lower()
        if not normalized:
            continue
        if normalized == candidate:
            return True
        if normalized.startswith("*.") and (
            candidate == normalized[2:] or candidate.endswith(normalized[1:])
        ):
            return True
    return False


def _contains_exact_sequence(value: Any, *, depth: int = 0) -> bool:
    if depth > 12 or value is None:
        return False
    if isinstance(value, str):
        return bool(_SEQUENCE_TOKEN.search(value))
    if isinstance(value, (bytes, bytearray)):
        try:
            return bool(_SEQUENCE_TOKEN.search(bytes(value).decode("ascii", errors="ignore")))
        except Exception:
            return False
    if isinstance(value, Mapping):
        return any(_contains_exact_sequence(item, depth=depth + 1) for item in value.values())
    if isinstance(value, (list, tuple, set, frozenset)):
        return any(_contains_exact_sequence(item, depth=depth + 1) for item in value)
    return False


def _required_classes(
    *,
    base_class: EgressClass,
    destination: str,
    payload: Any = None,
    files: Any = None,
    relay_external: bool = False,
) -> tuple[bool, frozenset[EgressClass]]:
    local = destination_is_local(destination) and not relay_external
    if local:
        return True, frozenset({EgressClass.NONE})

    required: set[EgressClass] = {base_class}
    if _contains_exact_sequence(payload):
        required.add(EgressClass.EXACT_SEQUENCE_EGRESS)
    if files not in (None, {}, [], ()):
        required.add(EgressClass.FILE_EGRESS)
    return False, frozenset(required)


def enforce_egress(
    *,
    destination: str,
    egress_class: EgressClass | str,
    operation: str | None = None,
    payload: Any = None,
    files: Any = None,
    relay_external: bool = False,
    policy: EgressPolicy | None = None,
) -> EgressDecision:
    klass = egress_class if isinstance(egress_class, EgressClass) else EgressClass(str(egress_class))
    active = policy or current_egress_policy()
    local, required = _required_classes(
        base_class=klass,
        destination=destination,
        payload=payload,
        files=files,
        relay_external=relay_external,
    )
    parsed = urlparse(str(destination or ""))
    host = parsed.hostname or None
    op = str(operation or _CURRENT_OPERATION.get() or "unspecified")

    missing = sorted(item.value for item in required if item not in active.allowed_classes)
    host_blocked = bool(
        not local
        and active.allowed_hosts is not None
        and host
        and not _host_allowed(host, active.allowed_hosts)
    )
    allowed = not missing and not host_blocked
    decision = EgressDecision(
        allowed=allowed,
        required_classes=tuple(sorted(item.value for item in required)),
        destination_host=host,
        operation=op,
        policy_source=active.source,
        local_destination=local,
    )

    if logger.isEnabledFor(logging.INFO):
        logger.info(
            "labos_egress allowed=%s operation=%s host=%s classes=%s policy=%s",
            decision.allowed,
            decision.operation,
            decision.destination_host or "local",
            ",".join(decision.required_classes),
            decision.policy_source,
        )

    if not allowed:
        reasons: list[str] = []
        if missing:
            reasons.append("blocked classes: " + ", ".join(missing))
        if host_blocked:
            reasons.append(f"destination host {host!r} is outside the configured allowlist")
        raise EgressPolicyError(
            f"Outbound operation {op!r} was blocked by the central LabOS egress policy ({'; '.join(reasons)})."
        )
    return decision


def _configured_relay(url: str) -> bool:
    """Treat a configured local pass-through as external even on loopback."""

    try:
        from app.config import settings

        relay = str(getattr(settings, "crispr_agent_hermes_proxy_base_url", "") or "").rstrip("/")
    except Exception:
        relay = ""
    return bool(relay and str(url).startswith(relay))


def _generic_http_class(method: str) -> EgressClass:
    return EgressClass.METADATA_QUERY if str(method).upper() in {"GET", "HEAD", "OPTIONS"} else EgressClass.EXTERNAL_ACTION


def _generic_urlopen_class(destination: str, method: str) -> EgressClass:
    if str(method).upper() not in {"GET", "HEAD", "OPTIONS"}:
        return EgressClass.EXTERNAL_ACTION
    parsed = urlparse(destination)
    host = (parsed.hostname or "").casefold()
    path = parsed.path.casefold()
    query = parse_qs(parsed.query)
    if "/sequence/" in path:
        return EgressClass.PUBLIC_ACCESSION_FETCH
    if host.endswith("eutils.ncbi.nlm.nih.gov") and any(
        str(value).casefold() == "nuccore" for value in query.get("db", [])
    ):
        return EgressClass.PUBLIC_ACCESSION_FETCH
    if host == "raw.githubusercontent.com":
        return EgressClass.PUBLIC_ACCESSION_FETCH
    return EgressClass.METADATA_QUERY


def install_httpx_egress_guard() -> None:
    """Install process-wide top-level HTTP/URL guards.

    Scientific ``httpx.Client`` calls keep explicit semantic classes at their
    adapters. Top-level provider calls and stdlib URL fetches are intercepted so
    no direct transport silently bypasses central egress policy.
    """

    global _HTTPX_GUARD_INSTALLED, _URLLIB_GUARD_INSTALLED
    if not _HTTPX_GUARD_INSTALLED:
        for name, original in _ORIGINAL_HTTPX_METHODS.items():
            method = name.upper()

            @wraps(original)
            def guarded(url: str, *args: Any, __method: str = method, __original: Callable[..., Any] = original, **kwargs: Any) -> Any:
                enforce_egress(
                    destination=str(url),
                    egress_class=_generic_http_class(__method),
                    operation=f"httpx_{__method.lower()}",
                    payload={
                        "params": kwargs.get("params"),
                        "json": kwargs.get("json"),
                        "data": kwargs.get("data"),
                        "content": kwargs.get("content"),
                    },
                    files=kwargs.get("files"),
                    relay_external=_configured_relay(str(url)),
                )
                return __original(url, *args, **kwargs)

            setattr(httpx, name, guarded)
        _HTTPX_GUARD_INSTALLED = True

    if not _URLLIB_GUARD_INSTALLED:
        @wraps(_stdlib_urlopen)
        def guarded_urlopen_global(url: Request | str, *args: Any, **kwargs: Any) -> Any:
            destination = url.full_url if isinstance(url, Request) else str(url)
            method = url.get_method() if isinstance(url, Request) else "GET"
            payload = url.data if isinstance(url, Request) else None
            enforce_egress(
                destination=destination,
                egress_class=_generic_urlopen_class(destination, method),
                operation="urllib_urlopen",
                payload=payload,
                relay_external=_configured_relay(destination),
            )
            return _stdlib_urlopen(url, *args, **kwargs)

        urllib_request.urlopen = guarded_urlopen_global
        _URLLIB_GUARD_INSTALLED = True


def guarded_httpx_request(
    method: str,
    url: str,
    *,
    egress_class: EgressClass | str,
    operation: str,
    client: Any = None,
    transport: Callable[..., Any] | None = None,
    relay_external: bool = False,
    **kwargs: Any,
) -> Any:
    payload = {
        "params": kwargs.get("params"),
        "json": kwargs.get("json"),
        "data": kwargs.get("data"),
        "content": kwargs.get("content"),
    }
    enforce_egress(
        destination=url,
        egress_class=egress_class,
        operation=operation,
        payload=payload,
        files=kwargs.get("files"),
        relay_external=relay_external,
    )

    if client is not None:
        request_method = getattr(client, str(method).lower(), None)
        if callable(request_method):
            return request_method(url, **kwargs)
        return client.request(method, url, **kwargs)
    if transport is not None:
        return transport(url, **kwargs)
    return httpx.request(method, url, **kwargs)


def guarded_urlopen(
    request: Request | str,
    *,
    egress_class: EgressClass | str,
    operation: str,
    timeout: float | int | None = None,
    opener: Callable[..., Any] = _stdlib_urlopen,
    relay_external: bool = False,
) -> Any:
    destination = request.full_url if isinstance(request, Request) else str(request)
    payload = request.data if isinstance(request, Request) else None
    enforce_egress(
        destination=destination,
        egress_class=egress_class,
        operation=operation,
        payload=payload,
        relay_external=relay_external,
    )
    if timeout is None:
        return opener(request)
    return opener(request, timeout=timeout)


def guard_external_action(
    *,
    destination: str,
    operation: str,
    payload: Any = None,
    relay_external: bool = True,
) -> EgressDecision:
    return enforce_egress(
        destination=destination,
        egress_class=EgressClass.EXTERNAL_ACTION,
        operation=operation,
        payload=payload,
        relay_external=relay_external,
    )


__all__ = [
    "EgressClass",
    "EgressDecision",
    "EgressPolicy",
    "EgressPolicyError",
    "current_egress_policy",
    "destination_is_local",
    "egress_scope",
    "enforce_egress",
    "guard_external_action",
    "guarded_httpx_request",
    "guarded_urlopen",
    "install_httpx_egress_guard",
    "resolve_request_egress_policy",
    "server_egress_policy",
]
