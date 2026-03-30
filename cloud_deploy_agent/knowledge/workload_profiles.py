"""Predefined workload templates for common application types."""

from __future__ import annotations

ZERO_COST_BLUEPRINTS = {
    "full_serverless_free": {
        "name": "Full Serverless Stack ($0/mo)",
        "description": "Complete app stack using only Cloudflare free tier — no credit card needed",
        "monthly_cost": 0,
        "components": {
            "frontend": "Cloudflare Pages (unlimited sites, 500 builds/mo, global CDN)",
            "api": "Cloudflare Workers (100K requests/day free)",
            "database": "Cloudflare D1 (5GB SQLite, 5M reads/day)",
            "storage": "Cloudflare R2 (10GB, zero egress fees)",
            "kv_store": "Cloudflare KV (100K reads/day)",
            "dns_ssl_cdn": "Cloudflare (always free)",
        },
        "best_for": "Static sites, JAMstack apps, lightweight APIs, hobby projects",
        "limits": "Workers have 10ms CPU time (free), D1 is SQLite (not PostgreSQL)",
        "handles_up_to": "~1,000 DAU easily",
    },
    "oracle_free_server": {
        "name": "Oracle Cloud Free Server ($0/mo)",
        "description": "Most powerful free tier — run anything on 4 ARM cores with 24GB RAM",
        "monthly_cost": 0,
        "components": {
            "compute": "Oracle Cloud Ampere A1 (4 cores, 24GB RAM, 200GB storage — always free)",
            "database": "Self-hosted PostgreSQL on the same server",
            "cache": "Self-hosted Redis on the same server",
            "app": "Docker Compose with your full stack",
            "lb": "Oracle Free Load Balancer (10 Mbps)",
            "bandwidth": "10TB/month outbound (free)",
        },
        "best_for": "Full-stack apps, Docker deployments, apps needing PostgreSQL/Redis, side projects",
        "limits": "ARM-based (most frameworks work fine), single region, no SLA",
        "handles_up_to": "~500-1,000 DAU depending on workload",
    },
    "supabase_vercel_free": {
        "name": "Supabase + Vercel Free ($0/mo)",
        "description": "Best free stack for Next.js / React apps with PostgreSQL",
        "monthly_cost": 0,
        "components": {
            "frontend": "Vercel Hobby (100GB bandwidth, serverless functions, edge functions)",
            "database": "Supabase Free (500MB PostgreSQL + Auth + Realtime + Storage)",
            "auth": "Supabase Auth (50K MAU free)",
            "storage": "Supabase Storage (1GB free) + Cloudflare R2 overflow",
            "cdn": "Vercel Edge Network (global CDN included)",
        },
        "best_for": "Next.js SaaS apps, React apps, apps needing real-time subscriptions",
        "limits": "Supabase pauses after 1 week inactivity (free tier), 500MB DB limit",
        "handles_up_to": "~500 DAU",
    },
    "fly_railway_free": {
        "name": "Fly.io / Railway Free ($0-5/mo)",
        "description": "PaaS free tiers for containerized apps",
        "monthly_cost": 0,
        "components": {
            "option_a": "Fly.io: 3 free shared VMs (256MB RAM each) + 3GB volume + 160GB bandwidth",
            "option_b": "Railway: $5 free credit/month (no credit card) — runs any Docker container",
            "database": "Fly.io Postgres (on free VM) or Railway managed PostgreSQL",
        },
        "best_for": "Docker-based apps, Python/Go/Rust backends, apps needing persistent connections",
        "limits": "Small RAM on free tiers, Railway $5 credit can run out with heavy usage",
        "handles_up_to": "~100-500 DAU",
    },
    "five_dollar_production": {
        "name": "Production-Ready for $5/mo",
        "description": "When free tiers aren't enough — the absolute cheapest reliable paid option",
        "monthly_cost": 5,
        "components": {
            "compute": "Hetzner CAX11 ARM ($3.79/mo — 2 vCPU, 4GB RAM, 40GB SSD)",
            "database": "Self-hosted PostgreSQL on same server",
            "cache": "Self-hosted Redis on same server",
            "cdn": "Cloudflare (free)",
            "backups": "Hetzner snapshots ($0.60/mo for 20GB)",
            "monitoring": "UptimeRobot free + Grafana Cloud free",
        },
        "best_for": "When you outgrow free tiers but want rock-bottom cost with full control",
        "limits": "Single server (no HA), you manage everything, ARM-based",
        "handles_up_to": "~2,000-5,000 DAU",
    },
}


WORKLOAD_PROFILES = {
    "saas_web_app": {
        "name": "SaaS Web Application",
        "description": "Full-stack web app with frontend, API, database, and background jobs",
        "components": [
            {"name": "Frontend", "type": "static_site", "tech": "React/Next.js/Vue"},
            {"name": "API Backend", "type": "web_app", "tech": "Node.js/Python/Go"},
            {"name": "Database", "type": "database", "tech": "PostgreSQL"},
            {"name": "Cache", "type": "cache", "tech": "Redis"},
            {"name": "Background Jobs", "type": "worker", "tech": "Queue + workers"},
            {"name": "File Storage", "type": "object_storage", "tech": "S3/R2"},
        ],
        "recommended_strategies": ["hybrid", "paas", "containers"],
        "budget_deployment": {
            "description": "Cloudflare Pages (frontend) + Hetzner VPS (API + Redis) + Supabase (DB) + Cloudflare R2 (storage)",
            "estimated_cost": "$4-15/mo",
        },
        "scaling_notes": "Start with single VPS, add managed DB when you need HA, add caching at ~10K DAU",
    },
    "api_backend": {
        "name": "API Backend / Microservices",
        "description": "REST or GraphQL API serving mobile or web clients",
        "components": [
            {"name": "API Server", "type": "web_app", "tech": "Node.js/Python/Go/Rust"},
            {"name": "Database", "type": "database", "tech": "PostgreSQL/MongoDB"},
            {"name": "Cache", "type": "cache", "tech": "Redis (optional)"},
        ],
        "recommended_strategies": ["serverless", "containers", "vps"],
        "budget_deployment": {
            "description": "Cloudflare Workers (serverless) + D1 or Turso (SQLite DB). Or Fly.io free tier.",
            "estimated_cost": "$0 (free tier)",
        },
        "scaling_notes": "Serverless scales automatically. For VPS: start 1 instance, add load balancer at 50K RPM",
    },
    "static_site": {
        "name": "Static Website / Blog / Docs",
        "description": "HTML/CSS/JS site, possibly with a static site generator",
        "components": [
            {"name": "Static Files", "type": "static_site", "tech": "HTML/Gatsby/Hugo/Next.js"},
            {"name": "CDN", "type": "cdn", "tech": "Built-in with hosting"},
        ],
        "recommended_strategies": ["static_hosting"],
        "budget_deployment": {
            "description": "Cloudflare Pages or Vercel or Netlify. All free.",
            "estimated_cost": "$0",
        },
        "scaling_notes": "CDN handles all scaling. Essentially infinite scale at free tier.",
    },
    "ml_model_serving": {
        "name": "ML Model Serving / Inference",
        "description": "Serving machine learning models for real-time or batch inference",
        "components": [
            {"name": "Model Server", "type": "gpu_workload", "tech": "PyTorch/TensorFlow/ONNX"},
            {"name": "API Gateway", "type": "web_app", "tech": "FastAPI/Flask"},
            {"name": "Model Storage", "type": "object_storage", "tech": "S3/R2"},
        ],
        "recommended_strategies": ["containers", "serverless", "vps"],
        "budget_deployment": {
            "description": "RunPod serverless ($0.00026/s for GPU) or Hetzner dedicated GPU server",
            "estimated_cost": "$0.50-5/day depending on traffic",
        },
        "scaling_notes": "Use serverless GPU for bursty traffic. Dedicated GPU for steady traffic (cheaper at >50% utilization).",
    },
    "gpu_training": {
        "name": "ML Model Training",
        "description": "Training machine learning models on GPU instances",
        "components": [
            {"name": "GPU Instance", "type": "gpu_workload", "tech": "PyTorch/JAX"},
            {"name": "Data Storage", "type": "object_storage", "tech": "S3/GCS"},
            {"name": "Experiment Tracking", "type": "web_app", "tech": "MLflow/W&B"},
        ],
        "recommended_strategies": ["vps"],
        "budget_deployment": {
            "description": "Lambda Labs or RunPod spot instances for training. Vast.ai for cheapest GPUs.",
            "estimated_cost": "$0.50-3/hour depending on GPU",
        },
        "scaling_notes": "Scale by adding more GPUs or using distributed training. Use spot/preemptible for 60-80% savings.",
    },
    "database_cluster": {
        "name": "Database Deployment",
        "description": "Managed or self-hosted database cluster",
        "components": [
            {"name": "Primary DB", "type": "database", "tech": "PostgreSQL/MySQL/MongoDB"},
            {"name": "Read Replicas", "type": "database", "tech": "Same as primary"},
            {"name": "Backups", "type": "object_storage", "tech": "Automated"},
        ],
        "recommended_strategies": ["vps", "containers"],
        "budget_deployment": {
            "description": "Supabase free tier (500MB PostgreSQL) or self-hosted on Hetzner CX22 ($4.49/mo)",
            "estimated_cost": "$0-5/mo",
        },
        "scaling_notes": "Start self-hosted, move to managed when you need HA. Add read replicas at 10K+ queries/sec.",
    },
    "real_time_app": {
        "name": "Real-time Application (WebSocket/Chat)",
        "description": "Apps requiring persistent connections (chat, gaming, collaboration)",
        "components": [
            {"name": "WebSocket Server", "type": "web_app", "tech": "Node.js/Go/Elixir"},
            {"name": "Database", "type": "database", "tech": "PostgreSQL + Redis"},
            {"name": "Message Broker", "type": "message_queue", "tech": "Redis PubSub/NATS"},
        ],
        "recommended_strategies": ["vps", "containers"],
        "budget_deployment": {
            "description": "Fly.io free tier (3 VMs) or Hetzner VPS. Not suitable for serverless due to persistent connections.",
            "estimated_cost": "$0-10/mo",
        },
        "scaling_notes": "Sticky sessions needed. Scale with multiple instances + Redis for cross-instance communication.",
    },
    "ecommerce": {
        "name": "E-commerce Platform",
        "description": "Online store with product catalog, cart, payments, and order management",
        "components": [
            {"name": "Frontend", "type": "static_site", "tech": "Next.js/Nuxt"},
            {"name": "API Backend", "type": "web_app", "tech": "Node.js/Python"},
            {"name": "Database", "type": "database", "tech": "PostgreSQL"},
            {"name": "Search", "type": "web_app", "tech": "Meilisearch/Typesense"},
            {"name": "File Storage", "type": "object_storage", "tech": "S3/R2 (product images)"},
            {"name": "CDN", "type": "cdn", "tech": "Cloudflare"},
        ],
        "recommended_strategies": ["hybrid", "paas", "vps"],
        "budget_deployment": {
            "description": "Vercel (frontend) + Railway (API) + Supabase (DB) + Cloudflare R2 (images)",
            "estimated_cost": "$0-20/mo for MVP",
        },
        "scaling_notes": "CDN for images is critical. Add search engine early. Managed DB for reliability when handling payments.",
    },
}


def get_profile(name: str) -> dict | None:
    return WORKLOAD_PROFILES.get(name)


def get_all_profiles() -> dict:
    return WORKLOAD_PROFILES


def match_profile(description: str) -> list[str]:
    """Simple keyword matching to suggest relevant workload profiles."""
    description_lower = description.lower()
    matches = []
    keywords_map = {
        "saas_web_app": ["saas", "web app", "full stack", "fullstack", "dashboard"],
        "api_backend": ["api", "backend", "rest", "graphql", "microservice"],
        "static_site": ["static", "blog", "docs", "documentation", "landing page", "portfolio"],
        "ml_model_serving": ["ml", "machine learning", "model serving", "inference", "ai model", "llm"],
        "gpu_training": ["training", "fine-tune", "finetune", "gpu training"],
        "database_cluster": ["database", "db cluster", "postgresql cluster", "mongo cluster"],
        "real_time_app": ["real-time", "realtime", "websocket", "chat", "gaming", "collaboration"],
        "ecommerce": ["ecommerce", "e-commerce", "shop", "store", "marketplace", "cart"],
    }
    for profile_key, keywords in keywords_map.items():
        if any(kw in description_lower for kw in keywords):
            matches.append(profile_key)
    return matches if matches else ["saas_web_app"]
