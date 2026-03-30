"""Hetzner Cloud provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class HetznerProvider(CloudProvider):
    """Hetzner — exceptional value European cloud hosting."""

    @property
    def name(self) -> str:
        return "Hetzner"

    @property
    def slug(self) -> str:
        return "hetzner"

    @property
    def website(self) -> str:
        return "https://www.hetzner.com"

    @property
    def description(self) -> str:
        return (
            "Hetzner is a German hosting company offering extremely affordable cloud "
            "servers, dedicated servers, and managed services. Known for outstanding "
            "price-to-performance ratio with data centers in Germany, Finland, and the US."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "fsn1",   # Falkenstein, Germany
            "nbg1",   # Nuremberg, Germany
            "hel1",   # Helsinki, Finland
            "ash",    # Ashburn, US
            "hil",    # Hillsboro, US
            "sin",    # Singapore
        ]

    @property
    def has_free_tier(self) -> bool:
        return False

    @property
    def supports_gpu(self) -> bool:
        return False

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            # CX - Shared vCPU (Intel/AMD x86)
            ComputeOption(
                provider="hetzner",
                service_name="Cloud Server",
                instance_type="CX22",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=40,
                monthly_cost_usd=4.49,
                hourly_cost_usd=0.0067,
                region="fsn1",
                notes="Shared vCPU (x86), 20 TB traffic included. EUR 3.99",
            ),
            ComputeOption(
                provider="hetzner",
                service_name="Cloud Server",
                instance_type="CX32",
                vcpus=4,
                ram_gb=8.0,
                storage_gb=80,
                monthly_cost_usd=7.19,
                hourly_cost_usd=0.0107,
                region="fsn1",
                notes="Shared vCPU (x86), 20 TB traffic. EUR 6.39",
            ),
            ComputeOption(
                provider="hetzner",
                service_name="Cloud Server",
                instance_type="CX42",
                vcpus=8,
                ram_gb=16.0,
                storage_gb=160,
                monthly_cost_usd=16.19,
                hourly_cost_usd=0.0242,
                region="fsn1",
                notes="Shared vCPU (x86), 20 TB traffic. EUR 14.39",
            ),
            ComputeOption(
                provider="hetzner",
                service_name="Cloud Server",
                instance_type="CX52",
                vcpus=16,
                ram_gb=32.0,
                storage_gb=320,
                monthly_cost_usd=31.49,
                hourly_cost_usd=0.047,
                region="fsn1",
                notes="Shared vCPU (x86), 20 TB traffic. EUR 27.99",
            ),
            # CAX - Shared vCPU (ARM64 Ampere)
            ComputeOption(
                provider="hetzner",
                service_name="Cloud Server",
                instance_type="CAX11",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=40,
                monthly_cost_usd=3.79,
                hourly_cost_usd=0.0056,
                region="fsn1",
                notes="ARM64 Ampere, shared vCPU, 20 TB traffic. EUR 3.29",
            ),
            ComputeOption(
                provider="hetzner",
                service_name="Cloud Server",
                instance_type="CAX21",
                vcpus=4,
                ram_gb=8.0,
                storage_gb=80,
                monthly_cost_usd=5.99,
                hourly_cost_usd=0.0089,
                region="fsn1",
                notes="ARM64 Ampere, shared vCPU, 20 TB traffic. EUR 5.29",
            ),
            ComputeOption(
                provider="hetzner",
                service_name="Cloud Server",
                instance_type="CAX31",
                vcpus=8,
                ram_gb=16.0,
                storage_gb=160,
                monthly_cost_usd=11.49,
                hourly_cost_usd=0.0172,
                region="fsn1",
                notes="ARM64 Ampere, shared vCPU, 20 TB traffic. EUR 9.99",
            ),
            ComputeOption(
                provider="hetzner",
                service_name="Cloud Server",
                instance_type="CAX41",
                vcpus=16,
                ram_gb=32.0,
                storage_gb=320,
                monthly_cost_usd=22.49,
                hourly_cost_usd=0.0336,
                region="fsn1",
                notes="ARM64 Ampere, shared vCPU, 20 TB traffic. EUR 19.99",
            ),
            # CCX - Dedicated vCPU (AMD)
            ComputeOption(
                provider="hetzner",
                service_name="Cloud Server",
                instance_type="CCX13",
                vcpus=2,
                ram_gb=8.0,
                storage_gb=80,
                monthly_cost_usd=14.39,
                hourly_cost_usd=0.0215,
                region="fsn1",
                notes="Dedicated vCPU (AMD), 20 TB traffic. EUR 12.79",
            ),
            ComputeOption(
                provider="hetzner",
                service_name="Cloud Server",
                instance_type="CCX23",
                vcpus=4,
                ram_gb=16.0,
                storage_gb=160,
                monthly_cost_usd=27.89,
                hourly_cost_usd=0.0416,
                region="fsn1",
                notes="Dedicated vCPU (AMD), 20 TB traffic. EUR 24.79",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return []

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="hetzner",
            services=[
                {
                    "service": "Trial Credit",
                    "description": "EUR 20 free credit for new accounts",
                    "duration": "Limited time",
                },
            ],
            always_free=False,
            duration_months=None,
            notes="No permanent free tier. Occasional EUR 20 trial credit for new signups. Extremely affordable baseline pricing.",
        )
