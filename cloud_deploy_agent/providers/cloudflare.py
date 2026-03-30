"""Cloudflare provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class CloudflareProvider(CloudProvider):
    """Cloudflare — edge computing, Workers, Pages, and developer platform."""

    @property
    def name(self) -> str:
        return "Cloudflare"

    @property
    def slug(self) -> str:
        return "cloudflare"

    @property
    def website(self) -> str:
        return "https://www.cloudflare.com"

    @property
    def description(self) -> str:
        return (
            "Cloudflare offers a global edge network with Workers (serverless), "
            "Pages (static/SSR hosting), R2 (S3-compatible storage with zero egress), "
            "D1 (SQLite database), KV, Durable Objects, and Queues. "
            "Known for zero egress fees and a very generous free tier."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "global",  # Cloudflare runs on 300+ edge locations worldwide
        ]

    @property
    def has_free_tier(self) -> bool:
        return True

    @property
    def supports_gpu(self) -> bool:
        return True

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            # Workers (free)
            ComputeOption(
                provider="cloudflare",
                service_name="Workers",
                instance_type="workers-free",
                vcpus=0,
                ram_gb=0.128,
                storage_gb=0,
                monthly_cost_usd=0.0,
                hourly_cost_usd=None,
                region="global",
                notes="Free: 100K requests/day, 10ms CPU time/invocation. Runs on 300+ edge locations.",
            ),
            # Workers Paid
            ComputeOption(
                provider="cloudflare",
                service_name="Workers",
                instance_type="workers-paid",
                vcpus=0,
                ram_gb=0.128,
                storage_gb=0,
                monthly_cost_usd=5.00,
                hourly_cost_usd=None,
                region="global",
                notes="Workers Paid: $5/mo includes 10M requests. $0.30/M additional. 30s CPU time.",
            ),
            # Pages (free)
            ComputeOption(
                provider="cloudflare",
                service_name="Pages",
                instance_type="pages-free",
                vcpus=0,
                ram_gb=0.0,
                storage_gb=0,
                monthly_cost_usd=0.0,
                hourly_cost_usd=None,
                region="global",
                notes="Free: unlimited bandwidth, 500 builds/mo, 1 concurrent build. Static + SSR.",
            ),
            # Pages Pro
            ComputeOption(
                provider="cloudflare",
                service_name="Pages",
                instance_type="pages-pro",
                vcpus=0,
                ram_gb=0.0,
                storage_gb=0,
                monthly_cost_usd=20.00,
                hourly_cost_usd=None,
                region="global",
                notes="Pro plan: $20/mo. 5K builds/mo, 5 concurrent builds. Unlimited bandwidth.",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return [
            # D1 (SQLite)
            DatabaseOption(
                provider="cloudflare",
                service_name="D1",
                engine="SQLite",
                storage_gb=5,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="Free: 5 GB storage, 5M rows read/day, 100K rows written/day. Serverless SQLite at edge.",
            ),
            DatabaseOption(
                provider="cloudflare",
                service_name="D1",
                engine="SQLite",
                storage_gb=50,
                ram_gb=None,
                monthly_cost_usd=5.00,
                managed=True,
                notes="Workers Paid plan: $0.75/M reads, $1.00/M writes beyond free. 50 GB included.",
            ),
            # KV
            DatabaseOption(
                provider="cloudflare",
                service_name="KV",
                engine="Key-Value",
                storage_gb=1,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="Free: 100K reads/day, 1K writes/day, 1 GB storage. Eventually consistent.",
            ),
            # R2 (object storage)
            DatabaseOption(
                provider="cloudflare",
                service_name="R2",
                engine="Object Storage (S3-compatible)",
                storage_gb=10,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="Free: 10 GB storage, 1M Class A ops, 10M Class B ops/mo. ZERO egress fees always.",
            ),
            DatabaseOption(
                provider="cloudflare",
                service_name="R2",
                engine="Object Storage (S3-compatible)",
                storage_gb=100,
                ram_gb=None,
                monthly_cost_usd=1.50,
                managed=True,
                notes="$0.015/GB-mo storage. ZERO egress fees. S3-compatible API.",
            ),
            # Durable Objects
            DatabaseOption(
                provider="cloudflare",
                service_name="Durable Objects",
                engine="Durable Objects (stateful)",
                storage_gb=1,
                ram_gb=None,
                monthly_cost_usd=5.00,
                managed=True,
                notes="Workers Paid plan required. $0.15/M requests, $0.20/GB-mo storage. Strongly consistent.",
            ),
        ]

    def get_gpu_options(self) -> list[GPUOption]:
        return [
            GPUOption(
                provider="cloudflare",
                service_name="Workers AI",
                gpu_type="Inference GPU",
                gpu_count=0,
                gpu_vram_gb=0,
                vcpus=0,
                ram_gb=0.0,
                hourly_cost_usd=0.0,
                monthly_cost_usd=0.0,
                notes="Workers AI: 10K neurons/day free. Run LLMs (Llama, Mistral), image models, embeddings at edge. $0.011/1K neurons beyond free.",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="cloudflare",
            services=[
                {
                    "service": "Workers",
                    "description": "100K requests/day, 10ms CPU time per invocation",
                    "duration": "Always free",
                },
                {
                    "service": "Pages",
                    "description": "Unlimited sites, unlimited bandwidth, 500 builds/mo",
                    "duration": "Always free",
                },
                {
                    "service": "R2 Storage",
                    "description": "10 GB storage, zero egress fees, 10M reads/mo",
                    "duration": "Always free",
                },
                {
                    "service": "D1 Database",
                    "description": "5 GB SQLite storage, 5M rows read/day, 100K rows written/day",
                    "duration": "Always free",
                },
                {
                    "service": "KV",
                    "description": "1 GB storage, 100K reads/day, 1K writes/day",
                    "duration": "Always free",
                },
                {
                    "service": "Workers AI",
                    "description": "10,000 neurons/day free for AI inference",
                    "duration": "Always free",
                },
                {
                    "service": "CDN / DDoS / SSL",
                    "description": "Unlimited CDN, DDoS protection, and SSL certificates",
                    "duration": "Always free",
                },
                {
                    "service": "Email Routing",
                    "description": "Unlimited email routing for custom domains",
                    "duration": "Always free",
                },
            ],
            always_free=True,
            duration_months=None,
            notes=(
                "Cloudflare has one of the most generous free tiers in the industry. "
                "R2 has zero egress fees (unlike S3). Pages has unlimited bandwidth. "
                "Workers run on 300+ edge locations. Great for full-stack edge apps."
            ),
        )
