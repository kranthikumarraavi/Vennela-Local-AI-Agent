from __future__ import annotations

import subprocess
from typing import Any, Dict


class SafeShellTool:
    """Small wrapper around subprocess for safe local command execution."""

    def __init__(self, allowlist: tuple[str, ...] = ("pwd", "ls", "python")) -> None:
        self.allowlist = allowlist

    def execute(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        command = payload.get("command", "")
        if not command:
            return {"ok": False, "error": "command is required"}

        executable = command.split()[0]
        if executable not in self.allowlist:
            return {"ok": False, "error": f"command '{executable}' is not allowed"}

        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=10,
            )
        except Exception as exc:  # pragma: no cover - defensive
            return {"ok": False, "error": str(exc)}

        return {
            "ok": True,
            "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip(),
            "returncode": result.returncode,
        }
