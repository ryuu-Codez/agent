"""Vercel provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class VercelProvider(CloudProvider):
    """Vercel — frontend cloud with edge functions and serverless."""

    @property
    def name(self) -> str:
        return "Vercel"

    @property
    def slug(self) -> str:
        return "vercel"

    @property
    def website(self) -> str:
        return "https://vercel.com"

    @property
    def description(self) -> str:
        return (
            "Vercel is the platform for frontend frameworks and static sites. "
            "Created by the makers of Next.js. Offers serverless functions, "
            "edge functions, and a global CDN. Best for Next.js, React, and Jamstack apps."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "iad1",  # Washington DC
            "sfo1",  # San Francisco
            "pdx1",  # Portland
            "cle1",  # Cleveland
            "dub1",  # Dublin
            "lhr1",  # London
            "fra1",  # Frankfurt
            "arn1",  # Stockholm
            "hnd1",  # Tokyo
            "icn1",  # Seoul
            "sin1",  # Singapore
            "syd1",  # Sydney
            "gru1",  # Sao Paulo
            "bom1",  # Mumbai
        ]

    @property
    def has_free_tier(self) -> bool:
        return True

    @property
    def supports_gpu(self) -> bool:
        return False

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            # Hobby (free)
            ComputeOption(
                provider="vercel",
                service_name="Vercel Hosting",
                instance_type="hobby",
                vcpus=0,
                ram_gb=1.0,
                storage_gb=0,
                monthly_cost_usd=0.0,
                hourly_cost_usd=None,
                region="iad1",
                notes="Hobby plan: free for personal use. 100 GB bandwidth, 100K serverless function invocations.",
            ),
            # Pro
            ComputeOption(
                provider="vercel",
                service_name="Vercel Hosting",
                instance_type="pro",
                vcpus=0,
                ram_gb=3.0,
                storage_gb=0,
                monthly_cost_usd=20.00,
                hourly_cost_usd=None,
                region="iad1",
                notes="Pro plan: $20/mo/member. 1 TB bandwidth, 1M serverless invocations included. Additional usage billed.",
            ),
            # Serverless Functions
            ComputeOption(
                provider="vercel",
                service_name="Serverless Functions",
                instance_type="serverless-1024mb",
                vcpus=0,
                ram_gb=1.0,
                storage_gb=0,
                monthly_cost_usd=0.0,
                hourly_cost_usd=None,
                region="iad1",
                notes="Pay per invocation: $0.60/M invocations on Pro. 100K free on Hobby, 1M free on Pro.",
            ),
            # Edge Functions
            ComputeOption(
                provider="vercel",
                service_name="Edge Functions",
                instance_type="edge",
                vcpus=0,
                ram_gb=0.128,
                storage_gb=0,
                monthly_cost_usd=0.0,
                hourly_cost_usd=None,
                region="iad1",
                notes="Edge runtime (V8 isolates). Same free allowance as serverless. Sub-millisecond cold starts.",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return [
            DatabaseOption(
                provider="vercel",
                service_name="Vercel Postgres",
                engine="PostgreSQL",
                storage_gb=0.256,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="Hobby: 256 MB storage, 60 compute hours. Powered by Neon serverless Postgres.",
            ),
            DatabaseOption(
                provider="vercel",
                service_name="Vercel Postgres",
                engine="PostgreSQL",
                storage_gb=10,
                ram_gb=None,
                monthly_cost_usd=20.00,
                managed=True,
                notes="Pro: starting at $0.10/GB storage + $0.10/compute hour beyond included.",
            ),
            DatabaseOption(
                provider="vercel",
                service_name="Vercel KV",
                engine="Redis (KV)",
                storage_gb=0.256,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="Hobby: 256 MB storage, 30K requests/day. Powered by Upstash Redis.",
            ),
            DatabaseOption(
                provider="vercel",
                service_name="Vercel Blob",
                engine="Blob Storage",
                storage_gb=0.5,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="Hobby: 500 MB storage, 1 GB transfer. Flat blob storage.",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="vercel",
            services=[
                {
                    "service": "Hosting",
                    "description": "Unlimited static sites, 100 GB bandwidth/mo, auto-deploy from Git",
                    "duration": "Always free",
                },
                {
                    "service": "Serverless Functions",
                    "description": "100K invocations/month, 100 GB-hours execution",
                    "duration": "Always free",
                },
                {
                    "service": "Edge Functions",
                    "description": "Included with serverless allowance",
                    "duration": "Always free",
                },
                {
                    "service": "Vercel Postgres",
                    "description": "256 MB storage, 60 compute hours/mo",
                    "duration": "Always free",
                },
                {
                    "service": "Vercel KV",
                    "description": "256 MB storage, 30K requests/day",
                    "duration": "Always free",
                },
                {
                    "service": "Vercel Blob",
                    "description": "500 MB storage, 1 GB transfer/mo",
                    "duration": "Always free",
                },
                {
                    "service": "Web Analytics",
                    "description": "Basic analytics included",
                    "duration": "Always free",
                },
            ],
            always_free=True,
            duration_months=None,
            notes=(
                "Vercel Hobby plan is free forever for personal/non-commercial use. "
                "Includes hosting, serverless, edge, and storage. "
                "Commercial use requires Pro plan ($20/mo/member)."
            ),
        )
