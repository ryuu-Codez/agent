"""Predefined workload templates for common application types."""

from __future__ import annotations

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
