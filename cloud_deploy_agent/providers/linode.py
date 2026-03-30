"""Linode (Akamai Cloud) provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class LinodeProvider(CloudProvider):
    """Linode (Akamai) — simple, affordable Linux cloud hosting."""

    @property
    def name(self) -> str:
        return "Linode (Akamai)"

    @property
    def slug(self) -> str:
        return "linode"

    @property
    def website(self) -> str:
        return "https://www.linode.com"

    @property
    def description(self) -> str:
        return (
            "Linode, now part of Akamai, offers simple and affordable Linux cloud "
            "compute, managed databases, Kubernetes, and block/object storage across "
            "global data centers."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "us-east",      # Newark
            "us-central",   # Dallas
            "us-west",      # Fremont
            "us-southeast", # Atlanta
            "us-iad",       # Washington DC
            "us-ord",       # Chicago
            "us-sea",       # Seattle
            "us-lax",       # Los Angeles
            "us-mia",       # Miami
            "eu-west",      # London
            "eu-central",   # Frankfurt
            "ap-south",     # Singapore
            "ap-northeast", # Tokyo
            "ap-west",      # Mumbai
            "ap-southeast", # Sydney
            "ca-central",   # Toronto
        ]

    @property
    def has_free_tier(self) -> bool:
        return False

    @property
    def supports_gpu(self) -> bool:
        return False

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            # Shared CPU (Nanode / Linode)
            ComputeOption(
                provider="linode",
                service_name="Linode",
                instance_type="g6-nanode-1",
                vcpus=1,
                ram_gb=1.0,
                storage_gb=25,
                monthly_cost_usd=5.00,
                hourly_cost_usd=0.0075,
                region="us-east",
                notes="Nanode, shared CPU, 1 TB transfer",
            ),
            ComputeOption(
                provider="linode",
                service_name="Linode",
                instance_type="g6-standard-1",
                vcpus=1,
                ram_gb=2.0,
                storage_gb=50,
                monthly_cost_usd=10.00,
                hourly_cost_usd=0.015,
                region="us-east",
                notes="Shared CPU, 2 TB transfer",
            ),
            ComputeOption(
                provider="linode",
                service_name="Linode",
                instance_type="g6-standard-2",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=80,
                monthly_cost_usd=20.00,
                hourly_cost_usd=0.03,
                region="us-east",
                notes="Shared CPU, 4 TB transfer",
            ),
            ComputeOption(
                provider="linode",
                service_name="Linode",
                instance_type="g6-standard-4",
                vcpus=4,
                ram_gb=8.0,
                storage_gb=160,
                monthly_cost_usd=40.00,
                hourly_cost_usd=0.06,
                region="us-east",
                notes="Shared CPU, 5 TB transfer",
            ),
            ComputeOption(
                provider="linode",
                service_name="Linode",
                instance_type="g6-standard-6",
                vcpus=6,
                ram_gb=16.0,
                storage_gb=320,
                monthly_cost_usd=80.00,
                hourly_cost_usd=0.12,
                region="us-east",
                notes="Shared CPU, 8 TB transfer",
            ),
            # Dedicated CPU
            ComputeOption(
                provider="linode",
                service_name="Linode",
                instance_type="g6-dedicated-2",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=80,
                monthly_cost_usd=30.00,
                hourly_cost_usd=0.045,
                region="us-east",
                notes="Dedicated CPU, 4 TB transfer",
            ),
            ComputeOption(
                provider="linode",
                service_name="Linode",
                instance_type="g6-dedicated-4",
                vcpus=4,
                ram_gb=8.0,
                storage_gb=160,
                monthly_cost_usd=60.00,
                hourly_cost_usd=0.09,
                region="us-east",
                notes="Dedicated CPU, 5 TB transfer",
            ),
            ComputeOption(
                provider="linode",
                service_name="Linode",
                instance_type="g6-dedicated-8",
                vcpus=8,
                ram_gb=16.0,
                storage_gb=320,
                monthly_cost_usd=120.00,
                hourly_cost_usd=0.18,
                region="us-east",
                notes="Dedicated CPU, 6 TB transfer",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return [
            DatabaseOption(
                provider="linode",
                service_name="Managed Database",
                engine="PostgreSQL",
                storage_gb=15,
                ram_gb=1.0,
                monthly_cost_usd=15.00,
                managed=True,
                notes="Dedicated 1 vCPU, 1 node",
            ),
            DatabaseOption(
                provider="linode",
                service_name="Managed Database",
                engine="PostgreSQL",
                storage_gb=30,
                ram_gb=2.0,
                monthly_cost_usd=30.00,
                managed=True,
                notes="Dedicated 1 vCPU, 1 node",
            ),
            DatabaseOption(
                provider="linode",
                service_name="Managed Database",
                engine="PostgreSQL",
                storage_gb=60,
                ram_gb=4.0,
                monthly_cost_usd=60.00,
                managed=True,
                notes="Dedicated 2 vCPU, 1 node",
            ),
            DatabaseOption(
                provider="linode",
                service_name="Managed Database",
                engine="MySQL",
                storage_gb=15,
                ram_gb=1.0,
                monthly_cost_usd=15.00,
                managed=True,
                notes="Dedicated 1 vCPU, 1 node",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="linode",
            services=[
                {
                    "service": "Trial Credit",
                    "description": "$100 credit for 60 days for new accounts",
                    "duration": "60 days",
                },
            ],
            always_free=False,
            duration_months=2,
            notes="No permanent free tier. $100 trial credit for 60 days for new accounts.",
        )
