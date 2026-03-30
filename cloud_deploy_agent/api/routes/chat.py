"""Chat route — streaming conversation with the agent."""

from __future__ import annotations

import json
from typing import Optional

from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from ...agent.orchestrator import CloudDeployOrchestrator

router = APIRouter()

# Store active sessions (in production, use Redis or similar)
_sessions: dict[str, CloudDeployOrchestrator] = {}


class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = "default"


class ChatResponse(BaseModel):
    response: str
    session_id: str


def _get_or_create_session(session_id: str) -> CloudDeployOrchestrator:
    if session_id not in _sessions:
        _sessions[session_id] = CloudDeployOrchestrator()
    return _sessions[session_id]


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Send a message and get a complete response."""
    agent = _get_or_create_session(request.session_id or "default")
    response = await agent.chat(request.message)
    return ChatResponse(response=response, session_id=request.session_id or "default")


@router.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    """Send a message and stream the response."""
    agent = _get_or_create_session(request.session_id or "default")

    async def generate():
        async for chunk in agent.chat_stream(request.message):
            yield f"data: {json.dumps({'text': chunk})}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(generate(), media_type="text/event-stream")


@router.post("/chat/reset")
async def reset_chat(session_id: str = "default"):
    """Reset a chat session."""
    if session_id in _sessions:
        await _sessions[session_id].close()
        del _sessions[session_id]
    return {"status": "ok", "session_id": session_id}


@router.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    """WebSocket endpoint for real-time chat."""
    await websocket.accept()
    session_id = "ws-default"
    agent = _get_or_create_session(session_id)

    try:
        while True:
            data = await websocket.receive_json()
            message = data.get("message", "")

            if data.get("type") == "reset":
                agent.reset_conversation()
                await websocket.send_json({"type": "system", "text": "Conversation reset."})
                continue

            async for chunk in agent.chat_stream(message):
                await websocket.send_json({"type": "chunk", "text": chunk})

            await websocket.send_json({"type": "done"})

    except WebSocketDisconnect:
        if session_id in _sessions:
            await _sessions[session_id].close()
            del _sessions[session_id]
