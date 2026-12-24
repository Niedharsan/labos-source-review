"""Minimal transport for a configured Chat Completions compatible endpoint."""
import json
import os
from urllib.request import Request, urlopen


class ChatProvider:
    def __init__(self, base_url, model, api_key=None, timeout=120, max_tokens=None, temperature=None, think=None):
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.api_key = api_key
        self.timeout = timeout
        self.max_tokens = max_tokens
        self.temperature = temperature
        self.think = think
        self.last_usage = None
        self.last_response = None
        from .diagnostics import Diagnostics
        self.diagnostics = Diagnostics.from_env()

    @property
    def identity(self):
        return {"provider": "chat-completions", "base_url": self.base_url, "model": self.model}

    def complete(self, messages, tools):
        payload = {"model": self.model, "messages": messages,
                   "tools": tools, "tool_choice": "required", "parallel_tool_calls": True}
        self.last_usage = None
        self.last_response = None
        if self.max_tokens is not None:
            payload["max_tokens"] = self.max_tokens
        if self.temperature is not None:
            payload["temperature"] = self.temperature
        if self.think is not None:
            payload["think"] = self.think
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = "Bearer " + self.api_key
        request = Request(self.base_url + "/chat/completions",
                          data=json.dumps(payload).encode(), headers=headers)
        import time
        self.diagnostics.request(messages, tools, payload)
        diagnostic_started = time.monotonic()
        try:
            with urlopen(request, timeout=self.timeout) as response:
                result = json.load(response)
        except Exception as exc:
            self.diagnostics.response(None, time.monotonic()-diagnostic_started, type(exc).__name__)
            raise
        self.diagnostics.response(result.get("usage"), time.monotonic()-diagnostic_started, response=result.get("choices"))
        self.last_response = result
        self.last_usage = result.get("usage")
        message = result["choices"][0]["message"]
        calls = message.get("tool_calls", [])
        if not 1 <= len(calls) <= 8:
            raise ValueError("Expected 1–8 scientist actions")
        actions = [{"id": call["id"], "name": call["function"]["name"],
                    "arguments": json.loads(call["function"]["arguments"])} for call in calls]
        return actions[0] if len(actions) == 1 else actions

    @classmethod
    def from_env(cls):
        model = os.environ.get("LABOS_MODEL")
        base = os.environ.get("LABOS_BASE_URL")
        if not model or not base:
            raise ValueError("Set LABOS_MODEL and LABOS_BASE_URL to your inference endpoint")
        return cls(base, model, os.environ.get("LABOS_API_KEY"))


def provider_from_env():
    """Operator-selected provider; Hermes reuses the original bridge by default."""
    from pathlib import Path
    import tomllib
    path=Path(os.environ.get('LABOS_CONFIG','labos.toml'))
    config=tomllib.loads(path.read_text()).get('inference',{}) if path.is_file() else {}
    selected=os.environ.get('LABOS_PROVIDER') or ('chat-completions' if os.environ.get('LABOS_BASE_URL') else config.get('provider'))
    if selected in ('chat-completions','openai_chat'):
        return ChatProvider.from_env()
    if selected!='hermes_cli':
        raise ValueError('Configure labos.toml or LABOS_PROVIDER; no automatic provider fallback')
    from .hermes_provider import HermesCliAgentProvider
    return HermesCliAgentProvider(
        cli_path=os.environ.get('LABOS_HERMES_CLI_PATH') or config.get('hermes_cli_path','~/.local/bin/hermes'),
        bridge_path=os.environ.get('LABOS_HERMES_BRIDGE_PATH') or config['bridge_path'],
        model=os.environ.get('LABOS_MODEL') or config.get('model','gpt-6.3-astra'),
        timeout=config.get('timeout_seconds',180),max_output_tokens=config.get('max_output_tokens',8192),
        egress_allowed_classes=config.get('egress_allowed_classes','external_action'),
        egress_allowed_hosts=config.get('egress_allowed_hosts',''),
        cache_routing=config.get('cache_routing',False),cache_operator=config.get('cache_operator','local'),
        serialization_mode=config.get('serialization_mode','legacy'))
