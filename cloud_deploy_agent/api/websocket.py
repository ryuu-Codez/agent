"""WebSocket manager for real-time agent communication."""

from __future__ import annotations

from typing import Optional

from fastapi import WebSocket


class ConnectionManager:
    """Manages WebSocket connections for the chat interface."""

    def __init__(self):
        self.active_connections: dict[str, WebSocket] = {}

    async def connect(self, websocket: WebSocket, session_id: str) -> None:
        await websocket.accept()
        self.active_connections[session_id] = websocket

    def disconnect(self, session_id: str) -> None:
        self.active_connections.pop(session_id, None)

    async def send_message(self, session_id: str, message: dict) -> None:
        ws = self.active_connections.get(session_id)
        if ws:
            await ws.send_json(message)

    async def broadcast(self, message: dict) -> None:
        for ws in self.active_connections.values():
            await ws.send_json(message)


manager = ConnectionManager()
