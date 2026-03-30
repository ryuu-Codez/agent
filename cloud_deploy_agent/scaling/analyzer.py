"""Scaling strategy analyzer — generates scaling roadmaps."""

from __future__ import annotations

from ..agent.models import ScaleStage, ScalingPlan, ScalingStage


class ScalingAnalyzer:
    """Generates scaling roadmaps based on current setup and growth projections."""

    def generate_scaling_plan(
        self,
        current_monthly_cost: float,
        current_users: int,
        target_users: int,
        workload_type: str = "web_app",
        provider: str = "",
    ) -> ScalingPlan:
        """Generate a generic scaling plan based on user growth projections."""

        stages = []

        # Stage 1: Free Tier
        stages.append(ScalingStage(
            stage=ScaleStage.FREE_TIER,
            description="Start with free tier resources to validate the idea",
            users_range="0 - 500 DAU",
            estimated_monthly_cost_usd=0.0,
            infrastructure=(
                "Oracle Cloud free tier (4 ARM cores, 24GB RAM) or "
                "Cloudflare Pages + Workers (frontend + API) + "
                "Supabase free tier (500MB PostgreSQL)"
            ),
            key_changes=[
                "Deploy on free tier services",
                "Use Cloudflare for CDN and DDoS protection (free)",
                "Self-hosted DB or free managed tier",
                "Basic monitoring with free tools (UptimeRobot, Grafana Cloud free)",
            ],
        ))

        # Stage 2: MVP
        stages.append(ScalingStage(
            stage=ScaleStage.MVP,
            description="First paid infrastructure for reliable production use",
            users_range="500 - 5,000 DAU",
            estimated_monthly_cost_usd=15.0,
            infrastructure=(
                "Hetzner CX22 VPS ($4.49/mo) for API + "
                "Managed DB starter tier ($10-15/mo) + "
                "Cloudflare (free CDN)"
            ),
            key_changes=[
                "Move to a small paid VPS for reliability",
                "Set up automated backups",
                "Add basic caching (Redis on the same VPS)",
                "Implement proper logging",
                "Set up CI/CD pipeline",
            ],
        ))

        # Stage 3: Growth
        stages.append(ScalingStage(
            stage=ScaleStage.GROWTH,
            description="Scale infrastructure for growing user base",
            users_range="5,000 - 50,000 DAU",
            estimated_monthly_cost_usd=100.0,
            infrastructure=(
                "2-3 VPS instances behind load balancer + "
                "Managed database with read replica + "
                "Dedicated Redis instance + CDN"
            ),
            key_changes=[
                "Add horizontal scaling (multiple app instances)",
                "Set up load balancer",
                "Add database read replica",
                "Dedicated cache server (Redis/Valkey)",
                "Implement CDN for static assets",
                "Add APM monitoring (Datadog, New Relic, or self-hosted)",
                "Consider moving to containers (Docker) for easier deployment",
            ],
        ))

        # Stage 4: Scale
        stages.append(ScalingStage(
            stage=ScaleStage.SCALE,
            description="Enterprise-grade infrastructure with high availability",
            users_range="50,000 - 500,000 DAU",
            estimated_monthly_cost_usd=800.0,
            infrastructure=(
                "Auto-scaling container cluster (K8s or managed containers) + "
                "Multi-AZ managed database + "
                "Redis cluster + CDN + "
                "Object storage for user uploads"
            ),
            key_changes=[
                "Move to container orchestration (K8s, ECS, or Cloud Run)",
                "Multi-AZ database deployment",
                "Redis cluster for HA caching",
                "Implement auto-scaling policies",
                "Add multi-region CDN",
                "Database connection pooling (PgBouncer)",
                "Consider sharding or read replicas for hot tables",
                "Implement queue-based processing for heavy tasks",
            ],
        ))

        # Stage 5: Enterprise
        stages.append(ScalingStage(
            stage=ScaleStage.ENTERPRISE,
            description="Multi-region, globally distributed infrastructure",
            users_range="500,000+ DAU",
            estimated_monthly_cost_usd=5000.0,
            infrastructure=(
                "Multi-region Kubernetes clusters + "
                "Global database with regional replicas + "
                "Edge caching + Multi-region CDN + "
                "Dedicated monitoring and observability stack"
            ),
            key_changes=[
                "Multi-region deployment for latency and redundancy",
                "Global load balancing (Cloudflare, AWS Global Accelerator)",
                "Regional database replicas",
                "Edge caching for hot data",
                "Dedicated SRE/platform team",
                "Negotiate enterprise pricing (reserved instances, EDPs)",
                "Implement chaos engineering",
                "SOC2/compliance infrastructure",
            ],
        ))

        return ScalingPlan(
            stages=stages,
            recommendations=[
                "Always start with the simplest option that meets your needs",
                "Don't pre-optimize — scale when you see real bottlenecks",
                "Database is usually the first bottleneck — invest in caching early",
                "Bandwidth costs add up — use Cloudflare (free) or providers with free/cheap bandwidth",
                "Monitor before scaling — use real data to decide what to optimize",
                "Consider Hetzner or OVH for 3-5x cheaper compute vs AWS/GCP",
            ],
            migration_notes=[
                "Free → MVP: Minimal downtime, simple server migration",
                "MVP → Growth: Need load balancer and DB migration to managed service",
                "Growth → Scale: Containerize apps, plan database migration window",
                "Scale → Enterprise: Major architectural changes, consider gradual multi-region rollout",
            ],
        )
