"""Providers route — list and get info about supported cloud providers."""

from __future__ import annotations

from typing import Optional

from fastapi import APIRouter, Query

from ...providers.registry import create_default_registry

router = APIRouter()


@router.get("/providers")
async def list_providers(
    gpu_only: bool = Query(False, description="Only show providers with GPU support"),
    free_tier_only: bool = Query(False, description="Only show providers with free tiers"),
):
    """List all supported cloud providers."""
    registry = create_default_registry()

    if gpu_only:
        providers = registry.filter_by_gpu()
    elif free_tier_only:
        providers = registry.filter_by_free_tier()
    else:
        providers = registry.list_all()

    return {
        "providers": [p.get_summary() for p in providers],
        "total": len(providers),
    }


@router.get("/providers/{slug}")
async def get_provider(slug: str):
    """Get detailed info about a specific provider."""
    registry = create_default_registry()
    provider = registry.get(slug)

    if not provider:
        return {"error": f"Provider '{slug}' not found", "available": registry.list_slugs()}

    return {
        "summary": provider.get_summary(),
        "compute_options": [opt.model_dump() for opt in provider.get_compute_options()],
        "database_options": [opt.model_dump() for opt in provider.get_database_options()],
        "gpu_options": [opt.model_dump() for opt in provider.get_gpu_options()],
        "free_tier": provider.get_free_tier().model_dump(),
    }
