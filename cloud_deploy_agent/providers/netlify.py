"""Netlify provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class NetlifyProvider(CloudProvider):
    """Netlify — web platform for static sites and serverless functions."""

    @property
    def name(self) -> str:
        return "Netlify"

    @property
    def slug(self) -> str:
        return "netlify"

    @property
    def website(self) -> str:
        return "https://www.netlify.com"

    @property
    def description(self) -> str:
        return (
            "Netlify is a web platform for building, deploying, and scaling modern "
            "web projects. Offers static hosting with global CDN, serverless functions, "
            "edge functions, forms, identity, and more. Great for Jamstack sites."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "us-east-1",   # Primary (AWS-backed)
            "eu-central-1", # Europe
            "ap-southeast-1", # Asia Pacific
            "ap-southeast-2", # Australia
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
                provider="netlify",
                service_name="Netlify Hosting",
                instance_type="starter",
                vcpus=0,
                ram_gb=0.0,
                storage_gb=0,
                monthly_cost_usd=0.0,
                hourly_cost_usd=None,
                region="us-east-1",
                notes="Starter: 100 GB bandwidth/mo, 300 build minutes/mo, 1 concurrent build",
            ),
            # Pro
            ComputeOption(
                provider="netlify",
                service_name="Netlify Hosting",
                instance_type="pro",
                vcpus=0,
                ram_gb=0.0,
                storage_gb=0,
                monthly_cost_usd=19.00,
                hourly_cost_usd=None,
                region="us-east-1",
                notes="Pro: $19/mo/member. 1 TB bandwidth, 25K build minutes, 3 concurrent builds.",
            ),
            # Serverless Functions
            ComputeOption(
                provider="netlify",
                service_name="Netlify Functions",
                instance_type="functions-1024mb",
                vcpus=0,
                ram_gb=1.0,
                storage_gb=0,
                monthly_cost_usd=0.0,
                hourly_cost_usd=None,
                region="us-east-1",
                notes="125K invocations/mo + 100 hrs free on Starter. $25/500K additional. Powered by AWS Lambda.",
            ),
            # Edge Functions
            ComputeOption(
                provider="netlify",
                service_name="Edge Functions",
                instance_type="edge",
                vcpus=0,
                ram_gb=0.128,
                storage_gb=0,
                monthly_cost_usd=0.0,
                hourly_cost_usd=None,
                region="us-east-1",
                notes="Included with all plans. Runs on Deno Deploy edge network. 3M invocations/mo free.",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return [
            DatabaseOption(
                provider="netlify",
                service_name="Netlify Blobs",
                engine="Blob Storage",
                storage_gb=0,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="Key-value blob storage for Netlify sites. Included in all plans.",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="netlify",
            services=[
                {
                    "service": "Static Hosting",
                    "description": "100 GB bandwidth/mo, global CDN, auto-deploy from Git",
                    "duration": "Always free",
                },
                {
                    "service": "Build Minutes",
                    "description": "300 build minutes/month",
                    "duration": "Always free",
                },
                {
                    "service": "Serverless Functions",
                    "description": "125K invocations/month, 100 hours runtime",
                    "duration": "Always free",
                },
                {
                    "service": "Edge Functions",
                    "description": "3 million invocations/month",
                    "duration": "Always free",
                },
                {
                    "service": "Forms",
                    "description": "100 form submissions/month",
                    "duration": "Always free",
                },
                {
                    "service": "Identity",
                    "description": "1,000 active users, basic auth",
                    "duration": "Always free",
                },
            ],
            always_free=True,
            duration_months=None,
            notes=(
                "Netlify Starter plan is free forever. Very generous for static sites and Jamstack. "
                "Supports custom domains, HTTPS, and deploy previews on all plans."
            ),
        )
