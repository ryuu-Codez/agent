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

        # Stage 0: Zero Cost — deploy for absolutely $0
        stages.append(ScalingStage(
            stage=ScaleStage.ZERO_COST,
            description="Deploy your project for absolutely $0/month — perfect for building, testing, and launching",
            users_range="0 users (development / pre-launch)",
            estimated_monthly_cost_usd=0.0,
            infrastructure=(
                "100% free stack — no credit card needed:\n"
                "• Frontend: Cloudflare Pages or Vercel or Netlify (free static hosting + CDN)\n"
                "• Backend API: Cloudflare Workers (100K req/day free) or Vercel Serverless Functions\n"
                "• Database: Supabase free (500MB PostgreSQL) or Cloudflare D1 (5GB SQLite) or Vercel Postgres (256MB)\n"
                "• File Storage: Cloudflare R2 (10GB free, zero egress fees)\n"
                "• Auth: Supabase Auth (50K MAU free) or Clerk free tier\n"
                "• DNS/SSL/CDN: Cloudflare (always free)\n"
                "• Monitoring: UptimeRobot (free) + Sentry free tier\n"
                "• OR: Oracle Cloud free tier — 4 ARM cores, 24GB RAM, 200GB storage (run EVERYTHING on one powerful free server)"
            ),
            key_changes=[
                "Use only always-free tiers — no credit card, no surprise bills",
                "Cloudflare Pages/Workers + D1/R2 = complete free stack with global CDN",
                "Oracle Cloud free tier is the most powerful: 4 ARM Ampere cores + 24GB RAM forever free",
                "Supabase free tier gives you PostgreSQL + Auth + Realtime + Storage",
                "GitHub Actions free tier for CI/CD (2,000 minutes/month)",
                "Use Cloudflare Tunnel to expose local services without a public IP",
                "Good enough to build, test, demo to investors, and soft-launch",
            ],
        ))

        # Stage 1: Early Adopters — first 5-50 real users
        stages.append(ScalingStage(
            stage=ScaleStage.EARLY_ADOPTERS,
            description="First real users (friends, beta testers, early customers) — still $0 or under $5/month",
            users_range="1 - 50 DAU (~5 concurrent users)",
            estimated_monthly_cost_usd=0.0,
            infrastructure=(
                "Same free stack as Stage 0, now serving real traffic:\n"
                "• Option A (Serverless — $0): Cloudflare Pages + Workers + D1 + R2 — handles 100K requests/day free\n"
                "• Option B (VPS — $0): Oracle Cloud free 4-core ARM — run Docker Compose with app + DB + Redis on one server\n"
                "• Option C (PaaS — $0-5): Railway trial ($5 free credit) or Render free tier or Fly.io free (3 VMs)\n"
                "• Database: Supabase free handles 500MB / ~50K rows easily\n"
                "• For 5 users, ANY free tier is more than enough"
            ),
            key_changes=[
                "No infrastructure changes needed from Stage 0 — free tiers handle 5-50 users easily",
                "Set up automated backups (pg_dump cron on Oracle free, or Supabase auto-backups)",
                "Add basic error tracking (Sentry free: 5K events/month)",
                "Set up a custom domain ($10-15/year for .com, free on Cloudflare DNS)",
                "Add basic analytics (Plausible Cloud free for <10K pageviews, or self-host on Oracle free)",
                "Consider adding Redis/Valkey on the same Oracle free server for caching/sessions",
                "Total cost: $0/month (or $0-5 if using Railway/Render paid tier for convenience)",
            ],
        ))

        # Stage 2: Free Tier at Scale — pushing free tiers to their limits
        stages.append(ScalingStage(
            stage=ScaleStage.FREE_TIER,
            description="Maximize free tiers — serve hundreds of users at $0/month",
            users_range="50 - 500 DAU",
            estimated_monthly_cost_usd=0.0,
            infrastructure=(
                "Push free tiers to their limits:\n"
                "• Compute: Oracle Cloud free (4 ARM cores handles hundreds of concurrent users)\n"
                "• Frontend: Cloudflare Pages (unlimited bandwidth, global CDN)\n"
                "• API: Cloudflare Workers (100K req/day = ~70 req/min sustained)\n"
                "• Database: Supabase free (approaching 500MB limit — plan migration)\n"
                "• Cache: Redis on Oracle free server (plenty of RAM)\n"
                "• Storage: Cloudflare R2 (10GB free) + Oracle Object Storage (10GB free)\n"
                "• Load Balancer: Oracle free LB (10 Mbps) if running multiple instances"
            ),
            key_changes=[
                "Monitor free tier usage limits — set up alerts before hitting caps",
                "Optimize database queries to stay within Supabase free tier longer",
                "Add Cloudflare caching rules to reduce origin requests",
                "Consider moving DB to self-hosted PostgreSQL on Oracle free (no size limit)",
                "Set up proper CI/CD pipeline (GitHub Actions free)",
                "Add uptime monitoring and alerting",
                "Start planning migration to paid tier when approaching free tier limits",
            ],
        ))

        # Stage 3: MVP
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
