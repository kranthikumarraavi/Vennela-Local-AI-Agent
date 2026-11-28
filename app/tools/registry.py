from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from app.tools.shell import SafeShellTool


class ToolRegistry:
    """Registry for assistant tools with a simple execution interface."""

    def __init__(self) -> None:
        self.tools: Dict[str, Any] = {}
        self.shell_tool = SafeShellTool()

    def register(self, name: str, handler: Any) -> None:
        self.tools[name] = handler

    def register_default_tools(self) -> None:
        self.register("calculator", self._calculator)
        self.register("list_files", self._list_files)
        self.register("read_file", self._read_file)
        self.register("run_command", self.shell_tool.execute)

    def execute(self, name: str, payload: Dict[str, Any] | None = None) -> Dict[str, Any]:
        if name not in self.tools:
            return {"ok": False, "error": f"tool '{name}' not found"}
        return self.tools[name](payload or {})

    def _calculator(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        expression = payload.get("expression", "")
        try:
            result = eval(expression, {"__builtins__": {}}, {})
        except Exception as exc:  # pragma: no cover - defensive
            return {"ok": False, "error": str(exc)}
        return {"ok": True, "result": result}

    def _list_files(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        root = payload.get("path", ".")
        base_path = Path(root)
        if not base_path.exists():
            return {"ok": False, "error": "path does not exist"}

        entries = sorted([entry.name for entry in base_path.iterdir()])
        return {"ok": True, "entries": entries}

    def _read_file(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        path = payload.get("path", "")
        if not path:
            return {"ok": False, "error": "path is required"}

        file_path = Path(path)
        if not file_path.exists() or not file_path.is_file():
            return {"ok": False, "error": "file does not exist"}

        try:
            content = file_path.read_text(encoding="utf-8")
        except Exception as exc:  # pragma: no cover - defensive
            return {"ok": False, "error": str(exc)}

        return {"ok": True, "content": content[:2000]}
