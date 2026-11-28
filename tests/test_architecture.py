from app.agents.orchestrator import AgentOrchestrator
from app.memory.service import MemoryService
from app.services.chat_service import ChatService
from app.tools.registry import ToolRegistry


class StubLLM:
    def generate_response(self, messages, *, context=None):
        return "stub response"


def test_tool_registry_executes_calculator():
    registry = ToolRegistry()
    registry.register_default_tools()

    result = registry.execute("calculator", {"expression": "2 + 2"})

    assert result["ok"] is True
    assert result["result"] == 4


def test_memory_service_returns_recent_context():
    memory = MemoryService()
    memory.add_message("user", "hello")
    memory.add_message("assistant", "hi there")

    context = memory.get_context(limit=2)

    assert len(context) == 2
    assert context[0]["role"] == "user"
    assert context[1]["role"] == "assistant"


def test_orchestrator_uses_tool_when_requested():
    registry = ToolRegistry()
    registry.register_default_tools()

    orchestrator = AgentOrchestrator(
        llm_gateway=StubLLM(),
        tool_registry=registry,
        memory_service=MemoryService(),
    )

    response = orchestrator.handle_message("calculate 2 + 2")

    assert "4" in response


def test_chat_service_tracks_sessions():
    service = ChatService(
        orchestrator=AgentOrchestrator(
            llm_gateway=StubLLM(),
            tool_registry=ToolRegistry(),
            memory_service=MemoryService(),
        )
    )

    session = service.create_session("demo")
    service.send_message(session["id"], "hello")

    history = service.get_history(session["id"])

    assert len(history) >= 1
    assert session["id"] is not None


def test_orchestrator_can_list_workspace_files():
    registry = ToolRegistry()
    registry.register_default_tools()

    orchestrator = AgentOrchestrator(
        llm_gateway=StubLLM(),
        tool_registry=registry,
        memory_service=MemoryService(),
    )

    response = orchestrator.handle_message("list files")

    assert "main.py" in response.lower()
