"""Common scaling patterns and their characteristics."""

from __future__ import annotations

SCALING_PATTERNS = {
    "vertical_scaling": {
        "name": "Vertical Scaling (Scale Up)",
        "description": "Increase resources of a single server (more CPU, RAM, storage)",
        "when_to_use": [
            "Single-threaded applications",
            "Database servers (easiest first step)",
            "When you're below 50% utilization on current instance",
            "Quick fix for immediate capacity needs",
        ],
        "limits": "Physical hardware limits. Maximum ~448 vCPUs / 24TB RAM on cloud",
        "cost_impact": "Linear — 2x resources ≈ 2x cost",
        "providers_best_at": ["Hetzner (cheapest large VPS)", "AWS (widest range)", "OVH (dedicated servers)"],
    },
    "horizontal_scaling": {
        "name": "Horizontal Scaling (Scale Out)",
        "description": "Add more instances behind a load balancer",
        "when_to_use": [
            "Stateless web apps and APIs",
            "When vertical scaling hits limits",
            "When you need high availability",
            "Traffic exceeds single-instance capacity",
        ],
        "requirements": [
            "Application must be stateless (or use external session store)",
            "Load balancer (HAProxy, Nginx, cloud LB)",
            "Shared storage for uploads (S3/R2)",
            "External session store (Redis)",
        ],
        "cost_impact": "Near-linear, plus load balancer cost",
        "providers_best_at": ["AWS (Auto Scaling Groups)", "GCP (Managed Instance Groups)", "Fly.io (easy multi-region)"],
    },
    "database_scaling": {
        "name": "Database Scaling",
        "description": "Scale database capacity for read/write throughput",
        "strategies": [
            {
                "name": "Connection Pooling",
                "description": "PgBouncer or similar — reduces DB connection overhead",
                "when": "First optimization, always use in production",
                "cost": "Free (self-hosted)",
            },
            {
                "name": "Read Replicas",
                "description": "Add read-only copies for read-heavy workloads",
                "when": "Read:write ratio > 10:1, query latency increasing",
                "cost": "~same as primary instance",
            },
            {
                "name": "Caching Layer",
                "description": "Redis/Memcached for hot data",
                "when": "Repeated queries for same data, session storage",
                "cost": "$5-50/mo depending on size",
            },
            {
                "name": "Vertical Scale",
                "description": "Bigger database instance",
                "when": "Write-heavy workloads, complex queries",
                "cost": "Linear increase",
            },
            {
                "name": "Sharding",
                "description": "Split data across multiple database instances",
                "when": "Single database can't handle the load (rare, usually >100K QPS)",
                "cost": "2x+ due to complexity",
            },
        ],
    },
    "caching_strategy": {
        "name": "Caching Strategy",
        "description": "Add caching layers to reduce load on backend and database",
        "layers": [
            {
                "name": "CDN / Edge Cache",
                "what": "Cache static assets and API responses at the edge",
                "when": "Always — use Cloudflare free tier from day one",
                "cost": "$0 (Cloudflare free)",
            },
            {
                "name": "Application Cache (Redis)",
                "what": "Cache database query results, sessions, computed data",
                "when": "> 1K DAU or when DB queries repeat",
                "cost": "$0 (on same VPS) to $15/mo (managed)",
            },
            {
                "name": "Database Query Cache",
                "what": "Built-in database caching (PostgreSQL shared_buffers)",
                "when": "Always configure properly",
                "cost": "$0 (tuning)",
            },
            {
                "name": "Full-page Cache",
                "what": "Cache entire rendered pages (Varnish, Nginx)",
                "when": "Content-heavy sites with low personalization",
                "cost": "$0 (self-hosted)",
            },
        ],
    },
    "auto_scaling": {
        "name": "Auto-Scaling",
        "description": "Automatically adjust capacity based on demand",
        "options": [
            {
                "type": "Serverless Auto-Scale",
                "description": "Functions/containers scale to zero and up automatically",
                "providers": "AWS Lambda, Cloudflare Workers, GCP Cloud Run, Vercel",
                "best_for": "Variable traffic, cost optimization at low-medium scale",
            },
            {
                "type": "Container Auto-Scale",
                "description": "Auto-scale container instances based on CPU/memory/custom metrics",
                "providers": "AWS ECS, GCP Cloud Run, Fly.io, K8s HPA",
                "best_for": "Predictable workloads that need consistent performance",
            },
            {
                "type": "VM Auto-Scale",
                "description": "Auto-scale VMs based on metrics",
                "providers": "AWS ASG, GCP MIG, Azure VMSS",
                "best_for": "Legacy apps, stateful workloads",
            },
        ],
    },
    "multi_region": {
        "name": "Multi-Region Deployment",
        "description": "Deploy across multiple geographic regions for latency and redundancy",
        "when_to_use": [
            "Global user base needing <100ms latency",
            "Compliance requirements (data residency)",
            "High availability (survive region outages)",
            "Usually only needed at >50K DAU or enterprise",
        ],
        "approaches": [
            {
                "name": "CDN + Single Region",
                "description": "Keep backend in one region, CDN handles global delivery",
                "cost_overhead": "~$0 (Cloudflare free)",
                "latency": "Good for static, higher for dynamic API calls",
            },
            {
                "name": "Edge + Single Database",
                "description": "Edge functions for API with single database region",
                "cost_overhead": "Low",
                "latency": "Good — compute at edge, DB latency for writes",
            },
            {
                "name": "Full Multi-Region",
                "description": "App and database in multiple regions with replication",
                "cost_overhead": "2-3x per additional region",
                "latency": "Best — local everything",
            },
        ],
        "providers_best_at": [
            "Fly.io (easiest multi-region)",
            "Cloudflare Workers (edge everywhere, free)",
            "AWS (most regions)",
        ],
    },
}


def get_pattern(name: str) -> dict | None:
    return SCALING_PATTERNS.get(name)


def get_all_patterns() -> dict:
    return SCALING_PATTERNS
