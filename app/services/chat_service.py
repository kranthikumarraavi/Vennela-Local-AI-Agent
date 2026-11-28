from __future__ import annotations

from typing import Dict, List

from app.agents.orchestrator import AgentOrchestrator


class ChatService:
    """Simple chat session manager for the assistant."""

    def __init__(self, orchestrator: AgentOrchestrator) -> None:
        self.orchestrator = orchestrator
        self.sessions: Dict[str, List[Dict[str, str]]] = {}

    def create_session(self, user_id: str) -> Dict[str, str]:
        session_id = f"{user_id}-{len(self.sessions) + 1}"
        self.sessions[session_id] = []
        return {"id": session_id, "user_id": user_id}

    def send_message(self, session_id: str, message: str) -> str:
        if session_id not in self.sessions:
            raise KeyError(f"unknown session: {session_id}")

        self.sessions[session_id].append({"role": "user", "content": message})
        response = self.orchestrator.handle_message(message)
        self.sessions[session_id].append({"role": "assistant", "content": response})
        return response

    def get_history(self, session_id: str) -> List[Dict[str, str]]:
        return list(self.sessions.get(session_id, []))
