"""AWS (Amazon Web Services) cloud provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class AWSProvider(CloudProvider):
    """Amazon Web Services — the largest public cloud."""

    @property
    def name(self) -> str:
        return "AWS"

    @property
    def slug(self) -> str:
        return "aws"

    @property
    def website(self) -> str:
        return "https://aws.amazon.com"

    @property
    def description(self) -> str:
        return (
            "Amazon Web Services is the world's largest cloud platform with 200+ "
            "services across 33 regions. Offers the broadest range of compute, "
            "storage, database, ML, and serverless services."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "us-east-1", "us-east-2", "us-west-1", "us-west-2",
            "eu-west-1", "eu-west-2", "eu-west-3", "eu-central-1",
            "eu-north-1", "eu-south-1",
            "ap-southeast-1", "ap-southeast-2", "ap-northeast-1",
            "ap-northeast-2", "ap-northeast-3", "ap-south-1",
            "sa-east-1", "ca-central-1", "me-south-1", "af-south-1",
        ]

    @property
    def has_free_tier(self) -> bool:
        return True

    @property
    def supports_gpu(self) -> bool:
        return True

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            # T3 burstable (Intel)
            ComputeOption(
                provider="aws",
                service_name="EC2",
                instance_type="t3.nano",
                vcpus=2,
                ram_gb=0.5,
                storage_gb=0,
                monthly_cost_usd=3.80,
                hourly_cost_usd=0.0052,
                region="us-east-1",
                notes="Burstable, EBS-only",
            ),
            ComputeOption(
                provider="aws",
                service_name="EC2",
                instance_type="t3.micro",
                vcpus=2,
                ram_gb=1.0,
                storage_gb=0,
                monthly_cost_usd=7.59,
                hourly_cost_usd=0.0104,
                region="us-east-1",
                notes="Burstable, EBS-only. Free tier eligible (750 hrs/mo for 12 months)",
            ),
            ComputeOption(
                provider="aws",
                service_name="EC2",
                instance_type="t3.small",
                vcpus=2,
                ram_gb=2.0,
                storage_gb=0,
                monthly_cost_usd=15.18,
                hourly_cost_usd=0.0208,
                region="us-east-1",
                notes="Burstable, EBS-only",
            ),
            ComputeOption(
                provider="aws",
                service_name="EC2",
                instance_type="t3.medium",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=0,
                monthly_cost_usd=30.37,
                hourly_cost_usd=0.0416,
                region="us-east-1",
                notes="Burstable, EBS-only",
            ),
            ComputeOption(
                provider="aws",
                service_name="EC2",
                instance_type="t3.large",
                vcpus=2,
                ram_gb=8.0,
                storage_gb=0,
                monthly_cost_usd=60.74,
                hourly_cost_usd=0.0832,
                region="us-east-1",
                notes="Burstable, EBS-only",
            ),
            ComputeOption(
                provider="aws",
                service_name="EC2",
                instance_type="t3.xlarge",
                vcpus=4,
                ram_gb=16.0,
                storage_gb=0,
                monthly_cost_usd=121.47,
                hourly_cost_usd=0.1664,
                region="us-east-1",
                notes="Burstable, EBS-only",
            ),
            # T4g (ARM Graviton2)
            ComputeOption(
                provider="aws",
                service_name="EC2",
                instance_type="t4g.nano",
                vcpus=2,
                ram_gb=0.5,
                storage_gb=0,
                monthly_cost_usd=3.07,
                hourly_cost_usd=0.0042,
                region="us-east-1",
                notes="ARM Graviton2, burstable, EBS-only",
            ),
            ComputeOption(
                provider="aws",
                service_name="EC2",
                instance_type="t4g.micro",
                vcpus=2,
                ram_gb=1.0,
                storage_gb=0,
                monthly_cost_usd=6.12,
                hourly_cost_usd=0.0084,
                region="us-east-1",
                notes="ARM Graviton2, burstable, EBS-only. Free tier eligible (750 hrs/mo)",
            ),
            ComputeOption(
                provider="aws",
                service_name="EC2",
                instance_type="t4g.small",
                vcpus=2,
                ram_gb=2.0,
                storage_gb=0,
                monthly_cost_usd=12.26,
                hourly_cost_usd=0.0168,
                region="us-east-1",
                notes="ARM Graviton2, burstable, EBS-only",
            ),
            ComputeOption(
                provider="aws",
                service_name="EC2",
                instance_type="t4g.medium",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=0,
                monthly_cost_usd=24.53,
                hourly_cost_usd=0.0336,
                region="us-east-1",
                notes="ARM Graviton2, burstable, EBS-only",
            ),
            ComputeOption(
                provider="aws",
                service_name="EC2",
                instance_type="t4g.large",
                vcpus=2,
                ram_gb=8.0,
                storage_gb=0,
                monthly_cost_usd=49.06,
                hourly_cost_usd=0.0672,
                region="us-east-1",
                notes="ARM Graviton2, burstable, EBS-only",
            ),
            ComputeOption(
                provider="aws",
                service_name="EC2",
                instance_type="t4g.xlarge",
                vcpus=4,
                ram_gb=16.0,
                storage_gb=0,
                monthly_cost_usd=98.11,
                hourly_cost_usd=0.1344,
                region="us-east-1",
                notes="ARM Graviton2, burstable, EBS-only",
            ),
            # Lambda (serverless)
            ComputeOption(
                provider="aws",
                service_name="Lambda",
                instance_type="lambda-128mb",
                vcpus=0,
                ram_gb=0.125,
                storage_gb=0.512,
                monthly_cost_usd=0.0,
                hourly_cost_usd=None,
                region="us-east-1",
                notes="$0.20 per 1M requests + $0.0000166667/GB-sec. 1M free requests/mo",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return [
            DatabaseOption(
                provider="aws",
                service_name="RDS",
                engine="PostgreSQL",
                storage_gb=20,
                ram_gb=1.0,
                monthly_cost_usd=14.62,
                managed=True,
                notes="db.t4g.micro, single-AZ. Free tier: 750 hrs/mo for 12 months",
            ),
            DatabaseOption(
                provider="aws",
                service_name="RDS",
                engine="PostgreSQL",
                storage_gb=20,
                ram_gb=2.0,
                monthly_cost_usd=29.23,
                managed=True,
                notes="db.t4g.small, single-AZ",
            ),
            DatabaseOption(
                provider="aws",
                service_name="RDS",
                engine="PostgreSQL",
                storage_gb=20,
                ram_gb=4.0,
                monthly_cost_usd=58.47,
                managed=True,
                notes="db.t4g.medium, single-AZ",
            ),
            DatabaseOption(
                provider="aws",
                service_name="RDS",
                engine="MySQL",
                storage_gb=20,
                ram_gb=1.0,
                monthly_cost_usd=14.62,
                managed=True,
                notes="db.t4g.micro, single-AZ. Free tier eligible",
            ),
            DatabaseOption(
                provider="aws",
                service_name="Aurora Serverless v2",
                engine="PostgreSQL",
                storage_gb=10,
                ram_gb=None,
                monthly_cost_usd=43.80,
                managed=True,
                notes="Minimum 0.5 ACU ($0.06/ACU-hr). Scales automatically. Storage $0.10/GB-mo",
            ),
            DatabaseOption(
                provider="aws",
                service_name="DynamoDB",
                engine="DynamoDB (NoSQL)",
                storage_gb=25,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="25 GB free always-free tier, 25 WCU/25 RCU provisioned free",
            ),
        ]

    def get_gpu_options(self) -> list[GPUOption]:
        return [
            GPUOption(
                provider="aws",
                service_name="EC2",
                gpu_type="T4",
                gpu_count=1,
                gpu_vram_gb=16,
                vcpus=4,
                ram_gb=16.0,
                hourly_cost_usd=0.526,
                monthly_cost_usd=383.98,
                notes="g4dn.xlarge, NVIDIA T4",
            ),
            GPUOption(
                provider="aws",
                service_name="EC2",
                gpu_type="A10G",
                gpu_count=1,
                gpu_vram_gb=24,
                vcpus=4,
                ram_gb=16.0,
                hourly_cost_usd=1.006,
                monthly_cost_usd=734.38,
                notes="g5.xlarge, NVIDIA A10G",
            ),
            GPUOption(
                provider="aws",
                service_name="EC2",
                gpu_type="A100 40GB",
                gpu_count=1,
                gpu_vram_gb=40,
                vcpus=12,
                ram_gb=192.0,
                hourly_cost_usd=3.673,
                monthly_cost_usd=2681.29,
                notes="p4d.24xlarge (8xA100 total) / price shown per GPU",
            ),
            GPUOption(
                provider="aws",
                service_name="EC2",
                gpu_type="H100",
                gpu_count=8,
                gpu_vram_gb=80,
                vcpus=192,
                ram_gb=2048.0,
                hourly_cost_usd=98.32,
                monthly_cost_usd=71773.60,
                notes="p5.48xlarge, 8x NVIDIA H100 80GB, on-demand",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="aws",
            services=[
                {
                    "service": "EC2",
                    "description": "750 hours/month of t2.micro or t3.micro",
                    "duration": "12 months",
                },
                {
                    "service": "RDS",
                    "description": "750 hours/month of db.t2.micro or db.t3.micro, 20GB storage",
                    "duration": "12 months",
                },
                {
                    "service": "S3",
                    "description": "5 GB standard storage, 20K GET, 2K PUT requests",
                    "duration": "12 months",
                },
                {
                    "service": "Lambda",
                    "description": "1 million requests/month, 400,000 GB-seconds",
                    "duration": "Always free",
                },
                {
                    "service": "DynamoDB",
                    "description": "25 GB storage, 25 WCU/RCU provisioned",
                    "duration": "Always free",
                },
                {
                    "service": "CloudFront",
                    "description": "1 TB data transfer out, 10M requests/month",
                    "duration": "Always free",
                },
            ],
            always_free=False,
            duration_months=12,
            notes="Most services free for 12 months; Lambda, DynamoDB, CloudFront always free",
        )
