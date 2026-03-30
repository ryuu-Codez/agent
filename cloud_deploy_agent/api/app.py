"""FastAPI application for the Cloud Deployment Expert Agent web dashboard."""

from __future__ import annotations

from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routes import analyze, chat, compare, providers


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Startup and shutdown events."""
    yield


app = FastAPI(
    title="CloudDeploy AI",
    description="AI-powered cloud deployment expert — find the cheapest way to deploy anything",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router, prefix="/api", tags=["chat"])
app.include_router(analyze.router, prefix="/api", tags=["analyze"])
app.include_router(compare.router, prefix="/api", tags=["compare"])
app.include_router(providers.router, prefix="/api", tags=["providers"])


@app.get("/api/health")
async def health_check():
    return {"status": "ok", "service": "cloud-deploy-agent"}
