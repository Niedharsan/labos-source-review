from dataclasses import dataclass, field
import re
import math
import unicodedata
from collections import Counter
from copy import deepcopy
from jsonschema import Draft202012Validator
from typing import Callable, Any


@dataclass(frozen=True)
class Resource:
    id: str
    kind: str  # skill, tool, database, or software
    description: str
    tags: tuple[str, ...] = ()
    content: str = ""
    source: str = ""
    parameters: dict = field(default_factory=dict)
    handler: Callable[..., Any] | None = field(default=None, repr=False, compare=False)
    metadata: dict = field(default_factory=dict)
    search_text: str = field(default="", repr=False)
    content_loader: Callable[[], str] | None = field(default=None, repr=False, compare=False)

    def context(self):
        return {"id": self.id, "kind": self.kind, "description": self.description,
                "content": self.content_loader() if self.content_loader else self.content, "source": self.source,
                "parameters": self.parameters, "metadata": self.metadata}


def tokens(text):
    return re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", text).casefold())


class Catalog:
    """Metadata matching only: never chooses a biological route or changes values."""
    def __init__(self, resources=()):
        self.resources = {}
        for resource in resources:
            if resource.id in self.resources:
                raise ValueError(f"Duplicate resource: {resource.id}")
            if resource.kind not in {"skill", "tool", "database", "software"}:
                raise ValueError("Invalid resource kind")
            if resource.parameters:
                Draft202012Validator.check_schema(resource.parameters)
            self.resources[resource.id] = resource
        # A lexical index only: no inference, scientific scoring, or route selection.
        self._index = {r.id: [Counter(tokens(r.id)), Counter(tokens(r.description)),
                             Counter(tokens(" ".join(r.tags))), Counter(tokens(r.search_text))]
                       for r in self.resources.values()}
        self._df = Counter()
        for fields in self._index.values():
            self._df.update(set().union(*(set(f) for f in fields)))

    def retrieve(self, query, limit=5, kind=None, filters=None):
        if not isinstance(query, str) or not query.strip():
            raise ValueError("query must be nonempty text")
        if type(limit) is not int or not 1 <= limit <= 10:
            raise ValueError("limit must be an integer from 1 to 10")
        if kind is not None and kind not in {"skill", "tool", "database", "software"}:
            raise ValueError("Invalid resource kind filter")
        if filters is not None and (not isinstance(filters, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k,v in filters.items())):
            raise ValueError("Metadata filters must map text keys to exact text values")
        wanted = set(tokens(query))
        if not wanted:
            return []
        scored = []
        n = len(self.resources)
        for r in self.resources.values():
            if kind is not None and r.kind != kind:
                continue
            if any(value not in r.metadata.get(key, []) if isinstance(r.metadata.get(key), list)
                   else r.metadata.get(key) != value for key,value in (filters or {}).items()):
                continue
            fields = self._index[r.id]
            score = sum(weight * (1 + math.log(counts[t])) * math.log(1 + (n + 1)/(self._df[t] + 1))
                        for weight, counts in zip((4, 3, 2, 0.5), fields) for t in wanted if t in counts)
            # Exact names/aliases are metadata matches, not scientific judgments.
            if wanted == set(tokens(r.id)) or any(wanted == set(tokens(alias)) for alias in r.metadata.get("aliases", [])):
                score += 100
            if score:
                scored.append((score, r.id, r))
        return [r for _, _, r in sorted(scored, key=lambda x: (-x[0], x[1]))[:limit]]

    def execute(self, resource_id, arguments):
        r = self.resources[resource_id]
        if r.handler is None:
            raise ValueError("Resource is not executable")
        if not isinstance(arguments, dict):
            raise ValueError("Resource arguments must be an object")
        if r.parameters:
            Draft202012Validator(r.parameters).validate(arguments)
        # A handler gets an exact private copy; input mutation cannot rewrite history.
        supplied = deepcopy(arguments)
        result = r.handler(**supplied)
        if supplied != arguments:
            raise ValueError("Handler mutated supplied design arguments; result rejected")
        return result
