"""Price calculation and comparison engine."""

from __future__ import annotations

from typing import Optional

from ..agent.models import (
    CostBreakdown,
    CostLineItem,
    DeploymentOption,
    WorkloadRequirement,
)
from .fetcher import PricingFetcher


class PricingEngine:
    """Calculates and compares costs across providers for a given workload."""

    def __init__(self, fetcher: Optional[PricingFetcher] = None):
        self.fetcher = fetcher or PricingFetcher()

    async def close(self) -> None:
        await self.fetcher.close()

    async def estimate_workload_cost(
        self,
        requirements: WorkloadRequirement,
        provider: str,
    ) -> CostBreakdown:
        """Estimate the cost of a workload on a specific provider using Perplexity research."""
        description = (
            f"Estimate monthly cost on {provider} for: {requirements.description}. "
            f"Tech stack: {', '.join(requirements.tech_stack)}. "
        )
        if requirements.compute.vcpus:
            description += f"Compute: {requirements.compute.vcpus} vCPUs, {requirements.compute.ram_gb}GB RAM. "
        if requirements.traffic.monthly_requests:
            description += f"Traffic: ~{requirements.traffic.monthly_requests} requests/month. "
        if requirements.compute.gpu_required:
            description += f"GPU: {requirements.compute.gpu_type or 'any'} needed. "

        pricing_data = await self.fetcher.get_pricing(
            provider=provider,
            service=requirements.description[:50],
            region=requirements.preferred_regions[0] if requirements.preferred_regions else "us-east-1",
        )

        return CostBreakdown(
            provider=provider,
            line_items=[
                CostLineItem(
                    category="estimated_total",
                    service=f"{provider} (Perplexity estimate)",
                    monthly_cost_usd=0.0,
                    notes=pricing_data.get("raw_data", "No data available"),
                )
            ],
            notes=f"Pricing data source: {pricing_data.get('source', 'unknown')}",
        )

    async def compare_workload_across_providers(
        self,
        requirements: WorkloadRequirement,
        providers: list[str],
    ) -> str:
        """Get a comparison of costs across multiple providers."""
        req_summary = (
            f"Tech stack: {', '.join(requirements.tech_stack)}. "
            f"{requirements.description}"
        )
        if requirements.budget_monthly_usd:
            req_summary += f" Budget: ${requirements.budget_monthly_usd}/month."

        result = await self.fetcher.compare_pricing(
            service_type="cloud deployment",
            providers=providers,
            requirements=req_summary,
        )
        return result.get("raw_data", "No comparison data available")
