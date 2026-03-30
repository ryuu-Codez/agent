"""Comprehensive free tier catalog for all major cloud providers."""

from __future__ import annotations

FREE_TIER_CATALOG = {
    "oracle_cloud": {
        "provider": "Oracle Cloud",
        "always_free": True,
        "highlight": "BEST free tier in the industry",
        "services": [
            {
                "service": "ARM Compute (Ampere A1)",
                "free_limit": "4 OCPUs, 24GB RAM, 200GB boot volume (total across instances)",
                "notes": "Always free. Can run as 1x4-core or 4x1-core instances. ARM-based.",
            },
            {
                "service": "AMD Compute (E2.1.Micro)",
                "free_limit": "2 instances, 1GB RAM each",
                "notes": "Always free. x86 compatible.",
            },
            {
                "service": "Block Storage",
                "free_limit": "200GB total",
                "notes": "Always free.",
            },
            {
                "service": "Object Storage",
                "free_limit": "10GB",
                "notes": "Always free.",
            },
            {
                "service": "Autonomous Database",
                "free_limit": "2 databases, 20GB each",
                "notes": "Always free. Oracle APEX included.",
            },
            {
                "service": "Load Balancer",
                "free_limit": "1 flexible load balancer",
                "notes": "Always free. 10 Mbps.",
            },
            {
                "service": "Bandwidth",
                "free_limit": "10TB/month outbound",
                "notes": "Always free. Incredibly generous.",
            },
        ],
    },
    "aws": {
        "provider": "AWS",
        "always_free": False,
        "highlight": "12-month free tier + always-free services",
        "services": [
            {
                "service": "EC2",
                "free_limit": "750 hours/month t2.micro (12 months)",
                "notes": "Linux or Windows. ~$8.50/mo value.",
            },
            {
                "service": "Lambda",
                "free_limit": "1M requests + 400,000 GB-seconds/month",
                "notes": "Always free.",
            },
            {
                "service": "S3",
                "free_limit": "5GB storage (12 months)",
                "notes": "2,000 PUT + 20,000 GET requests.",
            },
            {
                "service": "RDS",
                "free_limit": "750 hours/month db.t2.micro (12 months)",
                "notes": "PostgreSQL, MySQL, MariaDB.",
            },
            {
                "service": "DynamoDB",
                "free_limit": "25GB storage + 25 RCU + 25 WCU",
                "notes": "Always free.",
            },
            {
                "service": "CloudFront",
                "free_limit": "1TB data transfer + 10M requests/month",
                "notes": "Always free.",
            },
        ],
    },
    "gcp": {
        "provider": "Google Cloud",
        "always_free": True,
        "highlight": "$300 credit for 90 days + always-free tier",
        "services": [
            {
                "service": "Compute Engine",
                "free_limit": "1 e2-micro instance (us regions)",
                "notes": "Always free. 0.25 vCPU, 1GB RAM.",
            },
            {
                "service": "Cloud Run",
                "free_limit": "2M requests/month + 360K vCPU-seconds",
                "notes": "Always free. Great for containers.",
            },
            {
                "service": "Cloud Functions",
                "free_limit": "2M invocations/month",
                "notes": "Always free.",
            },
            {
                "service": "Cloud Storage",
                "free_limit": "5GB in US regions",
                "notes": "Always free.",
            },
            {
                "service": "Firestore",
                "free_limit": "1GB storage + 50K reads + 20K writes/day",
                "notes": "Always free.",
            },
            {
                "service": "BigQuery",
                "free_limit": "1TB queries/month + 10GB storage",
                "notes": "Always free.",
            },
        ],
    },
    "azure": {
        "provider": "Azure",
        "always_free": False,
        "highlight": "$200 credit for 30 days + 12-month free services",
        "services": [
            {
                "service": "Virtual Machines",
                "free_limit": "750 hours B1s (12 months)",
                "notes": "Linux or Windows. 1 vCPU, 1GB RAM.",
            },
            {
                "service": "Azure Functions",
                "free_limit": "1M requests/month",
                "notes": "Always free.",
            },
            {
                "service": "Cosmos DB",
                "free_limit": "1000 RU/s + 25GB storage",
                "notes": "Always free.",
            },
            {
                "service": "Azure SQL",
                "free_limit": "100,000 vCore seconds/month",
                "notes": "Always free (serverless).",
            },
            {
                "service": "Blob Storage",
                "free_limit": "5GB LRS (12 months)",
                "notes": "12-month free tier.",
            },
        ],
    },
    "cloudflare": {
        "provider": "Cloudflare",
        "always_free": True,
        "highlight": "Extremely generous free tier for web infrastructure",
        "services": [
            {
                "service": "Workers",
                "free_limit": "100,000 requests/day",
                "notes": "Always free. Edge compute in 300+ locations.",
            },
            {
                "service": "Pages",
                "free_limit": "Unlimited static sites, 500 builds/month",
                "notes": "Always free. Global CDN included.",
            },
            {
                "service": "R2 (Object Storage)",
                "free_limit": "10GB storage + 1M class A + 10M class B operations/month",
                "notes": "Always free. No egress fees ever.",
            },
            {
                "service": "D1 (SQLite Database)",
                "free_limit": "5GB storage + 5M rows read + 100K rows written/day",
                "notes": "Always free.",
            },
            {
                "service": "KV (Key-Value Store)",
                "free_limit": "100K reads + 1K writes/day",
                "notes": "Always free.",
            },
            {
                "service": "CDN/DNS/SSL",
                "free_limit": "Unlimited bandwidth, DNS, SSL",
                "notes": "Always free. Core Cloudflare services.",
            },
        ],
    },
    "vercel": {
        "provider": "Vercel",
        "always_free": True,
        "highlight": "Best for Next.js and frontend frameworks",
        "services": [
            {
                "service": "Hosting",
                "free_limit": "100GB bandwidth/month",
                "notes": "Always free for hobby projects. Global CDN.",
            },
            {
                "service": "Serverless Functions",
                "free_limit": "100GB-hours/month",
                "notes": "Always free. Node.js, Python, Go, Ruby.",
            },
            {
                "service": "Edge Functions",
                "free_limit": "500K invocations/month",
                "notes": "Always free.",
            },
            {
                "service": "Vercel Postgres",
                "free_limit": "256MB storage",
                "notes": "Always free on hobby plan.",
            },
        ],
    },
    "netlify": {
        "provider": "Netlify",
        "always_free": True,
        "highlight": "Great for static sites and JAMstack",
        "services": [
            {
                "service": "Hosting",
                "free_limit": "100GB bandwidth/month",
                "notes": "Always free. Global CDN.",
            },
            {
                "service": "Serverless Functions",
                "free_limit": "125K invocations + 100 hours/month",
                "notes": "Always free.",
            },
            {
                "service": "Forms",
                "free_limit": "100 submissions/month",
                "notes": "Always free.",
            },
        ],
    },
    "railway": {
        "provider": "Railway",
        "always_free": True,
        "highlight": "Developer-friendly PaaS with trial credits",
        "services": [
            {
                "service": "Trial Plan",
                "free_limit": "$5 credit/month (no credit card required)",
                "notes": "Enough for small apps. 512MB RAM, shared CPU.",
            },
        ],
    },
    "render": {
        "provider": "Render",
        "always_free": True,
        "highlight": "Free static sites and web services",
        "services": [
            {
                "service": "Static Sites",
                "free_limit": "Unlimited static sites, 100GB bandwidth/month",
                "notes": "Always free.",
            },
            {
                "service": "Web Services",
                "free_limit": "750 hours/month (spins down after inactivity)",
                "notes": "Free tier with cold starts.",
            },
            {
                "service": "PostgreSQL",
                "free_limit": "256MB storage (90-day expiry)",
                "notes": "Free but expires after 90 days.",
            },
        ],
    },
    "flyio": {
        "provider": "Fly.io",
        "always_free": True,
        "highlight": "Free tier for small apps with global deployment",
        "services": [
            {
                "service": "Machines",
                "free_limit": "3 shared-cpu-1x VMs with 256MB RAM",
                "notes": "Always free. Deploy globally.",
            },
            {
                "service": "Volumes",
                "free_limit": "3GB persistent storage",
                "notes": "Always free.",
            },
            {
                "service": "Bandwidth",
                "free_limit": "160GB outbound/month",
                "notes": "Always free. Generous bandwidth.",
            },
        ],
    },
}


def get_all_free_tiers() -> dict:
    return FREE_TIER_CATALOG


def get_free_tier(provider_slug: str) -> dict | None:
    return FREE_TIER_CATALOG.get(provider_slug)


def get_always_free_providers() -> list[str]:
    return [
        slug for slug, data in FREE_TIER_CATALOG.items()
        if data.get("always_free")
    ]


def get_best_free_tier_for(service_type: str) -> list[dict]:
    """Find the best free tier for a given service type (e.g., 'compute', 'database', 'hosting')."""
    results = []
    for slug, data in FREE_TIER_CATALOG.items():
        for service in data["services"]:
            if service_type.lower() in service["service"].lower():
                results.append({
                    "provider": data["provider"],
                    "service": service["service"],
                    "free_limit": service["free_limit"],
                    "always_free": data["always_free"],
                    "notes": service.get("notes", ""),
                })
    return results
