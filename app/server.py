from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.api import AssistantApp

app = FastAPI(title="Vennela Assistant")
assistant_app = AssistantApp()


class SessionCreateRequest(BaseModel):
    user_id: str


class MessageRequest(BaseModel):
    message: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/sessions")
def create_session(payload: SessionCreateRequest) -> dict[str, str]:
    session = assistant_app.create_session(payload.user_id)
    return session


@app.post("/sessions/{session_id}/messages")
def send_message(session_id: str, payload: MessageRequest) -> dict[str, str]:
    try:
        response = assistant_app.send_message(session_id, payload.message)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return {"session_id": session_id, "response": response}
