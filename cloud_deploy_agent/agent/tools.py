"""Tool definitions for the Claude-powered agent loop."""

from __future__ import annotations

from typing import Any

# Tool definitions in Anthropic API format for Claude's tool_use feature
AGENT_TOOLS: list[dict[str, Any]] = [
    {
        "name": "search_pricing",
        "description": (
            "Search for real-time pricing of a specific cloud provider's service. "
            "Returns current pricing data including monthly costs, hourly costs, "
            "instance types, and free tier details."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "provider": {
                    "type": "string",
                    "description": "Cloud provider name (e.g., 'AWS', 'Hetzner', 'DigitalOcean')",
                },
                "service": {
                    "type": "string",
                    "description": "Service to price (e.g., 'EC2 t3.medium', 'Cloud SQL PostgreSQL', 'CX22 VPS')",
                },
                "region": {
                    "type": "string",
                    "description": "Region for pricing (e.g., 'us-east-1', 'eu-central-1'). Defaults to us-east-1.",
                    "default": "us-east-1",
                },
            },
            "required": ["provider", "service"],
        },
    },
    {
        "name": "compare_providers",
        "description": (
            "Compare pricing across multiple cloud providers for the same type of service. "
            "Returns a side-by-side comparison with costs, features, and limits."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "service_type": {
                    "type": "string",
                    "description": "Type of service to compare (e.g., 'VPS with 2 vCPUs and 4GB RAM', 'managed PostgreSQL', 'serverless functions')",
                },
                "providers": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of providers to compare (e.g., ['AWS', 'Hetzner', 'DigitalOcean'])",
                },
                "requirements": {
                    "type": "string",
                    "description": "Specific requirements for the comparison (e.g., '2 vCPUs, 4GB RAM, 50GB SSD')",
                    "default": "",
                },
            },
            "required": ["service_type", "providers"],
        },
    },
    {
        "name": "get_provider_info",
        "description": (
            "Get detailed information about a specific cloud provider including "
            "available services, regions, pricing tiers, and features."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "provider": {
                    "type": "string",
                    "description": "Cloud provider name",
                },
                "topic": {
                    "type": "string",
                    "description": "Specific topic to research (e.g., 'GPU instances', 'managed databases', 'free tier')",
                },
            },
            "required": ["provider", "topic"],
        },
    },
    {
        "name": "get_free_tiers",
        "description": (
            "Get free tier offerings from cloud providers. Can search all providers "
            "or focus on a specific one. Returns always-free services with their limits."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "provider": {
                    "type": "string",
                    "description": "Specific provider to check (optional — omit for all providers)",
                    "default": "",
                },
            },
            "required": [],
        },
    },
    {
        "name": "search_gpu_pricing",
        "description": (
            "Search for GPU cloud pricing across providers. Compares AWS, GCP, Azure, "
            "RunPod, Lambda Labs, and others for GPU instances."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "gpu_type": {
                    "type": "string",
                    "description": "Specific GPU type (e.g., 'A100', 'H100', 'T4', 'RTX 4090'). Leave empty for all.",
                    "default": "",
                },
            },
            "required": [],
        },
    },
    {
        "name": "research_topic",
        "description": (
            "Research any cloud infrastructure topic in real-time. Use this for "
            "questions about best practices, architecture patterns, scaling strategies, "
            "or any topic not covered by other tools."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The research question or topic",
                },
                "context": {
                    "type": "string",
                    "description": "Additional context to help focus the research",
                    "default": "",
                },
            },
            "required": ["query"],
        },
    },
    {
        "name": "get_provider_list",
        "description": (
            "Get a summary of all supported cloud providers with their cheapest options, "
            "free tier status, and key features. Useful for overview comparisons."
        ),
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
]
