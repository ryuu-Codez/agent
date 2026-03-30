"""Microsoft Azure cloud provider module."""

from __future__ import annotations

from ..providers.base import CloudProvider
from ..agent.models import ComputeOption, DatabaseOption, FreeTierInfo, GPUOption


class AzureProvider(CloudProvider):
    """Microsoft Azure — enterprise cloud with strong hybrid capabilities."""

    @property
    def name(self) -> str:
        return "Microsoft Azure"

    @property
    def slug(self) -> str:
        return "azure"

    @property
    def website(self) -> str:
        return "https://azure.microsoft.com"

    @property
    def description(self) -> str:
        return (
            "Microsoft Azure is the second-largest cloud platform with 60+ regions. "
            "Strong in enterprise, hybrid cloud, .NET workloads, and AI/ML services."
        )

    @property
    def supported_regions(self) -> list[str]:
        return [
            "eastus", "eastus2", "westus", "westus2", "westus3",
            "centralus", "northcentralus", "southcentralus",
            "northeurope", "westeurope", "uksouth", "ukwest",
            "francecentral", "germanywestcentral", "swedencentral",
            "eastasia", "southeastasia", "japaneast",
            "australiaeast", "brazilsouth", "canadacentral",
        ]

    @property
    def has_free_tier(self) -> bool:
        return True

    @property
    def supports_gpu(self) -> bool:
        return True

    def get_compute_options(self) -> list[ComputeOption]:
        return [
            # B-series burstable
            ComputeOption(
                provider="azure",
                service_name="Virtual Machines",
                instance_type="B1s",
                vcpus=1,
                ram_gb=1.0,
                storage_gb=4,
                monthly_cost_usd=7.59,
                hourly_cost_usd=0.0104,
                region="eastus",
                notes="Burstable. Free tier: 750 hrs/mo for 12 months",
            ),
            ComputeOption(
                provider="azure",
                service_name="Virtual Machines",
                instance_type="B1ms",
                vcpus=1,
                ram_gb=2.0,
                storage_gb=4,
                monthly_cost_usd=15.18,
                hourly_cost_usd=0.0208,
                region="eastus",
                notes="Burstable",
            ),
            ComputeOption(
                provider="azure",
                service_name="Virtual Machines",
                instance_type="B2s",
                vcpus=2,
                ram_gb=4.0,
                storage_gb=8,
                monthly_cost_usd=30.37,
                hourly_cost_usd=0.0416,
                region="eastus",
                notes="Burstable",
            ),
            ComputeOption(
                provider="azure",
                service_name="Virtual Machines",
                instance_type="B2ms",
                vcpus=2,
                ram_gb=8.0,
                storage_gb=16,
                monthly_cost_usd=60.74,
                hourly_cost_usd=0.0832,
                region="eastus",
                notes="Burstable",
            ),
            ComputeOption(
                provider="azure",
                service_name="Virtual Machines",
                instance_type="B4ms",
                vcpus=4,
                ram_gb=16.0,
                storage_gb=32,
                monthly_cost_usd=121.18,
                hourly_cost_usd=0.166,
                region="eastus",
                notes="Burstable",
            ),
            # D-series general purpose
            ComputeOption(
                provider="azure",
                service_name="Virtual Machines",
                instance_type="D2s_v5",
                vcpus=2,
                ram_gb=8.0,
                storage_gb=0,
                monthly_cost_usd=70.08,
                hourly_cost_usd=0.096,
                region="eastus",
                notes="General purpose, Intel Ice Lake",
            ),
            ComputeOption(
                provider="azure",
                service_name="Virtual Machines",
                instance_type="D4s_v5",
                vcpus=4,
                ram_gb=16.0,
                storage_gb=0,
                monthly_cost_usd=140.16,
                hourly_cost_usd=0.192,
                region="eastus",
                notes="General purpose, Intel Ice Lake",
            ),
            # Azure Functions (serverless)
            ComputeOption(
                provider="azure",
                service_name="Azure Functions",
                instance_type="consumption-plan",
                vcpus=0,
                ram_gb=1.5,
                storage_gb=0,
                monthly_cost_usd=0.0,
                hourly_cost_usd=None,
                region="eastus",
                notes="$0.20/M executions + $0.000016/GB-s. 1M executions/mo free always",
            ),
        ]

    def get_database_options(self) -> list[DatabaseOption]:
        return [
            DatabaseOption(
                provider="azure",
                service_name="Azure SQL Database",
                engine="SQL Server",
                storage_gb=5,
                ram_gb=None,
                monthly_cost_usd=4.90,
                managed=True,
                notes="Basic tier, 5 DTUs. Free offer: 100K vCore-seconds/mo for 12 months",
            ),
            DatabaseOption(
                provider="azure",
                service_name="Azure SQL Database",
                engine="SQL Server",
                storage_gb=250,
                ram_gb=None,
                monthly_cost_usd=14.72,
                managed=True,
                notes="Standard S0, 10 DTUs",
            ),
            DatabaseOption(
                provider="azure",
                service_name="Azure Database for PostgreSQL",
                engine="PostgreSQL",
                storage_gb=32,
                ram_gb=2.0,
                monthly_cost_usd=25.92,
                managed=True,
                notes="Burstable B1ms, Flexible Server",
            ),
            DatabaseOption(
                provider="azure",
                service_name="Azure Database for PostgreSQL",
                engine="PostgreSQL",
                storage_gb=32,
                ram_gb=4.0,
                monthly_cost_usd=51.84,
                managed=True,
                notes="Burstable B2s, Flexible Server",
            ),
            DatabaseOption(
                provider="azure",
                service_name="Azure Database for MySQL",
                engine="MySQL",
                storage_gb=20,
                ram_gb=2.0,
                monthly_cost_usd=25.92,
                managed=True,
                notes="Burstable B1ms, Flexible Server",
            ),
            DatabaseOption(
                provider="azure",
                service_name="Cosmos DB",
                engine="Cosmos DB (NoSQL)",
                storage_gb=25,
                ram_gb=None,
                monthly_cost_usd=0.0,
                managed=True,
                notes="Free tier: 1000 RU/s, 25 GB storage (always free, one per account)",
            ),
        ]

    def get_gpu_options(self) -> list[GPUOption]:
        return [
            GPUOption(
                provider="azure",
                service_name="Virtual Machines",
                gpu_type="T4",
                gpu_count=1,
                gpu_vram_gb=16,
                vcpus=4,
                ram_gb=28.0,
                hourly_cost_usd=0.526,
                monthly_cost_usd=383.98,
                notes="NC4as_T4_v3, NVIDIA T4",
            ),
            GPUOption(
                provider="azure",
                service_name="Virtual Machines",
                gpu_type="A100 80GB",
                gpu_count=1,
                gpu_vram_gb=80,
                vcpus=24,
                ram_gb=220.0,
                hourly_cost_usd=3.67,
                monthly_cost_usd=2679.10,
                notes="NC24ads_A100_v4, 1x A100 80GB",
            ),
            GPUOption(
                provider="azure",
                service_name="Virtual Machines",
                gpu_type="H100",
                gpu_count=8,
                gpu_vram_gb=80,
                vcpus=176,
                ram_gb=1400.0,
                hourly_cost_usd=91.06,
                monthly_cost_usd=66473.80,
                notes="ND96isr_H100_v5, 8x H100 80GB on-demand",
            ),
        ]

    def get_free_tier(self) -> FreeTierInfo:
        return FreeTierInfo(
            provider="azure",
            services=[
                {
                    "service": "Virtual Machines",
                    "description": "750 hours B1s Linux or Windows VM",
                    "duration": "12 months",
                },
                {
                    "service": "Azure SQL Database",
                    "description": "100,000 vCore-seconds of SQL DB serverless",
                    "duration": "12 months",
                },
                {
                    "service": "Blob Storage",
                    "description": "5 GB LRS hot storage",
                    "duration": "12 months",
                },
                {
                    "service": "Azure Functions",
                    "description": "1 million requests/month",
                    "duration": "Always free",
                },
                {
                    "service": "Cosmos DB",
                    "description": "1000 RU/s, 25 GB storage",
                    "duration": "Always free",
                },
                {
                    "service": "App Service",
                    "description": "10 web, mobile, or API apps with 1 GB storage",
                    "duration": "Always free",
                },
                {
                    "service": "Azure DevOps",
                    "description": "5 users, unlimited private Git repos",
                    "duration": "Always free",
                },
            ],
            always_free=False,
            duration_months=12,
            notes="$200 credit for 30 days. Many always-free services. 12-month free services.",
        )
