"""Compare route — compare pricing across providers."""

from __future__ import annotations

from typing import Optional

from fastapi import APIRouter, Query

from ...agent.orchestrator import CloudDeployOrchestrator

router = APIRouter()


@router.get("/compare")
async def compare_providers(
    workload: str = Query(..., description="Workload description (e.g., '2 vCPU 4GB RAM VPS')"),
    providers: Optional[str] = Query(None, description="Comma-separated providers"),
):
    """Compare pricing across providers for a workload."""
    provider_list = (
        providers.split(",") if providers
        else ["AWS", "GCP", "Hetzner", "DigitalOcean", "Vultr", "Linode", "Oracle Cloud"]
    )

    agent = CloudDeployOrchestrator()
    prompt = (
        f"Compare the pricing for {workload} across: {', '.join(provider_list)}. "
        "Provide a side-by-side comparison with monthly costs, specs, and free tier options. "
        "Format as a structured comparison."
    )

    try:
        response = await agent.chat(prompt)
        return {"comparison": response, "providers": provider_list, "workload": workload}
    finally:
        await agent.close()


@router.get("/free-tiers")
async def get_free_tiers(
    provider: Optional[str] = Query(None, description="Specific provider to check"),
):
    """Get free tier offerings."""
    from ...knowledge.free_tiers import get_all_free_tiers, get_free_tier

    if provider:
        data = get_free_tier(provider.lower().replace(" ", "_"))
        if data:
            return {"free_tiers": {provider: data}}

    return {"free_tiers": get_all_free_tiers()}
