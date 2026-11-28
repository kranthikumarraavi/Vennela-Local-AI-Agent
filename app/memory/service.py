from __future__ import annotations

from typing import List, Dict, Any


class MemoryService:
    """Simple in-memory memory service for conversation context."""

    def __init__(self) -> None:
        self.messages: List[Dict[str, Any]] = []

    def add_message(self, role: str, content: str) -> None:
        self.messages.append({"role": role, "content": content})

    def get_context(self, limit: int = 10) -> List[Dict[str, Any]]:
        return self.messages[-limit:] if limit else list(self.messages)

    def clear(self) -> None:
        self.messages.clear()
