"""Pydantic data models for workloads, pricing, deployment plans, and scaling."""

from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


# --- Enums ---

class WorkloadType(str, Enum):
    WEB_APP = "web_app"
    API_BACKEND = "api_backend"
    STATIC_SITE = "static_site"
    DATABASE = "database"
    ML_MODEL = "ml_model"
    GPU_WORKLOAD = "gpu_workload"
    MESSAGE_QUEUE = "message_queue"
    CRON_JOB = "cron_job"
    EDGE_FUNCTION = "edge_function"
    DATA_PIPELINE = "data_pipeline"
    FULL_STACK = "full_stack"


class DeploymentStrategy(str, Enum):
    VPS = "vps"
    CONTAINERS = "containers"
    KUBERNETES = "kubernetes"
    SERVERLESS = "serverless"
    PAAS = "paas"
    EDGE = "edge"
    HYBRID = "hybrid"
    STATIC_HOSTING = "static_hosting"


class ScaleStage(str, Enum):
    ZERO_COST = "zero_cost"
    EARLY_ADOPTERS = "early_adopters"
    FREE_TIER = "free_tier"
    MVP = "mvp"
    GROWTH = "growth"
    SCALE = "scale"
    ENTERPRISE = "enterprise"


# --- Workload Requirements ---

class ComputeRequirements(BaseModel):
    vcpus: Optional[int] = Field(None, description="Number of vCPUs needed")
    ram_gb: Optional[float] = Field(None, description="RAM in GB")
    storage_gb: Optional[float] = Field(None, description="Disk storage in GB")
    gpu_required: bool = Field(False, description="Whether GPU is needed")
    gpu_type: Optional[str] = Field(None, description="GPU type if needed (e.g., A100, T4)")
    gpu_vram_gb: Optional[int] = Field(None, description="GPU VRAM needed in GB")


class TrafficEstimate(BaseModel):
    monthly_requests: Optional[int] = Field(None, description="Estimated monthly requests")
    monthly_bandwidth_gb: Optional[float] = Field(None, description="Monthly bandwidth in GB")
    concurrent_users: Optional[int] = Field(None, description="Peak concurrent users")
    daily_active_users: Optional[int] = Field(None, description="Daily active users")


class WorkloadRequirement(BaseModel):
    """Full description of what the user wants to deploy."""
    description: str = Field(..., description="Natural language description of the workload")
    workload_types: list[WorkloadType] = Field(default_factory=list)
    tech_stack: list[str] = Field(default_factory=list, description="e.g., ['Next.js', 'PostgreSQL', 'Redis']")
    compute: ComputeRequirements = Field(default_factory=ComputeRequirements)
    traffic: TrafficEstimate = Field(default_factory=TrafficEstimate)
    budget_monthly_usd: Optional[float] = Field(None, description="Maximum monthly budget in USD")
    preferred_regions: list[str] = Field(default_factory=list, description="e.g., ['us-east', 'eu-west']")
    compliance_requirements: list[str] = Field(default_factory=list, description="e.g., ['GDPR', 'HIPAA', 'SOC2']")
    high_availability: bool = Field(False, description="Whether HA is required")
    auto_scaling: bool = Field(False, description="Whether auto-scaling is needed")


# --- Pricing & Cost ---

class CostLineItem(BaseModel):
    category: str = Field(..., description="e.g., 'compute', 'storage', 'bandwidth', 'database'")
    service: str = Field(..., description="e.g., 'EC2 t3.medium', 'RDS PostgreSQL'")
    monthly_cost_usd: float
    notes: Optional[str] = None


class CostBreakdown(BaseModel):
    provider: str
    line_items: list[CostLineItem] = Field(default_factory=list)
    monthly_total_usd: float = 0.0
    yearly_total_usd: float = 0.0
    free_tier_savings_usd: float = 0.0
    notes: Optional[str] = None

    def calculate_totals(self) -> None:
        self.monthly_total_usd = sum(item.monthly_cost_usd for item in self.line_items)
        self.yearly_total_usd = self.monthly_total_usd * 12


# --- Provider & Compute Options ---

class ComputeOption(BaseModel):
    provider: str
    service_name: str = Field(..., description="e.g., 'EC2', 'Droplet', 'CX21'")
    instance_type: str = Field(..., description="e.g., 't3.medium', 's-2vcpu-4gb'")
    vcpus: int
    ram_gb: float
    storage_gb: float
    monthly_cost_usd: float
    hourly_cost_usd: Optional[float] = None
    region: Optional[str] = None
    notes: Optional[str] = None


class DatabaseOption(BaseModel):
    provider: str
    service_name: str = Field(..., description="e.g., 'RDS', 'Cloud SQL', 'Managed DB'")
    engine: str = Field(..., description="e.g., 'PostgreSQL', 'MySQL', 'MongoDB'")
    storage_gb: float
    ram_gb: Optional[float] = None
    monthly_cost_usd: float
    managed: bool = True
    notes: Optional[str] = None


class GPUOption(BaseModel):
    provider: str
    service_name: str
    gpu_type: str = Field(..., description="e.g., 'A100', 'T4', 'RTX 4090'")
    gpu_count: int = 1
    gpu_vram_gb: int
    vcpus: int
    ram_gb: float
    hourly_cost_usd: float
    monthly_cost_usd: Optional[float] = None
    notes: Optional[str] = None


class FreeTierInfo(BaseModel):
    provider: str
    services: list[dict] = Field(default_factory=list, description="List of free tier offerings")
    always_free: bool = Field(False, description="Whether the free tier is permanent")
    duration_months: Optional[int] = Field(None, description="Duration if time-limited")
    notes: Optional[str] = None


# --- Deployment Plan ---

class DeploymentComponent(BaseModel):
    """A single component of the deployment (e.g., web server, database, cache)."""
    name: str = Field(..., description="e.g., 'Web Server', 'Database', 'Cache'")
    workload_type: WorkloadType
    provider: str
    service: str
    configuration: str = Field(..., description="Human-readable config description")
    monthly_cost_usd: float
    deployment_strategy: DeploymentStrategy
    notes: Optional[str] = None


class DeploymentOption(BaseModel):
    """A complete deployment option across one or more providers."""
    rank: int = Field(..., description="Ranking (1 = best)")
    title: str = Field(..., description="e.g., 'Budget: Hetzner VPS + Supabase'")
    strategy: DeploymentStrategy
    components: list[DeploymentComponent] = Field(default_factory=list)
    cost_breakdown: CostBreakdown
    pros: list[str] = Field(default_factory=list)
    cons: list[str] = Field(default_factory=list)
    best_for: str = Field("", description="Who this option is best for")


class ScalingStage(BaseModel):
    stage: ScaleStage
    description: str
    users_range: str = Field(..., description="e.g., '0-1,000 DAU'")
    estimated_monthly_cost_usd: float
    infrastructure: str = Field(..., description="What the infra looks like at this stage")
    key_changes: list[str] = Field(default_factory=list, description="What changes from the previous stage")


class ScalingPlan(BaseModel):
    stages: list[ScalingStage] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)
    migration_notes: list[str] = Field(default_factory=list)


class DeploymentPlan(BaseModel):
    """The complete output of the agent — a full deployment recommendation."""
    requirements_summary: str
    options: list[DeploymentOption] = Field(default_factory=list)
    recommended_option: Optional[int] = Field(None, description="Index of recommended option")
    scaling_plan: Optional[ScalingPlan] = None
    free_tier_opportunities: list[str] = Field(default_factory=list)
    additional_notes: list[str] = Field(default_factory=list)
