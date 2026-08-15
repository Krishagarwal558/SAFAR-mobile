"""Minimal FastAPI API and WebSocket server for SAFAR-Mobile."""

import asyncio
from pathlib import Path

from fastapi import FastAPI, WebSocket
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .safar_bridge import SafarBridge


def create_app() -> FastAPI:
    """Create the standalone mobile backend without connecting SAFAR core."""
    app = FastAPI(title="SAFAR-Mobile")
    bridge = SafarBridge()
    web_root = Path(__file__).resolve().parents[1] / "web"
    app.mount("/web", StaticFiles(directory=web_root), name="web")

    @app.get("/")
    def root() -> FileResponse:
        return FileResponse(web_root / "index.html")

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok", "service": "SAFAR-Mobile", "safar_connected": bridge.connected}

    @app.get("/api/state")
    def state() -> dict:
        return bridge.get_state()

    @app.websocket("/ws")
    async def websocket_state(socket: WebSocket) -> None:
        await socket.accept()
        try:
            while True:
                await socket.send_json(bridge.get_state())
                await asyncio.sleep(0.2)
        except Exception:
            return

    return app
