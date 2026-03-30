"""Analyze route — submit workload requirements and get deployment recommendations."""

from __future__ import annotations

from typing import Optional

from fastapi import APIRouter
from pydantic import BaseModel

from ...agent.orchestrator import CloudDeployOrchestrator

router = APIRouter()


class AnalyzeRequest(BaseModel):
    description: str
    tech_stack: list[str] = []
    budget_monthly_usd: Optional[float] = None
    preferred_regions: list[str] = []
    gpu_required: bool = False
    expected_users: Optional[int] = None


class AnalyzeResponse(BaseModel):
    analysis: str
    session_id: str


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_workload(request: AnalyzeRequest):
    """Analyze a workload and return deployment recommendations."""
    agent = CloudDeployOrchestrator()

    # Build a structured prompt from the request
    prompt_parts = [f"I need to deploy: {request.description}"]

    if request.tech_stack:
        prompt_parts.append(f"Tech stack: {', '.join(request.tech_stack)}")
    if request.budget_monthly_usd is not None:
        prompt_parts.append(f"Monthly budget: ${request.budget_monthly_usd}")
    if request.preferred_regions:
        prompt_parts.append(f"Preferred regions: {', '.join(request.preferred_regions)}")
    if request.gpu_required:
        prompt_parts.append("GPU is required for this workload.")
    if request.expected_users:
        prompt_parts.append(f"Expected users: {request.expected_users} DAU")

    prompt_parts.append(
        "\nGive me your top 3 most cost-effective deployment options with "
        "full cost breakdowns. Include free tier opportunities and a scaling plan."
    )

    try:
        response = await agent.chat("\n".join(prompt_parts))
        return AnalyzeResponse(analysis=response, session_id="analyze")
    finally:
        await agent.close()
