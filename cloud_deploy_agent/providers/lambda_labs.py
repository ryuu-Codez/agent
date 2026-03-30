"""Lambda Labs GPU cloud provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class LambdaLabsProvider(CloudProvider):
    """Lambda Labs — GPU cloud for deep learning and AI."""

    @property
    def name(self) -> str:
        return "Lambda Labs"

    @property
    def slug(self) -> str:
        return "lambda_labs"

    @property
    def website(self) -> str:
        return "https://lambdalabs.com"

    @property
    def description(self) -> str:
        return (
            "Lambda Labs offers GPU cloud instances purpose-built for deep learning "
            "and AI workloads. Provides on-demand and reserved GPU instances with "
            "pre-installed ML frameworks (PyTorch, TensorFlow, CUDA). Known for "
            "simplicity and competitive GPU pricing."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "us-tx-3",   # Texas
            "us-az-1",   # Arizona
            "us-west-1", # California
            "us-south-1", # South US
            "me-west-1", # Middle East
            "asia-northeast-1", # Asia
            "europe-central-1", # Europe
        ]

    @property
    def has_free_tier(self) -> bool:
        return False

    @property
    def supports_gpu(self) -> bool:
        return True

    def get_compute_options(self) -> list[ComputeOption]:
        # Lambda Labs is GPU-focused; CPU-only not their primary offering
        return [
            ComputeOption(
                provider="lambda_labs",
                service_name="GPU Cloud",
                instance_type="gpu-1x-a10",
                vcpus=30,
                ram_gb=200.0,
                storage_gb=1400,
                monthly_cost_usd=438.00,
                hourly_cost_usd=0.60,
                region="us-tx-3",
                notes="1x A10 24GB. Includes storage and pre-installed ML stack.",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return []

    def get_gpu_options(self) -> list[GPUOption]:
        return [
            GPUOption(
                provider="lambda_labs",
                service_name="GPU Cloud",
                gpu_type="A10",
                gpu_count=1,
                gpu_vram_gb=24,
                vcpus=30,
                ram_gb=200.0,
                hourly_cost_usd=0.60,
                monthly_cost_usd=438.00,
                notes="1x NVIDIA A10 24GB, 1.4 TB SSD storage included",
            ),
            GPUOption(
                provider="lambda_labs",
                service_name="GPU Cloud",
                gpu_type="A100 40GB",
                gpu_count=1,
                gpu_vram_gb=40,
                vcpus=30,
                ram_gb=200.0,
                hourly_cost_usd=1.10,
                monthly_cost_usd=803.00,
                notes="1x NVIDIA A100 40GB SXM, 1.4 TB SSD, pre-installed ML stack",
            ),
            GPUOption(
                provider="lambda_labs",
                service_name="GPU Cloud",
                gpu_type="A100 80GB",
                gpu_count=1,
                gpu_vram_gb=80,
                vcpus=30,
                ram_gb=200.0,
                hourly_cost_usd=1.29,
                monthly_cost_usd=941.70,
                notes="1x NVIDIA A100 80GB SXM",
            ),
            GPUOption(
                provider="lambda_labs",
                service_name="GPU Cloud",
                gpu_type="A100 80GB",
                gpu_count=8,
                gpu_vram_gb=80,
                vcpus=240,
                ram_gb=1800.0,
                hourly_cost_usd=10.32,
                monthly_cost_usd=7533.60,
                notes="8x NVIDIA A100 80GB SXM, NVSwitch, 24 TB SSD",
            ),
            GPUOption(
                provider="lambda_labs",
                service_name="GPU Cloud",
                gpu_type="H100 80GB",
                gpu_count=1,
                gpu_vram_gb=80,
                vcpus=26,
                ram_gb=200.0,
                hourly_cost_usd=2.49,
                monthly_cost_usd=1817.70,
                notes="1x NVIDIA H100 80GB SXM, pre-installed PyTorch/TF/CUDA",
            ),
            GPUOption(
                provider="lambda_labs",
                service_name="GPU Cloud",
                gpu_type="H100 80GB",
                gpu_count=8,
                gpu_vram_gb=80,
                vcpus=208,
                ram_gb=1800.0,
                hourly_cost_usd=19.92,
                monthly_cost_usd=14541.60,
                notes="8x NVIDIA H100 80GB SXM, NVSwitch, InfiniBand, 24 TB SSD",
            ),
            GPUOption(
                provider="lambda_labs",
                service_name="GPU Cloud",
                gpu_type="GH200 96GB",
                gpu_count=1,
                gpu_vram_gb=96,
                vcpus=72,
                ram_gb=480.0,
                hourly_cost_usd=2.49,
                monthly_cost_usd=1817.70,
                notes="NVIDIA GH200 Grace Hopper 96GB HBM3",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="lambda_labs",
            services=[],
            always_free=False,
            duration_months=None,
            notes="No free tier. Lambda Labs offers pay-as-you-go GPU cloud with competitive pricing and reserved instances at discounts.",
        )
