"""DigitalOcean cloud provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class DigitalOceanProvider(CloudProvider):
    """DigitalOcean — developer-friendly cloud with simple pricing."""

    @property
    def name(self) -> str:
        return "DigitalOcean"

    @property
    def slug(self) -> str:
        return "digitalocean"

    @property
    def website(self) -> str:
        return "https://www.digitalocean.com"

    @property
    def description(self) -> str:
        return (
            "DigitalOcean is a developer-friendly cloud platform with simple, "
            "predictable pricing. Known for Droplets (VPS), managed databases, "
            "Kubernetes, and App Platform (PaaS)."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "nyc1", "nyc3", "sfo3", "tor1",
            "ams3", "lon1", "fra1",
            "sgp1", "blr1", "syd1",
        ]

    @property
    def has_free_tier(self) -> bool:
        return False

    @property
    def supports_gpu(self) -> bool:
        return True

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            # Basic (shared CPU) Droplets
            ComputeOption(
                provider="digitalocean",
                service_name="Droplet",
                instance_type="s-1vcpu-512mb-10gb",
                vcpus=1,
                ram_gb=0.5,
                storage_gb=10,
                monthly_cost_usd=4.00,
                hourly_cost_usd=0.00595,
                region="nyc1",
                notes="Basic shared CPU, smallest droplet",
            ),
            ComputeOption(
                provider="digitalocean",
                service_name="Droplet",
                instance_type="s-1vcpu-1gb",
                vcpus=1,
                ram_gb=1.0,
                storage_gb=25,
                monthly_cost_usd=6.00,
                hourly_cost_usd=0.00893,
                region="nyc1",
                notes="Basic shared CPU",
            ),
            ComputeOption(
                provider="digitalocean",
                service_name="Droplet",
                instance_type="s-1vcpu-2gb",
                vcpus=1,
                ram_gb=2.0,
                storage_gb=50,
                monthly_cost_usd=12.00,
                hourly_cost_usd=0.01786,
                region="nyc1",
                notes="Basic shared CPU",
            ),
            ComputeOption(
                provider="digitalocean",
                service_name="Droplet",
                instance_type="s-2vcpu-2gb",
                vcpus=2,
                ram_gb=2.0,
                storage_gb=60,
                monthly_cost_usd=18.00,
                hourly_cost_usd=0.02679,
                region="nyc1",
                notes="Basic shared CPU",
            ),
            ComputeOption(
                provider="digitalocean",
                service_name="Droplet",
                instance_type="s-2vcpu-4gb",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=80,
                monthly_cost_usd=24.00,
                hourly_cost_usd=0.03571,
                region="nyc1",
                notes="Basic shared CPU",
            ),
            ComputeOption(
                provider="digitalocean",
                service_name="Droplet",
                instance_type="s-4vcpu-8gb",
                vcpus=4,
                ram_gb=8.0,
                storage_gb=160,
                monthly_cost_usd=48.00,
                hourly_cost_usd=0.07143,
                region="nyc1",
                notes="Basic shared CPU",
            ),
            # Dedicated CPU Droplets
            ComputeOption(
                provider="digitalocean",
                service_name="Droplet",
                instance_type="c-2-4gib",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=50,
                monthly_cost_usd=42.00,
                hourly_cost_usd=0.0625,
                region="nyc1",
                notes="Dedicated CPU (CPU-optimized)",
            ),
            ComputeOption(
                provider="digitalocean",
                service_name="Droplet",
                instance_type="g-2vcpu-8gb",
                vcpus=2,
                ram_gb=8.0,
                storage_gb=50,
                monthly_cost_usd=63.00,
                hourly_cost_usd=0.09375,
                region="nyc1",
                notes="General purpose dedicated CPU",
            ),
            # App Platform
            ComputeOption(
                provider="digitalocean",
                service_name="App Platform",
                instance_type="basic-xxs",
                vcpus=1,
                ram_gb=0.5,
                storage_gb=0,
                monthly_cost_usd=5.00,
                hourly_cost_usd=None,
                region="nyc1",
                notes="PaaS, auto-deploy from Git. Static sites free.",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return [
            DatabaseOption(
                provider="digitalocean",
                service_name="Managed Database",
                engine="PostgreSQL",
                storage_gb=10,
                ram_gb=1.0,
                monthly_cost_usd=15.00,
                managed=True,
                notes="1 vCPU, 1 GB RAM, 10 GB disk, single node",
            ),
            DatabaseOption(
                provider="digitalocean",
                service_name="Managed Database",
                engine="PostgreSQL",
                storage_gb=38,
                ram_gb=2.0,
                monthly_cost_usd=30.00,
                managed=True,
                notes="1 vCPU, 2 GB RAM, 38 GB disk, single node",
            ),
            DatabaseOption(
                provider="digitalocean",
                service_name="Managed Database",
                engine="PostgreSQL",
                storage_gb=115,
                ram_gb=4.0,
                monthly_cost_usd=60.00,
                managed=True,
                notes="2 vCPU, 4 GB RAM, 115 GB disk, single node",
            ),
            DatabaseOption(
                provider="digitalocean",
                service_name="Managed Database",
                engine="MySQL",
                storage_gb=10,
                ram_gb=1.0,
                monthly_cost_usd=15.00,
                managed=True,
                notes="1 vCPU, 1 GB RAM, 10 GB disk, single node",
            ),
            DatabaseOption(
                provider="digitalocean",
                service_name="Managed Database",
                engine="MongoDB",
                storage_gb=15,
                ram_gb=1.0,
                monthly_cost_usd=15.00,
                managed=True,
                notes="1 vCPU, 1 GB RAM, 15 GB disk, single node",
            ),
            DatabaseOption(
                provider="digitalocean",
                service_name="Managed Database",
                engine="Redis",
                storage_gb=0,
                ram_gb=1.0,
                monthly_cost_usd=15.00,
                managed=True,
                notes="1 vCPU, 1 GB RAM, single node (eviction policy)",
            ),
        ]

    def get_gpu_options(self) -> list[GPUOption]:
        return [
            GPUOption(
                provider="digitalocean",
                service_name="GPU Droplet",
                gpu_type="H100",
                gpu_count=1,
                gpu_vram_gb=80,
                vcpus=16,
                ram_gb=240.0,
                hourly_cost_usd=2.99,
                monthly_cost_usd=2182.70,
                notes="Single H100 80GB GPU Droplet (launched 2024)",
            ),
            GPUOption(
                provider="digitalocean",
                service_name="GPU Droplet",
                gpu_type="H100",
                gpu_count=8,
                gpu_vram_gb=80,
                vcpus=128,
                ram_gb=1920.0,
                hourly_cost_usd=23.92,
                monthly_cost_usd=17461.60,
                notes="8x H100 80GB GPU Droplet",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="digitalocean",
            services=[
                {
                    "service": "App Platform",
                    "description": "3 free static sites",
                    "duration": "Always free",
                },
                {
                    "service": "Trial Credit",
                    "description": "$200 credit for 60 days for new accounts",
                    "duration": "60 days",
                },
            ],
            always_free=False,
            duration_months=2,
            notes="$200 free credit for 60 days. Static site hosting on App Platform is always free.",
        )
