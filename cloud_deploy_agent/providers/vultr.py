"""Vultr cloud provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class VultrProvider(CloudProvider):
    """Vultr — global cloud compute with competitive pricing."""

    @property
    def name(self) -> str:
        return "Vultr"

    @property
    def slug(self) -> str:
        return "vultr"

    @property
    def website(self) -> str:
        return "https://www.vultr.com"

    @property
    def description(self) -> str:
        return (
            "Vultr provides cloud compute, bare metal, and managed databases across "
            "32 global locations. Known for simple pricing, fast provisioning, and "
            "a wide range of server locations."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "ewr",   # New Jersey
            "ord",   # Chicago
            "dfw",   # Dallas
            "lax",   # Los Angeles
            "atl",   # Atlanta
            "mia",   # Miami
            "sea",   # Seattle
            "ams",   # Amsterdam
            "lhr",   # London
            "fra",   # Frankfurt
            "cdg",   # Paris
            "nrt",   # Tokyo
            "sgp",   # Singapore
            "syd",   # Sydney
            "icn",   # Seoul
            "blr",   # Bangalore
        ]

    @property
    def has_free_tier(self) -> bool:
        return False

    @property
    def supports_gpu(self) -> bool:
        return True

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            # Cloud Compute (shared / regular performance)
            ComputeOption(
                provider="vultr",
                service_name="Cloud Compute",
                instance_type="vc2-1c-1gb",
                vcpus=1,
                ram_gb=1.0,
                storage_gb=25,
                monthly_cost_usd=5.00,
                hourly_cost_usd=0.00744,
                region="ewr",
                notes="Regular performance, AMD/Intel shared",
            ),
            ComputeOption(
                provider="vultr",
                service_name="Cloud Compute",
                instance_type="vc2-1c-2gb",
                vcpus=1,
                ram_gb=2.0,
                storage_gb=50,
                monthly_cost_usd=10.00,
                hourly_cost_usd=0.01488,
                region="ewr",
                notes="Regular performance",
            ),
            ComputeOption(
                provider="vultr",
                service_name="Cloud Compute",
                instance_type="vc2-2c-4gb",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=80,
                monthly_cost_usd=20.00,
                hourly_cost_usd=0.02976,
                region="ewr",
                notes="Regular performance",
            ),
            ComputeOption(
                provider="vultr",
                service_name="Cloud Compute",
                instance_type="vc2-4c-8gb",
                vcpus=4,
                ram_gb=8.0,
                storage_gb=160,
                monthly_cost_usd=40.00,
                hourly_cost_usd=0.05952,
                region="ewr",
                notes="Regular performance",
            ),
            # High Performance (AMD EPYC / NVMe)
            ComputeOption(
                provider="vultr",
                service_name="Cloud Compute",
                instance_type="vhp-1c-1gb",
                vcpus=1,
                ram_gb=1.0,
                storage_gb=25,
                monthly_cost_usd=6.00,
                hourly_cost_usd=0.00893,
                region="ewr",
                notes="High performance, AMD EPYC, NVMe SSD",
            ),
            ComputeOption(
                provider="vultr",
                service_name="Cloud Compute",
                instance_type="vhp-1c-2gb",
                vcpus=1,
                ram_gb=2.0,
                storage_gb=50,
                monthly_cost_usd=12.00,
                hourly_cost_usd=0.01786,
                region="ewr",
                notes="High performance, AMD EPYC, NVMe SSD",
            ),
            ComputeOption(
                provider="vultr",
                service_name="Cloud Compute",
                instance_type="vhp-2c-4gb",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=100,
                monthly_cost_usd=24.00,
                hourly_cost_usd=0.03571,
                region="ewr",
                notes="High performance, AMD EPYC, NVMe SSD",
            ),
            ComputeOption(
                provider="vultr",
                service_name="Cloud Compute",
                instance_type="vhp-4c-8gb",
                vcpus=4,
                ram_gb=8.0,
                storage_gb=200,
                monthly_cost_usd=48.00,
                hourly_cost_usd=0.07143,
                region="ewr",
                notes="High performance, AMD EPYC, NVMe SSD",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return [
            DatabaseOption(
                provider="vultr",
                service_name="Managed Database",
                engine="PostgreSQL",
                storage_gb=40,
                ram_gb=1.0,
                monthly_cost_usd=15.00,
                managed=True,
                notes="Vultr Managed Database, 1 vCPU, 1 GB RAM, single node",
            ),
            DatabaseOption(
                provider="vultr",
                service_name="Managed Database",
                engine="PostgreSQL",
                storage_gb=80,
                ram_gb=2.0,
                monthly_cost_usd=30.00,
                managed=True,
                notes="Vultr Managed Database, 1 vCPU, 2 GB RAM, single node",
            ),
            DatabaseOption(
                provider="vultr",
                service_name="Managed Database",
                engine="PostgreSQL",
                storage_gb=160,
                ram_gb=4.0,
                monthly_cost_usd=60.00,
                managed=True,
                notes="Vultr Managed Database, 2 vCPU, 4 GB RAM, single node",
            ),
            DatabaseOption(
                provider="vultr",
                service_name="Managed Database",
                engine="MySQL",
                storage_gb=40,
                ram_gb=1.0,
                monthly_cost_usd=15.00,
                managed=True,
                notes="Vultr Managed Database, 1 vCPU, 1 GB RAM, single node",
            ),
            DatabaseOption(
                provider="vultr",
                service_name="Managed Database",
                engine="Redis",
                storage_gb=0,
                ram_gb=1.0,
                monthly_cost_usd=15.00,
                managed=True,
                notes="Managed Redis, 1 vCPU, 1 GB RAM",
            ),
        ]

    def get_gpu_options(self) -> list[GPUOption]:
        return [
            GPUOption(
                provider="vultr",
                service_name="Cloud GPU",
                gpu_type="A100 80GB",
                gpu_count=1,
                gpu_vram_gb=80,
                vcpus=12,
                ram_gb=120.0,
                hourly_cost_usd=2.28,
                monthly_cost_usd=1664.40,
                notes="NVIDIA A100 80GB, NVMe SSD",
            ),
            GPUOption(
                provider="vultr",
                service_name="Cloud GPU",
                gpu_type="A40",
                gpu_count=1,
                gpu_vram_gb=48,
                vcpus=8,
                ram_gb=60.0,
                hourly_cost_usd=0.74,
                monthly_cost_usd=540.20,
                notes="NVIDIA A40 48GB",
            ),
            GPUOption(
                provider="vultr",
                service_name="Cloud GPU",
                gpu_type="L40S",
                gpu_count=1,
                gpu_vram_gb=48,
                vcpus=12,
                ram_gb=120.0,
                hourly_cost_usd=1.49,
                monthly_cost_usd=1087.70,
                notes="NVIDIA L40S 48GB",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="vultr",
            services=[
                {
                    "service": "Trial Credit",
                    "description": "$250 credit for 30 days for new accounts",
                    "duration": "30 days",
                },
            ],
            always_free=False,
            duration_months=1,
            notes="No permanent free tier. $250 trial credit for new accounts valid for 30 days.",
        )
