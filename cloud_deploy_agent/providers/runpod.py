"""RunPod GPU cloud provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class RunPodProvider(CloudProvider):
    """RunPod — GPU cloud for AI/ML training and inference."""

    @property
    def name(self) -> str:
        return "RunPod"

    @property
    def slug(self) -> str:
        return "runpod"

    @property
    def website(self) -> str:
        return "https://www.runpod.io"

    @property
    def description(self) -> str:
        return (
            "RunPod is a GPU cloud platform for AI/ML workloads. Offers on-demand "
            "and spot GPU instances (A100, H100, RTX 4090, etc.), serverless GPU "
            "inference, and GPU pods for training. Known for competitive GPU pricing."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "US",
            "EU",
            "CA",
        ]

    @property
    def has_free_tier(self) -> bool:
        return False

    @property
    def supports_gpu(self) -> bool:
        return True

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            # CPU pods (limited, RunPod is primarily GPU)
            ComputeOption(
                provider="runpod",
                service_name="CPU Pod",
                instance_type="cpu-4vcpu-16gb",
                vcpus=4,
                ram_gb=16.0,
                storage_gb=20,
                monthly_cost_usd=25.00,
                hourly_cost_usd=0.034,
                region="US",
                notes="CPU-only pod. RunPod is primarily a GPU provider.",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return []

    def get_gpu_options(self) -> list[GPUOption]:
        return [
            # Consumer GPUs
            GPUOption(
                provider="runpod",
                service_name="GPU Pod",
                gpu_type="RTX 4090",
                gpu_count=1,
                gpu_vram_gb=24,
                vcpus=8,
                ram_gb=48.0,
                hourly_cost_usd=0.39,
                monthly_cost_usd=284.70,
                notes="NVIDIA RTX 4090 24GB, community cloud on-demand",
            ),
            GPUOption(
                provider="runpod",
                service_name="GPU Pod",
                gpu_type="RTX A5000",
                gpu_count=1,
                gpu_vram_gb=24,
                vcpus=8,
                ram_gb=48.0,
                hourly_cost_usd=0.29,
                monthly_cost_usd=211.70,
                notes="NVIDIA RTX A5000 24GB, community cloud",
            ),
            GPUOption(
                provider="runpod",
                service_name="GPU Pod",
                gpu_type="RTX A6000",
                gpu_count=1,
                gpu_vram_gb=48,
                vcpus=8,
                ram_gb=64.0,
                hourly_cost_usd=0.49,
                monthly_cost_usd=357.70,
                notes="NVIDIA RTX A6000 48GB, community cloud",
            ),
            # Data center GPUs
            GPUOption(
                provider="runpod",
                service_name="GPU Pod",
                gpu_type="A40",
                gpu_count=1,
                gpu_vram_gb=48,
                vcpus=8,
                ram_gb=64.0,
                hourly_cost_usd=0.44,
                monthly_cost_usd=321.20,
                notes="NVIDIA A40 48GB, community cloud",
            ),
            GPUOption(
                provider="runpod",
                service_name="GPU Pod",
                gpu_type="L40S",
                gpu_count=1,
                gpu_vram_gb=48,
                vcpus=12,
                ram_gb=96.0,
                hourly_cost_usd=0.74,
                monthly_cost_usd=540.20,
                notes="NVIDIA L40S 48GB, secure cloud on-demand",
            ),
            GPUOption(
                provider="runpod",
                service_name="GPU Pod",
                gpu_type="A100 80GB",
                gpu_count=1,
                gpu_vram_gb=80,
                vcpus=12,
                ram_gb=120.0,
                hourly_cost_usd=1.64,
                monthly_cost_usd=1197.20,
                notes="NVIDIA A100 80GB SXM, secure cloud on-demand",
            ),
            GPUOption(
                provider="runpod",
                service_name="GPU Pod",
                gpu_type="H100 80GB",
                gpu_count=1,
                gpu_vram_gb=80,
                vcpus=16,
                ram_gb=200.0,
                hourly_cost_usd=3.49,
                monthly_cost_usd=2547.70,
                notes="NVIDIA H100 80GB SXM, secure cloud on-demand",
            ),
            GPUOption(
                provider="runpod",
                service_name="GPU Pod",
                gpu_type="H100 80GB",
                gpu_count=8,
                gpu_vram_gb=80,
                vcpus=128,
                ram_gb=1500.0,
                hourly_cost_usd=27.92,
                monthly_cost_usd=20381.60,
                notes="8x NVIDIA H100 80GB SXM, NVLink, secure cloud",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="runpod",
            services=[],
            always_free=False,
            duration_months=None,
            notes="No free tier. RunPod offers competitive pay-as-you-go GPU pricing. Spot instances available at lower prices.",
        )
