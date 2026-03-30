"""Oracle Cloud Infrastructure (OCI) provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class OracleProvider(CloudProvider):
    """Oracle Cloud — enterprise cloud with an exceptional always-free tier."""

    @property
    def name(self) -> str:
        return "Oracle Cloud"

    @property
    def slug(self) -> str:
        return "oracle"

    @property
    def website(self) -> str:
        return "https://www.oracle.com/cloud"

    @property
    def description(self) -> str:
        return (
            "Oracle Cloud Infrastructure (OCI) offers compute, storage, networking, "
            "and database services. Best known for its industry-leading Always Free tier "
            "which includes 4 ARM Ampere A1 cores, 24 GB RAM, and 200 GB storage — "
            "permanently free. Also strong for Oracle Database workloads."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "us-ashburn-1", "us-phoenix-1", "us-sanjose-1", "us-chicago-1",
            "uk-london-1", "uk-cardiff-1",
            "eu-frankfurt-1", "eu-amsterdam-1", "eu-zurich-1",
            "eu-marseille-1", "eu-stockholm-1", "eu-milan-1",
            "ap-tokyo-1", "ap-osaka-1", "ap-seoul-1",
            "ap-sydney-1", "ap-melbourne-1",
            "ap-mumbai-1", "ap-hyderabad-1",
            "sa-saopaulo-1", "sa-vinhedo-1",
            "ca-toronto-1", "ca-montreal-1",
            "me-jeddah-1", "me-dubai-1",
            "af-johannesburg-1",
        ]

    @property
    def has_free_tier(self) -> bool:
        return True

    @property
    def supports_gpu(self) -> bool:
        return True

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            # Always Free ARM Ampere A1
            ComputeOption(
                provider="oracle",
                service_name="Compute",
                instance_type="VM.Standard.A1.Flex (Free)",
                vcpus=4,
                ram_gb=24.0,
                storage_gb=200,
                monthly_cost_usd=0.0,
                hourly_cost_usd=0.0,
                region="us-ashburn-1",
                notes="ALWAYS FREE: Up to 4 ARM Ampere A1 cores, 24 GB RAM, 200 GB boot volume. Best free tier in cloud.",
            ),
            # Always Free AMD micro
            ComputeOption(
                provider="oracle",
                service_name="Compute",
                instance_type="VM.Standard.E2.1.Micro (Free)",
                vcpus=1,
                ram_gb=1.0,
                storage_gb=50,
                monthly_cost_usd=0.0,
                hourly_cost_usd=0.0,
                region="us-ashburn-1",
                notes="ALWAYS FREE: 2 AMD micro instances (1/8 OCPU, 1 GB each). 50 GB boot volume each.",
            ),
            # Paid ARM Ampere A1
            ComputeOption(
                provider="oracle",
                service_name="Compute",
                instance_type="VM.Standard.A1.Flex",
                vcpus=4,
                ram_gb=24.0,
                storage_gb=50,
                monthly_cost_usd=19.20,
                hourly_cost_usd=0.01,
                region="us-ashburn-1",
                notes="ARM Ampere A1, flexible shape. $0.01/OCPU-hr + $0.0015/GB-hr RAM. (Beyond free tier)",
            ),
            ComputeOption(
                provider="oracle",
                service_name="Compute",
                instance_type="VM.Standard.A1.Flex",
                vcpus=8,
                ram_gb=48.0,
                storage_gb=50,
                monthly_cost_usd=38.40,
                hourly_cost_usd=0.01,
                region="us-ashburn-1",
                notes="ARM Ampere A1, 8 OCPUs, 48 GB RAM",
            ),
            # AMD E4/E5
            ComputeOption(
                provider="oracle",
                service_name="Compute",
                instance_type="VM.Standard.E4.Flex",
                vcpus=2,
                ram_gb=16.0,
                storage_gb=50,
                monthly_cost_usd=24.48,
                hourly_cost_usd=0.02,
                region="us-ashburn-1",
                notes="AMD EPYC, flexible shape. $0.025/OCPU-hr + $0.0015/GB-hr RAM",
            ),
            ComputeOption(
                provider="oracle",
                service_name="Compute",
                instance_type="VM.Standard.E4.Flex",
                vcpus=4,
                ram_gb=32.0,
                storage_gb=50,
                monthly_cost_usd=48.96,
                hourly_cost_usd=0.02,
                region="us-ashburn-1",
                notes="AMD EPYC, 4 OCPUs, 32 GB RAM",
            ),
            # Intel
            ComputeOption(
                provider="oracle",
                service_name="Compute",
                instance_type="VM.Standard3.Flex",
                vcpus=2,
                ram_gb=16.0,
                storage_gb=50,
                monthly_cost_usd=49.06,
                hourly_cost_usd=0.04,
                region="us-ashburn-1",
                notes="Intel Ice Lake, flexible shape. $0.04/OCPU-hr + $0.0024/GB-hr RAM",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return [
            DatabaseOption(
                provider="oracle",
                service_name="Autonomous Database",
                engine="Oracle (ATP/ADW)",
                storage_gb=20,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="ALWAYS FREE: 2 Autonomous Databases, 1 OCPU, 20 GB storage each",
            ),
            DatabaseOption(
                provider="oracle",
                service_name="Autonomous Database",
                engine="Oracle (ATP/ADW)",
                storage_gb=1000,
                ram_gb=None,
                monthly_cost_usd=306.72,
                managed=True,
                notes="1 OCPU, 1 TB storage. $1.3468/OCPU-hr (BYOL: $0.4968/OCPU-hr)",
            ),
            DatabaseOption(
                provider="oracle",
                service_name="MySQL HeatWave",
                engine="MySQL",
                storage_gb=50,
                ram_gb=8.0,
                monthly_cost_usd=43.80,
                managed=True,
                notes="MySQL.VM.Standard.E4.1.8GB, managed MySQL with HeatWave analytics",
            ),
            DatabaseOption(
                provider="oracle",
                service_name="NoSQL Database",
                engine="Oracle NoSQL",
                storage_gb=25,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="ALWAYS FREE: 133M reads/mo, 133M writes/mo, 25 GB storage",
            ),
        ]

    def get_gpu_options(self) -> list[GPUOption]:
        return [
            GPUOption(
                provider="oracle",
                service_name="Compute",
                gpu_type="A10",
                gpu_count=1,
                gpu_vram_gb=24,
                vcpus=15,
                ram_gb=240.0,
                hourly_cost_usd=1.00,
                monthly_cost_usd=730.00,
                notes="VM.GPU.A10.1, 1x NVIDIA A10",
            ),
            GPUOption(
                provider="oracle",
                service_name="Compute",
                gpu_type="A100 40GB",
                gpu_count=1,
                gpu_vram_gb=40,
                vcpus=15,
                ram_gb=240.0,
                hourly_cost_usd=2.95,
                monthly_cost_usd=2153.50,
                notes="BM.GPU4.8 (8x A100 total), price per GPU",
            ),
            GPUOption(
                provider="oracle",
                service_name="Compute",
                gpu_type="H100 80GB",
                gpu_count=8,
                gpu_vram_gb=80,
                vcpus=112,
                ram_gb=2048.0,
                hourly_cost_usd=51.926,
                monthly_cost_usd=37905.98,
                notes="BM.GPU.H100.8, 8x H100 80GB, bare metal, RDMA networking",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="oracle",
            services=[
                {
                    "service": "ARM Compute",
                    "description": "4 Ampere A1 cores, 24 GB RAM, 200 GB boot volume total (configurable across up to 4 VMs)",
                    "duration": "Always free",
                },
                {
                    "service": "AMD Compute",
                    "description": "2x VM.Standard.E2.1.Micro instances (1/8 OCPU, 1 GB RAM each)",
                    "duration": "Always free",
                },
                {
                    "service": "Autonomous Database",
                    "description": "2 databases, 1 OCPU each, 20 GB storage each (Oracle ATP or ADW)",
                    "duration": "Always free",
                },
                {
                    "service": "Object Storage",
                    "description": "10 GB Object Storage, 10 GB Archive Storage",
                    "duration": "Always free",
                },
                {
                    "service": "Block Volume",
                    "description": "200 GB total block volume storage",
                    "duration": "Always free",
                },
                {
                    "service": "Load Balancer",
                    "description": "1 flexible load balancer (10 Mbps)",
                    "duration": "Always free",
                },
                {
                    "service": "Monitoring & Notifications",
                    "description": "500M ingestion data points, 1B retrieval data points/mo",
                    "duration": "Always free",
                },
                {
                    "service": "NoSQL Database",
                    "description": "133M reads/mo, 133M writes/mo, 25 GB storage",
                    "duration": "Always free",
                },
                {
                    "service": "Bandwidth",
                    "description": "10 TB/month outbound data transfer",
                    "duration": "Always free",
                },
            ],
            always_free=True,
            duration_months=None,
            notes=(
                "Oracle Cloud has the most generous always-free tier of any cloud provider. "
                "4 ARM cores + 24 GB RAM + 200 GB storage is enough to run production workloads. "
                "Also offers $300 credit for 30 days on paid services."
            ),
        )
