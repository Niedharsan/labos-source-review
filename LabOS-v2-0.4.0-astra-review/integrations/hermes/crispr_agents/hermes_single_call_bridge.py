from __future__ import annotations

import importlib.util
import json
import os
import sys
import threading
import time
from pathlib import Path
from types import ModuleType
from typing import Any, Callable


_TRACE_PATH = Path(os.environ.get("LABOS_HERMES_BRIDGE_TRACE", "/tmp/labos-hermes-bridge.log"))


def _trace(event: str, **fields: Any) -> None:
    """Write boundary diagnostics without contaminating the JSON stdout protocol."""
    record = {"ts": time.time(), "pid": os.getpid(), "thread": threading.get_ident(), "event": event, **fields}
    try:
        with _TRACE_PATH.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, separators=(",", ":"), default=str) + "\n")
    except OSError:
        pass


def _load_egress_policy_module() -> ModuleType:
    """Load the central pure runtime module without importing LabOS app config.

    Hermes CLI runs under Hermes's Python environment. The parent LabOS process
    passes its already-resolved egress settings through environment variables;
    this bridge reuses the same central enforcement code but does not require
    pydantic-settings or the rest of the backend environment.
    """

    path = Path(__file__).resolve().parents[1] / "egress_policy.py"
    module_name = "_labos_bridge_egress_policy"
    existing = sys.modules.get(module_name)
    if existing is not None:
        return existing
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load LabOS egress policy from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


def _bridge_egress_policy(module: ModuleType):
    raw_classes = os.environ.get("LABOS_RESOLVED_EGRESS_CLASSES", "none")
    class_values = [item.strip() for item in raw_classes.split(",") if item.strip()]
    allowed = {module.EgressClass.NONE}
    for value in class_values:
        allowed.add(module.EgressClass(value))

    raw_hosts = os.environ.get("LABOS_RESOLVED_EGRESS_HOSTS", "")
    hosts = frozenset(
        item.strip().lower() for item in raw_hosts.split(",") if item.strip()
    ) or None
    return module.EgressPolicy(
        allowed_classes=frozenset(allowed),
        allowed_hosts=hosts,
        source="parent_labos_resolved_policy",
    )


def _jsonable(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, dict):
        return {str(key): _jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [_jsonable(item) for item in value]
    model_dump = getattr(value, "model_dump", None)
    if callable(model_dump):
        try:
            return _jsonable(model_dump(mode="json"))
        except TypeError:
            return _jsonable(model_dump())
    to_dict = getattr(value, "to_dict", None)
    if callable(to_dict):
        return _jsonable(to_dict())
    if hasattr(value, "__dict__"):
        return _jsonable(vars(value))
    return str(value)


def _usage_report(response: Any) -> dict[str, Any]:
    raw = _jsonable(getattr(response, "usage", None))
    if not isinstance(raw, dict):
        raw = {}
    input_details = raw.get("input_tokens_details") or raw.get("prompt_tokens_details") or {}
    output_details = raw.get("output_tokens_details") or raw.get("completion_tokens_details") or {}
    if not isinstance(input_details, dict):
        input_details = {}
    if not isinstance(output_details, dict):
        output_details = {}
    input_tokens = raw.get("input_tokens", raw.get("prompt_tokens"))
    output_tokens = raw.get("output_tokens", raw.get("completion_tokens"))
    total_tokens = raw.get("total_tokens")
    if total_tokens is None and isinstance(input_tokens, int) and isinstance(output_tokens, int):
        total_tokens = input_tokens + output_tokens
    return {
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": total_tokens,
        "cache_read_tokens": input_details.get("cached_tokens"),
        "cache_write_tokens": input_details.get("cache_write_tokens"),
        "reasoning_tokens": output_details.get("reasoning_tokens"),
        "raw": raw,
    }


def _load_hermes() -> tuple[Callable[..., Any], Callable[[Any], str], Callable[..., dict[str, Any]]]:
    bridge_directory = Path(__file__).resolve().parent
    sys.path = [entry for entry in sys.path if not entry or Path(entry).resolve() != bridge_directory]
    from agent.auxiliary_client import call_llm, extract_content_or_reasoning
    from hermes_cli.runtime_provider import resolve_runtime_provider
    return call_llm, extract_content_or_reasoning, resolve_runtime_provider


def _run_request(
    request: dict[str, Any],
    *,
    call_llm: Callable[..., Any],
    extract_content_or_reasoning: Callable[[Any], str],
    resolve_runtime_provider: Callable[..., dict[str, Any]],
) -> dict[str, Any]:
    _trace("request_start", request_id=request.get("_request_id"))
    provider = str(request["provider"]).strip()
    model = str(request["model"]).strip()
    system = str(request.get("system") or "")
    prompt = str(request.get("prompt") or "")
    schema = request.get("schema") or {}
    timeout_seconds = float(request.get("timeout_seconds") or 180.0)
    max_output_tokens = int(request.get("max_output_tokens") or 32768)
    _trace("before_resolve_provider", request_id=request.get("_request_id"), provider=provider, model=model)
    overrides = {"explicit_base_url": request["base_url"]} if request.get("base_url") else {}
    runtime = resolve_runtime_provider(requested=provider, target_model=model, **overrides)
    if os.environ.get("LABOS_MODEL_BACKEND") == "local_lfm":
        if runtime.get("provider") != "custom" or str(runtime.get("base_url", "")).rstrip("/") != "http://127.0.0.1:11434/v1":
            raise RuntimeError("Local LFM inference refused a non-Ollama runtime endpoint")
    _trace("after_resolve_provider", request_id=request.get("_request_id"), effective_provider=runtime.get("provider"), effective_model=runtime.get("model"))
    effective_provider = str(runtime.get("provider") or provider)
    effective_model = str(runtime.get("model") or model)
    instructions = (
        f"{system}\n\n"
        "Return exactly one valid JSON object matching this schema. "
        "Do not use markdown, wrapper objects, alternate field names, or commentary.\n"
        f"{json.dumps(schema, sort_keys=True, separators=(',', ':'))}"
    )
    cache_options={}
    if request.get('prompt_cache_key') is not None or request.get('cache_observability'):
        from agent.auxiliary_client import LABOS_CACHE_PROTOCOL_VERSION
        if LABOS_CACHE_PROTOCOL_VERSION != 1 or effective_provider != 'openai-codex':
            raise RuntimeError('Explicit LabOS caching requires compatible Codex Responses adapter')
        cache_options['labos_cache_observability']=True
        if request.get('prompt_cache_key') is not None:
            cache_options['prompt_cache_key']=request['prompt_cache_key']
    main_runtime = {
        key: runtime.get(key)
        for key in ("provider", "model", "base_url", "api_key", "api_mode", "auth_mode")
        if runtime.get(key) is not None
    }

    egress = _load_egress_policy_module()
    policy = _bridge_egress_policy(egress)
    destination = str(
        runtime.get("base_url") or f"hermes-provider://{effective_provider}"
    )
    with egress.egress_scope(policy, operation="hermes_cli_inference"):
        _trace("before_egress", request_id=request.get("_request_id"), destination=destination)
        egress.enforce_egress(
            destination=destination,
            egress_class=egress.EgressClass.EXTERNAL_ACTION,
            operation="hermes_cli_inference",
            payload={"system": instructions, "prompt": prompt},
            relay_external=True,
            policy=policy,
        )
        _trace("before_call_llm", request_id=request.get("_request_id"))
        response = call_llm(
            task="labos_molecular_inference",
            provider=effective_provider,
            model=effective_model,
            base_url=runtime.get("base_url"),
            api_key=runtime.get("api_key"),
            api_mode=runtime.get("api_mode"),
            main_runtime=main_runtime,
            messages=[
                {"role": "system", "content": instructions},
                {"role": "user", "content": prompt},
            ],
            temperature=None,
            max_tokens=max_output_tokens,
            tools=None,
            timeout=timeout_seconds,
            **({"extra_body":cache_options} if cache_options else {}),
        )
        _trace("after_call_llm", request_id=request.get("_request_id"))
    content = extract_content_or_reasoning(response)
    if not content.strip():
        raise RuntimeError("Hermes provider returned no response text")
    return {
        "_request_id": request.get("_request_id"),
        "response": content,
        "usage": _usage_report(response),
        **({"cache_observation":_jsonable(response.labos_cache_observation)}
           if hasattr(response,"labos_cache_observation") else {}),
        "provider": effective_provider,
        "model": str(getattr(response, "model", None) or effective_model),
        "logical_calls": 1,
        "agent_loop_enabled": False,
        "tools_enabled": False,
    }


def _single_request() -> int:
    try:
        request = json.load(sys.stdin)
        call_llm, extract, resolve = _load_hermes()
        output = _run_request(
            request,
            call_llm=call_llm,
            extract_content_or_reasoning=extract,
            resolve_runtime_provider=resolve,
        )
        sys.stdout.write(json.dumps(output, separators=(",", ":"), default=str) + "\n")
        return 0
    except BaseException as exc:  # noqa: BLE001
        sys.stderr.write(json.dumps({"error": str(exc), "error_type": type(exc).__name__}, separators=(",", ":")) + "\n")
        return 1


def _serve() -> int:
    _trace("serve_start")
    try:
        call_llm, extract, resolve = _load_hermes()
    except BaseException as exc:  # noqa: BLE001
        sys.stdout.write(json.dumps({"_request_id": None, "bridge_error": str(exc), "error_type": type(exc).__name__}, separators=(",", ":")) + "\n")
        sys.stdout.flush()
        return 1
    for line in sys.stdin:
        if not line.strip():
            continue
        request_id: Any = None
        try:
            request = json.loads(line)
            if not isinstance(request, dict):
                raise TypeError("Bridge request must be a JSON object")
            request_id = request.get("_request_id")
            _trace("stdin_received", request_id=request_id)
            output = _run_request(
                request,
                call_llm=call_llm,
                extract_content_or_reasoning=extract,
                resolve_runtime_provider=resolve,
            )
        except BaseException as exc:  # noqa: BLE001 - keep worker alive for later calls
            _trace("request_error", request_id=request_id, error_type=type(exc).__name__, error=str(exc))
            output = {
                "_request_id": request_id,
                "bridge_error": str(exc),
                "error_type": type(exc).__name__,
            }
        sys.stdout.write(json.dumps(output, separators=(",", ":"), default=str) + "\n")
        sys.stdout.flush()
        _trace("envelope_emitted", request_id=request_id, bridge_error=bool(output.get("bridge_error")))
    return 0


def main() -> int:
    return _serve() if "--serve" in sys.argv[1:] else _single_request()


if __name__ == "__main__":
    raise SystemExit(main())
