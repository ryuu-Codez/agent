"""Google Cloud Platform provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class GCPProvider(CloudProvider):
    """Google Cloud Platform — strong in data, ML, and Kubernetes."""

    @property
    def name(self) -> str:
        return "Google Cloud Platform"

    @property
    def slug(self) -> str:
        return "gcp"

    @property
    def website(self) -> str:
        return "https://cloud.google.com"

    @property
    def description(self) -> str:
        return (
            "Google Cloud offers compute, storage, databases, ML/AI, and Kubernetes "
            "services across 40+ regions. Known for GKE, BigQuery, and strong AI/ML offerings."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "us-central1", "us-east1", "us-east4", "us-west1", "us-west2",
            "europe-west1", "europe-west2", "europe-west3", "europe-west4",
            "europe-north1",
            "asia-east1", "asia-southeast1", "asia-northeast1",
            "australia-southeast1", "southamerica-east1",
        ]

    @property
    def has_free_tier(self) -> bool:
        return True

    @property
    def supports_gpu(self) -> bool:
        return True

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            # E2 shared-core
            ComputeOption(
                provider="gcp",
                service_name="Compute Engine",
                instance_type="e2-micro",
                vcpus=2,
                ram_gb=1.0,
                storage_gb=0,
                monthly_cost_usd=7.11,
                hourly_cost_usd=0.00838,
                region="us-central1",
                notes="Shared-core. Free tier eligible (1 instance always free in us regions)",
            ),
            ComputeOption(
                provider="gcp",
                service_name="Compute Engine",
                instance_type="e2-small",
                vcpus=2,
                ram_gb=2.0,
                storage_gb=0,
                monthly_cost_usd=14.23,
                hourly_cost_usd=0.01676,
                region="us-central1",
                notes="Shared-core",
            ),
            ComputeOption(
                provider="gcp",
                service_name="Compute Engine",
                instance_type="e2-medium",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=0,
                monthly_cost_usd=28.45,
                hourly_cost_usd=0.03352,
                region="us-central1",
                notes="Shared-core",
            ),
            ComputeOption(
                provider="gcp",
                service_name="Compute Engine",
                instance_type="e2-standard-2",
                vcpus=2,
                ram_gb=8.0,
                storage_gb=0,
                monthly_cost_usd=55.88,
                hourly_cost_usd=0.06704,
                region="us-central1",
                notes="Standard compute",
            ),
            ComputeOption(
                provider="gcp",
                service_name="Compute Engine",
                instance_type="e2-standard-4",
                vcpus=4,
                ram_gb=16.0,
                storage_gb=0,
                monthly_cost_usd=111.76,
                hourly_cost_usd=0.13408,
                region="us-central1",
                notes="Standard compute",
            ),
            # N2 general-purpose
            ComputeOption(
                provider="gcp",
                service_name="Compute Engine",
                instance_type="n2-standard-2",
                vcpus=2,
                ram_gb=8.0,
                storage_gb=0,
                monthly_cost_usd=64.68,
                hourly_cost_usd=0.0776,
                region="us-central1",
                notes="General-purpose, Intel Cascade Lake or later",
            ),
            ComputeOption(
                provider="gcp",
                service_name="Compute Engine",
                instance_type="n2-standard-4",
                vcpus=4,
                ram_gb=16.0,
                storage_gb=0,
                monthly_cost_usd=129.37,
                hourly_cost_usd=0.1552,
                region="us-central1",
                notes="General-purpose",
            ),
            ComputeOption(
                provider="gcp",
                service_name="Compute Engine",
                instance_type="n2-standard-8",
                vcpus=8,
                ram_gb=32.0,
                storage_gb=0,
                monthly_cost_usd=258.74,
                hourly_cost_usd=0.3104,
                region="us-central1",
                notes="General-purpose",
            ),
            # Cloud Run (serverless containers)
            ComputeOption(
                provider="gcp",
                service_name="Cloud Run",
                instance_type="cloud-run-1vcpu-512mb",
                vcpus=1,
                ram_gb=0.5,
                storage_gb=0,
                monthly_cost_usd=0.0,
                hourly_cost_usd=None,
                region="us-central1",
                notes="Pay per request: $0.40/M requests + $0.000024/vCPU-sec + $0.0000025/GiB-sec. Free tier: 2M requests/mo",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return [
            DatabaseOption(
                provider="gcp",
                service_name="Cloud SQL",
                engine="PostgreSQL",
                storage_gb=10,
                ram_gb=3.75,
                monthly_cost_usd=51.14,
                managed=True,
                notes="db-f1-micro shared instance ~$7.67/mo; db-custom-1-3840 shown here",
            ),
            DatabaseOption(
                provider="gcp",
                service_name="Cloud SQL",
                engine="PostgreSQL",
                storage_gb=10,
                ram_gb=0.6,
                monthly_cost_usd=7.67,
                managed=True,
                notes="db-f1-micro, shared core, cheapest option",
            ),
            DatabaseOption(
                provider="gcp",
                service_name="Cloud SQL",
                engine="MySQL",
                storage_gb=10,
                ram_gb=0.6,
                monthly_cost_usd=7.67,
                managed=True,
                notes="db-f1-micro, shared core",
            ),
            DatabaseOption(
                provider="gcp",
                service_name="Firestore",
                engine="Firestore (NoSQL)",
                storage_gb=1,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="1 GiB storage free, 50K reads/day, 20K writes/day free",
            ),
            DatabaseOption(
                provider="gcp",
                service_name="Cloud Spanner",
                engine="Cloud Spanner",
                storage_gb=10,
                ram_gb=None,
                monthly_cost_usd=65.70,
                managed=True,
                notes="100 processing units minimum, globally distributed relational DB",
            ),
        ]

    def get_gpu_options(self) -> list[GPUOption]:
        return [
            GPUOption(
                provider="gcp",
                service_name="Compute Engine",
                gpu_type="T4",
                gpu_count=1,
                gpu_vram_gb=16,
                vcpus=4,
                ram_gb=15.0,
                hourly_cost_usd=0.35,
                monthly_cost_usd=255.50,
                notes="n1-standard-4 + 1x T4 ($0.35/hr GPU + $0.15/hr compute)",
            ),
            GPUOption(
                provider="gcp",
                service_name="Compute Engine",
                gpu_type="L4",
                gpu_count=1,
                gpu_vram_gb=24,
                vcpus=4,
                ram_gb=24.0,
                hourly_cost_usd=0.70,
                monthly_cost_usd=511.00,
                notes="g2-standard-4, NVIDIA L4",
            ),
            GPUOption(
                provider="gcp",
                service_name="Compute Engine",
                gpu_type="A100 40GB",
                gpu_count=1,
                gpu_vram_gb=40,
                vcpus=12,
                ram_gb=85.0,
                hourly_cost_usd=2.934,
                monthly_cost_usd=2141.82,
                notes="a2-highgpu-1g, 1x A100 40GB",
            ),
            GPUOption(
                provider="gcp",
                service_name="Compute Engine",
                gpu_type="H100 80GB",
                gpu_count=8,
                gpu_vram_gb=80,
                vcpus=208,
                ram_gb=1872.0,
                hourly_cost_usd=98.32,
                monthly_cost_usd=71773.60,
                notes="a3-highgpu-8g, 8x H100 80GB on-demand",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="gcp",
            services=[
                {
                    "service": "Compute Engine",
                    "description": "1 e2-micro instance in us-west1/us-central1/us-east1",
                    "duration": "Always free",
                },
                {
                    "service": "Cloud Storage",
                    "description": "5 GB-months standard storage in US regions",
                    "duration": "Always free",
                },
                {
                    "service": "Cloud Run",
                    "description": "2 million requests/month, 360K GiB-seconds, 180K vCPU-seconds",
                    "duration": "Always free",
                },
                {
                    "service": "Cloud Functions",
                    "description": "2 million invocations/month, 400K GB-seconds",
                    "duration": "Always free",
                },
                {
                    "service": "Firestore",
                    "description": "1 GiB storage, 50K reads/day, 20K writes/day",
                    "duration": "Always free",
                },
                {
                    "service": "BigQuery",
                    "description": "1 TB queries/month, 10 GB storage/month",
                    "duration": "Always free",
                },
                {
                    "service": "Artifact Registry",
                    "description": "0.5 GB storage",
                    "duration": "Always free",
                },
            ],
            always_free=True,
            duration_months=None,
            notes="$300 credit for 90 days for new accounts. Many always-free services.",
        )
