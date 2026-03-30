"""OVH Cloud provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class OVHProvider(CloudProvider):
    """OVH — European cloud and dedicated server provider with strong value."""

    @property
    def name(self) -> str:
        return "OVHcloud"

    @property
    def slug(self) -> str:
        return "ovh"

    @property
    def website(self) -> str:
        return "https://www.ovhcloud.com"

    @property
    def description(self) -> str:
        return (
            "OVHcloud is a European cloud provider offering VPS, dedicated servers, "
            "public cloud (OpenStack-based), and managed services. Known for affordable "
            "dedicated servers and GDPR-compliant European data centers."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "GRA",  # Gravelines, France
            "SBG",  # Strasbourg, France
            "BHS",  # Beauharnois, Canada
            "DE",   # Frankfurt, Germany
            "UK",   # London, UK
            "WAW",  # Warsaw, Poland
            "SGP",  # Singapore
            "SYD",  # Sydney, Australia
        ]

    @property
    def has_free_tier(self) -> bool:
        return False

    @property
    def supports_gpu(self) -> bool:
        return False

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            # VPS (Virtual Private Servers)
            ComputeOption(
                provider="ovh",
                service_name="VPS",
                instance_type="VPS Starter",
                vcpus=1,
                ram_gb=2.0,
                storage_gb=20,
                monthly_cost_usd=4.20,
                hourly_cost_usd=None,
                region="GRA",
                notes="VPS Starter, 250 Mbps bandwidth, EUR 3.59/mo",
            ),
            ComputeOption(
                provider="ovh",
                service_name="VPS",
                instance_type="VPS Value",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=80,
                monthly_cost_usd=7.49,
                hourly_cost_usd=None,
                region="GRA",
                notes="VPS Value, 500 Mbps bandwidth, EUR 6.49/mo",
            ),
            ComputeOption(
                provider="ovh",
                service_name="VPS",
                instance_type="VPS Essential",
                vcpus=4,
                ram_gb=8.0,
                storage_gb=160,
                monthly_cost_usd=14.99,
                hourly_cost_usd=None,
                region="GRA",
                notes="VPS Essential, 1 Gbps bandwidth, EUR 12.99/mo",
            ),
            ComputeOption(
                provider="ovh",
                service_name="VPS",
                instance_type="VPS Comfort",
                vcpus=8,
                ram_gb=16.0,
                storage_gb=320,
                monthly_cost_usd=29.99,
                hourly_cost_usd=None,
                region="GRA",
                notes="VPS Comfort, 2 Gbps bandwidth, EUR 25.99/mo",
            ),
            # Public Cloud instances (OpenStack)
            ComputeOption(
                provider="ovh",
                service_name="Public Cloud",
                instance_type="d2-2",
                vcpus=1,
                ram_gb=2.0,
                storage_gb=25,
                monthly_cost_usd=7.20,
                hourly_cost_usd=0.0099,
                region="GRA",
                notes="General purpose, hourly billing",
            ),
            ComputeOption(
                provider="ovh",
                service_name="Public Cloud",
                instance_type="d2-4",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=50,
                monthly_cost_usd=14.40,
                hourly_cost_usd=0.0197,
                region="GRA",
                notes="General purpose, hourly billing",
            ),
            ComputeOption(
                provider="ovh",
                service_name="Public Cloud",
                instance_type="d2-8",
                vcpus=4,
                ram_gb=8.0,
                storage_gb=100,
                monthly_cost_usd=28.80,
                hourly_cost_usd=0.0394,
                region="GRA",
                notes="General purpose, hourly billing",
            ),
            # Bare Metal (Eco / Kimsufi)
            ComputeOption(
                provider="ovh",
                service_name="Bare Metal",
                instance_type="KS-LE-1",
                vcpus=4,
                ram_gb=8.0,
                storage_gb=500,
                monthly_cost_usd=8.99,
                hourly_cost_usd=None,
                region="GRA",
                notes="Bare metal, Intel Xeon, 500 GB HDD, unmetered 500 Mbps",
            ),
            ComputeOption(
                provider="ovh",
                service_name="Bare Metal",
                instance_type="KS-LE-2",
                vcpus=4,
                ram_gb=16.0,
                storage_gb=500,
                monthly_cost_usd=14.99,
                hourly_cost_usd=None,
                region="GRA",
                notes="Bare metal, Intel Xeon, 500 GB SSD, unmetered 500 Mbps",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return [
            DatabaseOption(
                provider="ovh",
                service_name="Public Cloud Database",
                engine="PostgreSQL",
                storage_gb=20,
                ram_gb=2.0,
                monthly_cost_usd=16.99,
                managed=True,
                notes="Essential plan, 1 node, hourly billing available",
            ),
            DatabaseOption(
                provider="ovh",
                service_name="Public Cloud Database",
                engine="MySQL",
                storage_gb=20,
                ram_gb=2.0,
                monthly_cost_usd=16.99,
                managed=True,
                notes="Essential plan, 1 node",
            ),
            DatabaseOption(
                provider="ovh",
                service_name="Public Cloud Database",
                engine="MongoDB",
                storage_gb=20,
                ram_gb=2.0,
                monthly_cost_usd=16.99,
                managed=True,
                notes="Essential plan, 1 node",
            ),
            DatabaseOption(
                provider="ovh",
                service_name="Public Cloud Database",
                engine="Redis",
                storage_gb=0,
                ram_gb=2.0,
                monthly_cost_usd=16.99,
                managed=True,
                notes="Essential plan, 1 node",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="ovh",
            services=[
                {
                    "service": "Trial Credit",
                    "description": "$200 free credit for new Public Cloud accounts",
                    "duration": "Limited time",
                },
            ],
            always_free=False,
            duration_months=None,
            notes="No permanent free tier. Occasional trial credits for new Public Cloud accounts.",
        )
