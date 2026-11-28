from __future__ import annotations

from typing import Any, Dict, List


class LLMGateway:
    """Thin abstraction for model access."""

    def __init__(self, provider: Any | None = None) -> None:
        self.provider = provider

    def generate_response(self, messages: List[Dict[str, str]], *, context: List[Dict[str, str]] | None = None) -> str:
        if self.provider is not None:
            return self.provider.generate_response(messages, context=context)
        return "I am ready to help."
