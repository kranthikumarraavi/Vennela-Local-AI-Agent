from app.agents.orchestrator import AgentOrchestrator
from app.llm.gateway import LLMGateway
from app.llm.local_provider import LocalLLMProvider
from app.memory.service import MemoryService
from app.services.chat_service import ChatService
from app.tools.registry import ToolRegistry


class AssistantApp:
    def __init__(self) -> None:
        self.tool_registry = ToolRegistry()
        self.tool_registry.register_default_tools()
        self.memory_service = MemoryService()
        self.local_provider = LocalLLMProvider()
        self.llm_gateway = LLMGateway(provider=self.local_provider)
        self.orchestrator = AgentOrchestrator(
            llm_gateway=self.llm_gateway,
            tool_registry=self.tool_registry,
            memory_service=self.memory_service,
        )
        self.chat_service = ChatService(orchestrator=self.orchestrator)

    def create_session(self, user_id: str):
        return self.chat_service.create_session(user_id)

    def send_message(self, session_id: str, message: str) -> str:
        return self.chat_service.send_message(session_id, message)
