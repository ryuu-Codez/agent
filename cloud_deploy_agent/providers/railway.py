"""Railway provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class RailwayProvider(CloudProvider):
    """Railway — deploy from GitHub with zero config PaaS."""

    @property
    def name(self) -> str:
        return "Railway"

    @property
    def slug(self) -> str:
        return "railway"

    @property
    def website(self) -> str:
        return "https://railway.app"

    @property
    def description(self) -> str:
        return (
            "Railway is a modern PaaS that deploys from GitHub with zero config. "
            "Supports any language/framework with Nixpacks. Includes built-in "
            "PostgreSQL, MySQL, Redis, and MongoDB. Great developer experience."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "us-west1",    # Oregon
            "us-east4",    # Virginia
            "europe-west4", # Netherlands
            "asia-southeast1", # Singapore
        ]

    @property
    def has_free_tier(self) -> bool:
        return True

    @property
    def supports_gpu(self) -> bool:
        return False

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            ComputeOption(
                provider="railway",
                service_name="Railway App",
                instance_type="trial",
                vcpus=0,
                ram_gb=0.5,
                storage_gb=1,
                monthly_cost_usd=0.0,
                hourly_cost_usd=None,
                region="us-west1",
                notes="Trial plan: $5 of usage free/month. Usage-based: $0.000463/min vCPU, $0.000231/min per 1 GB RAM",
            ),
            ComputeOption(
                provider="railway",
                service_name="Railway App",
                instance_type="hobby",
                vcpus=0,
                ram_gb=8.0,
                storage_gb=100,
                monthly_cost_usd=5.00,
                hourly_cost_usd=None,
                region="us-west1",
                notes="Hobby plan: $5/mo includes $5 usage credit. Usage-based pricing. Up to 8 GB RAM, 8 vCPU per service.",
            ),
            ComputeOption(
                provider="railway",
                service_name="Railway App",
                instance_type="pro",
                vcpus=0,
                ram_gb=32.0,
                storage_gb=250,
                monthly_cost_usd=20.00,
                hourly_cost_usd=None,
                region="us-west1",
                notes="Pro plan: $20/mo/seat includes $10 usage credit. Up to 32 GB RAM, 32 vCPU. Team features.",
            ),
            # Estimate for a small app running 24/7
            ComputeOption(
                provider="railway",
                service_name="Railway App",
                instance_type="1vcpu-1gb-estimate",
                vcpus=1,
                ram_gb=1.0,
                storage_gb=1,
                monthly_cost_usd=5.00,
                hourly_cost_usd=None,
                region="us-west1",
                notes="Estimated cost: 1 vCPU + 1 GB RAM running 24/7 ~ $5/mo in usage on Hobby plan",
            ),
            ComputeOption(
                provider="railway",
                service_name="Railway App",
                instance_type="2vcpu-2gb-estimate",
                vcpus=2,
                ram_gb=2.0,
                storage_gb=1,
                monthly_cost_usd=10.00,
                hourly_cost_usd=None,
                region="us-west1",
                notes="Estimated cost: 2 vCPU + 2 GB RAM running 24/7 ~ $10/mo in usage",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return [
            DatabaseOption(
                provider="railway",
                service_name="Railway PostgreSQL",
                engine="PostgreSQL",
                storage_gb=1,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="One-click deploy. Storage: $0.25/GB-mo. Compute usage-based. Free under trial credit.",
            ),
            DatabaseOption(
                provider="railway",
                service_name="Railway MySQL",
                engine="MySQL",
                storage_gb=1,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="One-click deploy. Same usage-based pricing as all Railway services.",
            ),
            DatabaseOption(
                provider="railway",
                service_name="Railway Redis",
                engine="Redis",
                storage_gb=0,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="One-click deploy. Usage-based pricing.",
            ),
            DatabaseOption(
                provider="railway",
                service_name="Railway MongoDB",
                engine="MongoDB",
                storage_gb=1,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="One-click deploy. Usage-based pricing.",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="railway",
            services=[
                {
                    "service": "Trial Plan",
                    "description": "$5 of free usage per month, no credit card required. Limited execution hours.",
                    "duration": "Always free (with limits)",
                },
                {
                    "service": "Hobby Plan Credits",
                    "description": "$5/mo subscription includes $5 usage credit",
                    "duration": "While subscribed",
                },
            ],
            always_free=True,
            duration_months=None,
            notes=(
                "Trial plan gives $5/mo free usage (no CC). Hobby plan is $5/mo with $5 usage included. "
                "Small apps can run within free allowance."
            ),
        )
