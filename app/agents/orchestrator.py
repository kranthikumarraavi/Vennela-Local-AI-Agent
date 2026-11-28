from __future__ import annotations

from typing import Any

from app.memory.service import MemoryService
from app.tools.registry import ToolRegistry


class AgentOrchestrator:
    """Coordinates model calls, memory, and tool execution."""

    def __init__(self, llm_gateway: Any, tool_registry: ToolRegistry, memory_service: MemoryService) -> None:
        self.llm_gateway = llm_gateway
        self.tool_registry = tool_registry
        self.memory_service = memory_service

    def handle_message(self, message: str) -> str:
        self.memory_service.add_message("user", message)

        lowered = message.lower().strip()

        if lowered.startswith("calculate"):
            expression = message.split("calculate", 1)[1].strip()
            result = self.tool_registry.execute("calculator", {"expression": expression})
            if result["ok"]:
                self.memory_service.add_message("assistant", f"Result: {result['result']}")
                return f"Result: {result['result']}"
            self.memory_service.add_message("assistant", result["error"])
            return result["error"]

        if lowered.startswith("list files"):
            result = self.tool_registry.execute("list_files", {"path": "."})
            if result["ok"]:
                files = ", ".join(result["entries"])
                self.memory_service.add_message("assistant", f"Workspace files: {files}")
                return f"Workspace files: {files}"
            self.memory_service.add_message("assistant", result["error"])
            return result["error"]

        if lowered.startswith("read file"):
            path = message.split("read file", 1)[1].strip()
            result = self.tool_registry.execute("read_file", {"path": path})
            if result["ok"]:
                self.memory_service.add_message("assistant", result["content"])
                return result["content"]
            self.memory_service.add_message("assistant", result["error"])
            return result["error"]

        if lowered.startswith("run"):
            command = message.split("run", 1)[1].strip()
            result = self.tool_registry.execute("run_command", {"command": command})
            if result["ok"]:
                output = result.get("stdout") or result.get("stderr") or "completed"
                self.memory_service.add_message("assistant", output)
                return output
            self.memory_service.add_message("assistant", result["error"])
            return result["error"]

        response = self.llm_gateway.generate_response(
            messages=[{"role": "user", "content": message}],
            context=self.memory_service.get_context(limit=5),
        )
        self.memory_service.add_message("assistant", response)
        return response
