"""Fly.io provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class FlyioProvider(CloudProvider):
    """Fly.io — deploy app servers close to users globally."""

    @property
    def name(self) -> str:
        return "Fly.io"

    @property
    def slug(self) -> str:
        return "flyio"

    @property
    def website(self) -> str:
        return "https://fly.io"

    @property
    def description(self) -> str:
        return (
            "Fly.io runs app servers close to users worldwide using Firecracker microVMs. "
            "Great for globally distributed apps, low-latency APIs, and full-stack apps. "
            "Supports Docker containers with built-in Anycast networking."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "iad",  # Ashburn, Virginia
            "ord",  # Chicago
            "dfw",  # Dallas
            "lax",  # Los Angeles
            "sea",  # Seattle
            "sjc",  # San Jose
            "yyz",  # Toronto
            "lhr",  # London
            "ams",  # Amsterdam
            "fra",  # Frankfurt
            "cdg",  # Paris
            "arn",  # Stockholm
            "nrt",  # Tokyo
            "hkg",  # Hong Kong
            "sin",  # Singapore
            "syd",  # Sydney
            "bom",  # Mumbai
            "gru",  # Sao Paulo
            "jnb",  # Johannesburg
        ]

    @property
    def has_free_tier(self) -> bool:
        return True

    @property
    def supports_gpu(self) -> bool:
        return True

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            # Shared CPU Machines
            ComputeOption(
                provider="flyio",
                service_name="Machines",
                instance_type="shared-cpu-1x-256mb",
                vcpus=1,
                ram_gb=0.25,
                storage_gb=0,
                monthly_cost_usd=3.19,
                hourly_cost_usd=0.00437,
                region="iad",
                notes="Shared CPU, smallest. Free allowance covers up to 3 shared-1x-256mb machines.",
            ),
            ComputeOption(
                provider="flyio",
                service_name="Machines",
                instance_type="shared-cpu-1x-1gb",
                vcpus=1,
                ram_gb=1.0,
                storage_gb=0,
                monthly_cost_usd=5.70,
                hourly_cost_usd=0.00781,
                region="iad",
                notes="Shared CPU, 1 GB RAM",
            ),
            ComputeOption(
                provider="flyio",
                service_name="Machines",
                instance_type="shared-cpu-2x-2gb",
                vcpus=2,
                ram_gb=2.0,
                storage_gb=0,
                monthly_cost_usd=15.44,
                hourly_cost_usd=0.02116,
                region="iad",
                notes="Shared CPU, 2 GB RAM",
            ),
            ComputeOption(
                provider="flyio",
                service_name="Machines",
                instance_type="shared-cpu-4x-4gb",
                vcpus=4,
                ram_gb=4.0,
                storage_gb=0,
                monthly_cost_usd=30.88,
                hourly_cost_usd=0.04231,
                region="iad",
                notes="Shared CPU, 4 GB RAM",
            ),
            # Performance (dedicated) CPU Machines
            ComputeOption(
                provider="flyio",
                service_name="Machines",
                instance_type="performance-1x-1gb",
                vcpus=1,
                ram_gb=1.0,
                storage_gb=0,
                monthly_cost_usd=21.17,
                hourly_cost_usd=0.02900,
                region="iad",
                notes="Dedicated CPU (performance)",
            ),
            ComputeOption(
                provider="flyio",
                service_name="Machines",
                instance_type="performance-2x-2gb",
                vcpus=2,
                ram_gb=2.0,
                storage_gb=0,
                monthly_cost_usd=42.34,
                hourly_cost_usd=0.05800,
                region="iad",
                notes="Dedicated CPU (performance)",
            ),
            ComputeOption(
                provider="flyio",
                service_name="Machines",
                instance_type="performance-4x-8gb",
                vcpus=4,
                ram_gb=8.0,
                storage_gb=0,
                monthly_cost_usd=93.62,
                hourly_cost_usd=0.12824,
                region="iad",
                notes="Dedicated CPU (performance)",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return [
            DatabaseOption(
                provider="flyio",
                service_name="Fly Postgres",
                engine="PostgreSQL",
                storage_gb=10,
                ram_gb=1.0,
                monthly_cost_usd=5.70,
                managed=False,
                notes="Self-managed Postgres on Fly Machines (shared-cpu-1x). Automated with fly pg.",
            ),
            DatabaseOption(
                provider="flyio",
                service_name="Fly Postgres",
                engine="PostgreSQL",
                storage_gb=40,
                ram_gb=2.0,
                monthly_cost_usd=15.44,
                managed=False,
                notes="Self-managed Postgres on Fly Machines (shared-cpu-2x). You manage backups/HA.",
            ),
            DatabaseOption(
                provider="flyio",
                service_name="LiteFS (SQLite)",
                engine="SQLite",
                storage_gb=10,
                monthly_cost_usd=0.0,
                managed=False,
                notes="Distributed SQLite via LiteFS. Runs on same machine as app. Free (just compute cost).",
            ),
        ]

    def get_gpu_options(self) -> list[GPUOption]:
        return [
            GPUOption(
                provider="flyio",
                service_name="Machines",
                gpu_type="L40S",
                gpu_count=1,
                gpu_vram_gb=48,
                vcpus=8,
                ram_gb=32.0,
                hourly_cost_usd=2.50,
                monthly_cost_usd=1825.00,
                notes="NVIDIA L40S on Fly GPU Machines",
            ),
            GPUOption(
                provider="flyio",
                service_name="Machines",
                gpu_type="A100 40GB PCIe",
                gpu_count=1,
                gpu_vram_gb=40,
                vcpus=8,
                ram_gb=32.0,
                hourly_cost_usd=2.50,
                monthly_cost_usd=1825.00,
                notes="NVIDIA A100 40GB on Fly GPU Machines",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="flyio",
            services=[
                {
                    "service": "Machines",
                    "description": "Up to 3 shared-cpu-1x 256MB VMs",
                    "duration": "Always free",
                },
                {
                    "service": "Volumes",
                    "description": "1 GB persistent volume storage",
                    "duration": "Always free",
                },
                {
                    "service": "Bandwidth",
                    "description": "100 GB outbound data transfer per month",
                    "duration": "Always free",
                },
                {
                    "service": "Anycast IPs",
                    "description": "Shared Anycast IPv4, dedicated IPv6",
                    "duration": "Always free",
                },
            ],
            always_free=True,
            duration_months=None,
            notes="Free allowances apply to all accounts. Enough to run small apps. Credit card required.",
        )
