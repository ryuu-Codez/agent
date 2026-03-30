"""Catalog of deployment strategies with characteristics and recommendations."""

from __future__ import annotations

DEPLOYMENT_STRATEGIES = {
    "vps": {
        "name": "VPS (Virtual Private Server)",
        "description": "Traditional virtual machine with full OS access. Simple, flexible, predictable pricing.",
        "best_for": [
            "Small to medium web apps",
            "API backends",
            "Self-hosted databases",
            "Side projects and MVPs",
            "Apps needing full server control",
        ],
        "providers": ["Hetzner", "DigitalOcean", "Vultr", "Linode", "OVH", "AWS EC2", "GCP Compute Engine"],
        "pros": [
            "Simple to understand and manage",
            "Predictable monthly cost",
            "Full root access",
            "Can run anything",
            "Easy to start (~$4-6/mo for basic VPS)",
        ],
        "cons": [
            "Manual scaling",
            "You manage the OS, security, updates",
            "Single point of failure without HA setup",
            "Fixed resources even when idle",
        ],
        "scaling_approach": "Vertical (bigger instance) → Horizontal (load balancer + multiple VPS) → Managed services",
        "cost_range": "$4-200+/mo",
        "complexity": "low",
    },
    "containers": {
        "name": "Containers (Docker)",
        "description": "Containerized deployment on managed container platforms or self-hosted Docker.",
        "best_for": [
            "Microservices",
            "Apps needing consistent environments",
            "CI/CD pipelines",
            "Multi-service applications",
        ],
        "providers": ["Fly.io", "AWS ECS/Fargate", "GCP Cloud Run", "Azure Container Apps", "Railway", "Render"],
        "pros": [
            "Consistent environments (dev = prod)",
            "Easy to scale containers",
            "Good for microservices",
            "Many managed options available",
        ],
        "cons": [
            "Docker knowledge required",
            "Networking can be complex",
            "Cold starts on some platforms",
            "Storage is ephemeral by default",
        ],
        "scaling_approach": "Horizontal auto-scaling of container instances",
        "cost_range": "$0 (free tiers) - $500+/mo",
        "complexity": "medium",
    },
    "kubernetes": {
        "name": "Kubernetes (K8s)",
        "description": "Container orchestration for complex, multi-service deployments at scale.",
        "best_for": [
            "Large-scale microservices (10+ services)",
            "Enterprise deployments",
            "Multi-team organizations",
            "Apps needing complex networking/service mesh",
        ],
        "providers": ["AWS EKS", "GCP GKE", "Azure AKS", "DigitalOcean K8s", "Self-managed K3s on VPS"],
        "pros": [
            "Industry standard for large deployments",
            "Auto-scaling, self-healing",
            "Service discovery, load balancing built-in",
            "Huge ecosystem (Helm, Istio, etc.)",
        ],
        "cons": [
            "Significant complexity and learning curve",
            "Minimum ~$70-100/mo for managed K8s",
            "Overkill for small apps",
            "Requires dedicated DevOps knowledge",
        ],
        "scaling_approach": "Horizontal Pod Autoscaler + Cluster Autoscaler",
        "cost_range": "$70-10,000+/mo",
        "complexity": "high",
    },
    "serverless": {
        "name": "Serverless / Functions",
        "description": "Pay-per-execution functions with zero infrastructure management.",
        "best_for": [
            "API endpoints with variable traffic",
            "Event-driven processing",
            "Webhooks and background jobs",
            "Apps with unpredictable traffic patterns",
            "Startups wanting to minimize costs at low scale",
        ],
        "providers": ["AWS Lambda", "GCP Cloud Functions", "Azure Functions", "Cloudflare Workers", "Vercel Functions", "Netlify Functions"],
        "pros": [
            "Pay only for what you use",
            "Auto-scales to zero (no idle cost)",
            "No server management",
            "Generous free tiers",
        ],
        "cons": [
            "Cold starts (latency spikes)",
            "Execution time limits (15min Lambda, 30s CF Workers)",
            "Vendor lock-in potential",
            "Can get expensive at high scale",
            "Debugging is harder",
        ],
        "scaling_approach": "Automatic — scales with requests",
        "cost_range": "$0 (free tier) - varies with usage",
        "complexity": "low-medium",
    },
    "paas": {
        "name": "PaaS (Platform as a Service)",
        "description": "Managed platforms that handle deployment, scaling, and operations.",
        "best_for": [
            "Teams wanting minimal DevOps",
            "Quick prototypes and MVPs",
            "Small teams without infra expertise",
            "Standard web apps and APIs",
        ],
        "providers": ["Railway", "Render", "Fly.io", "Heroku", "Google App Engine", "Azure App Service"],
        "pros": [
            "Git push to deploy",
            "Managed databases, Redis, etc.",
            "Built-in CI/CD",
            "Free tiers available",
        ],
        "cons": [
            "Higher cost at scale vs VPS",
            "Less control over infrastructure",
            "Vendor lock-in",
            "Can be slow for custom configs",
        ],
        "scaling_approach": "Platform-managed auto-scaling",
        "cost_range": "$0 (free tier) - $200+/mo",
        "complexity": "low",
    },
    "edge": {
        "name": "Edge Computing",
        "description": "Deploy code at edge locations worldwide for minimal latency.",
        "best_for": [
            "Global low-latency APIs",
            "Static sites with dynamic elements",
            "A/B testing and personalization",
            "Real-time applications",
        ],
        "providers": ["Cloudflare Workers", "Vercel Edge Functions", "Deno Deploy", "Fastly Compute"],
        "pros": [
            "Sub-50ms latency globally",
            "No cold starts (Cloudflare Workers)",
            "Generous free tiers",
            "Built-in CDN",
        ],
        "cons": [
            "Limited runtime (no Node.js, limited APIs)",
            "Small memory/CPU limits",
            "No persistent connections to databases (use HTTP-based DBs)",
            "New paradigm — different programming model",
        ],
        "scaling_approach": "Automatic edge scaling — runs in 300+ locations",
        "cost_range": "$0 (free tier) - pay per request",
        "complexity": "medium",
    },
    "static_hosting": {
        "name": "Static Site Hosting",
        "description": "Host static sites (HTML/CSS/JS) with CDN and optional serverless functions.",
        "best_for": [
            "Marketing sites",
            "Documentation",
            "Blogs (Gatsby, Hugo, Next.js static)",
            "SPAs (React, Vue, Angular)",
        ],
        "providers": ["Cloudflare Pages", "Vercel", "Netlify", "GitHub Pages", "AWS S3 + CloudFront"],
        "pros": [
            "Free for most use cases",
            "Global CDN included",
            "Instant deploys from Git",
            "Zero maintenance",
        ],
        "cons": [
            "No server-side logic (use serverless functions)",
            "Build time limits on free tiers",
            "Large sites may hit bandwidth limits",
        ],
        "scaling_approach": "CDN handles scaling automatically",
        "cost_range": "$0 (most cases free)",
        "complexity": "very low",
    },
    "hybrid": {
        "name": "Hybrid / Multi-Cloud",
        "description": "Mix different providers and strategies for different components.",
        "best_for": [
            "Cost optimization (cheapest provider per component)",
            "Compliance (data residency requirements)",
            "Avoiding vendor lock-in",
            "Complex apps with different component needs",
        ],
        "providers": ["Mix of any providers"],
        "pros": [
            "Optimize cost per component",
            "Best tool for each job",
            "Redundancy across providers",
        ],
        "cons": [
            "More complex to manage",
            "Cross-provider networking",
            "Multiple billing accounts",
        ],
        "scaling_approach": "Component-specific scaling strategies",
        "cost_range": "Varies — often cheapest overall",
        "complexity": "medium-high",
        "example": "Cloudflare Pages (frontend) + Hetzner VPS (API) + Supabase (database) + Cloudflare R2 (storage)",
    },
}


def get_strategy(name: str) -> dict | None:
    return DEPLOYMENT_STRATEGIES.get(name)


def get_all_strategies() -> dict:
    return DEPLOYMENT_STRATEGIES


def recommend_strategies(workload_type: str, budget: float | None = None, complexity_preference: str = "low") -> list[str]:
    """Recommend deployment strategies based on workload characteristics."""
    recommendations = []
    for key, strategy in DEPLOYMENT_STRATEGIES.items():
        if complexity_preference == "low" and strategy["complexity"] in ("high",):
            continue
        recommendations.append(key)
    return recommendations
