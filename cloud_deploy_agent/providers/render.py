"""Render provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class RenderProvider(CloudProvider):
    """Render — modern cloud platform with free tier for web services."""

    @property
    def name(self) -> str:
        return "Render"

    @property
    def slug(self) -> str:
        return "render"

    @property
    def website(self) -> str:
        return "https://render.com"

    @property
    def description(self) -> str:
        return (
            "Render is a modern cloud platform for building and running apps. "
            "Offers free static site hosting, free web services (with spin-down), "
            "managed PostgreSQL, and auto-deploys from Git. Simple pricing with no hidden fees."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "oregon",      # Oregon, US
            "ohio",        # Ohio, US
            "virginia",    # Virginia, US
            "frankfurt",   # Frankfurt, Germany
            "singapore",   # Singapore
        ]

    @property
    def has_free_tier(self) -> bool:
        return True

    @property
    def supports_gpu(self) -> bool:
        return False

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            # Free tier
            ComputeOption(
                provider="render",
                service_name="Web Service",
                instance_type="free",
                vcpus=0,
                ram_gb=0.5,
                storage_gb=0,
                monthly_cost_usd=0.0,
                hourly_cost_usd=None,
                region="oregon",
                notes="Free web service. Spins down after 15 min inactivity. 750 hrs/mo.",
            ),
            ComputeOption(
                provider="render",
                service_name="Static Site",
                instance_type="static-free",
                vcpus=0,
                ram_gb=0.0,
                storage_gb=0,
                monthly_cost_usd=0.0,
                hourly_cost_usd=None,
                region="oregon",
                notes="Free static site hosting with global CDN, auto-deploy from Git",
            ),
            # Paid tiers
            ComputeOption(
                provider="render",
                service_name="Web Service",
                instance_type="starter",
                vcpus=0,
                ram_gb=0.5,
                storage_gb=0,
                monthly_cost_usd=7.00,
                hourly_cost_usd=None,
                region="oregon",
                notes="Starter instance, no spin-down, always on",
            ),
            ComputeOption(
                provider="render",
                service_name="Web Service",
                instance_type="standard",
                vcpus=1,
                ram_gb=2.0,
                storage_gb=0,
                monthly_cost_usd=25.00,
                hourly_cost_usd=None,
                region="oregon",
                notes="Standard instance, 1 vCPU, 2 GB RAM",
            ),
            ComputeOption(
                provider="render",
                service_name="Web Service",
                instance_type="pro",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=0,
                monthly_cost_usd=85.00,
                hourly_cost_usd=None,
                region="oregon",
                notes="Pro instance, 2 vCPU, 4 GB RAM",
            ),
            ComputeOption(
                provider="render",
                service_name="Web Service",
                instance_type="pro-plus",
                vcpus=4,
                ram_gb=8.0,
                storage_gb=0,
                monthly_cost_usd=175.00,
                hourly_cost_usd=None,
                region="oregon",
                notes="Pro Plus instance, 4 vCPU, 8 GB RAM",
            ),
            # Background Workers / Cron
            ComputeOption(
                provider="render",
                service_name="Background Worker",
                instance_type="starter-worker",
                vcpus=0,
                ram_gb=0.5,
                storage_gb=0,
                monthly_cost_usd=7.00,
                hourly_cost_usd=None,
                region="oregon",
                notes="Background worker, same pricing as web services",
            ),
            ComputeOption(
                provider="render",
                service_name="Cron Job",
                instance_type="cron-starter",
                vcpus=0,
                ram_gb=0.5,
                storage_gb=0,
                monthly_cost_usd=1.00,
                hourly_cost_usd=None,
                region="oregon",
                notes="Cron job, $1/mo + usage. Free plan includes 100 cron job hours/mo.",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return [
            DatabaseOption(
                provider="render",
                service_name="PostgreSQL",
                engine="PostgreSQL",
                storage_gb=1,
                ram_gb=0.25,
                monthly_cost_usd=0.0,
                managed=True,
                notes="Free plan: 1 GB storage, 256 MB RAM. Expires after 90 days.",
            ),
            DatabaseOption(
                provider="render",
                service_name="PostgreSQL",
                engine="PostgreSQL",
                storage_gb=10,
                ram_gb=1.0,
                monthly_cost_usd=7.00,
                managed=True,
                notes="Starter: 1 GB RAM, 10 GB SSD, 1 vCPU",
            ),
            DatabaseOption(
                provider="render",
                service_name="PostgreSQL",
                engine="PostgreSQL",
                storage_gb=50,
                ram_gb=4.0,
                monthly_cost_usd=30.00,
                managed=True,
                notes="Standard: 4 GB RAM, 50 GB SSD, 2 vCPU",
            ),
            DatabaseOption(
                provider="render",
                service_name="PostgreSQL",
                engine="PostgreSQL",
                storage_gb=100,
                ram_gb=8.0,
                monthly_cost_usd=95.00,
                managed=True,
                notes="Pro: 8 GB RAM, 100 GB SSD, 2 vCPU, high availability",
            ),
            DatabaseOption(
                provider="render",
                service_name="Redis",
                engine="Redis",
                storage_gb=0,
                ram_gb=0.025,
                monthly_cost_usd=0.0,
                managed=True,
                notes="Free plan: 25 MB, no persistence. Expires after 90 days.",
            ),
            DatabaseOption(
                provider="render",
                service_name="Redis",
                engine="Redis",
                storage_gb=0,
                ram_gb=0.05,
                monthly_cost_usd=10.00,
                managed=True,
                notes="Starter: 50 MB with persistence",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="render",
            services=[
                {
                    "service": "Static Sites",
                    "description": "Unlimited free static sites with global CDN, auto-deploy",
                    "duration": "Always free",
                },
                {
                    "service": "Web Services",
                    "description": "Free web service (512 MB RAM). Spins down after 15 min idle.",
                    "duration": "Always free",
                },
                {
                    "service": "PostgreSQL",
                    "description": "Free PostgreSQL database (1 GB, 256 MB RAM). Expires after 90 days.",
                    "duration": "90 days",
                },
                {
                    "service": "Redis",
                    "description": "Free Redis instance (25 MB, no persistence). Expires after 90 days.",
                    "duration": "90 days",
                },
                {
                    "service": "Cron Jobs",
                    "description": "100 cron job hours/month free",
                    "duration": "Always free",
                },
            ],
            always_free=True,
            duration_months=None,
            notes=(
                "Static sites and web services with spin-down are always free. "
                "Free databases expire after 90 days (must recreate). "
                "Good for hobby projects and prototypes."
            ),
        )
