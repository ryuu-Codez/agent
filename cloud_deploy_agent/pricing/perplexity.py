"""Perplexity API client for real-time pricing and documentation research."""

from __future__ import annotations

import json
import os
from typing import Optional

import httpx


class PerplexityClient:
    """Calls Perplexity API to research real-time cloud pricing and docs."""

    API_URL = "https://api.perplexity.ai/chat/completions"

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("PERPLEXITY_API_KEY", "")
        self._client: Optional[httpx.AsyncClient] = None

    async def _get_client(self) -> httpx.AsyncClient:
        if self._client is None or self._client.is_closed:
            self._client = httpx.AsyncClient(timeout=30.0)
        return self._client

    async def close(self) -> None:
        if self._client and not self._client.is_closed:
            await self._client.aclose()

    async def research(self, query: str, context: str = "") -> str:
        """Send a research query to Perplexity and return the response text."""
        if not self.api_key:
            return f"[Perplexity API key not configured. Query: {query}]"

        system_prompt = (
            "You are a cloud infrastructure pricing researcher. "
            "Provide accurate, current pricing data with specific numbers. "
            "Always include the date of the pricing information if available. "
            "Format prices in USD per month unless otherwise specified."
        )
        if context:
            system_prompt += f"\n\nAdditional context: {context}"

        client = await self._get_client()
        try:
            response = await client.post(
                self.API_URL,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": "sonar",
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": query},
                    ],
                    "max_tokens": 2048,
                    "temperature": 0.1,
                },
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
        except httpx.HTTPError as e:
            return f"[Perplexity API error: {e}]"

    async def search_pricing(
        self, provider: str, service: str, region: str = "us-east-1"
    ) -> str:
        """Search for specific cloud service pricing."""
        query = (
            f"What is the current pricing for {provider} {service} in {region}? "
            "Include monthly cost, hourly cost if applicable, and any free tier details. "
            "Provide specific instance types and their prices."
        )
        return await self.research(query)

    async def search_provider_docs(self, provider: str, topic: str) -> str:
        """Search for provider documentation on a specific topic."""
        query = (
            f"What are the current {provider} offerings for {topic}? "
            "Include pricing, features, limits, and free tier if available."
        )
        return await self.research(query)

    async def compare_providers(
        self, service_type: str, providers: list[str], requirements: str = ""
    ) -> str:
        """Compare pricing across multiple providers for a service type."""
        provider_list = ", ".join(providers)
        query = (
            f"Compare current pricing for {service_type} across {provider_list}. "
            f"Requirements: {requirements}. "
            "Provide a side-by-side comparison with monthly costs, features, and limits. "
            "Include free tier options."
        )
        return await self.research(query)

    async def search_free_tiers(self, provider: Optional[str] = None) -> str:
        """Search for free tier offerings."""
        if provider:
            query = (
                f"What free tier offerings does {provider} currently have? "
                "List all always-free services with their limits."
            )
        else:
            query = (
                "What are the best free tier offerings across all major cloud providers "
                "(AWS, GCP, Azure, Oracle Cloud, DigitalOcean, Hetzner, Cloudflare, "
                "Vercel, Netlify, Railway, Render, Fly.io)? "
                "Focus on always-free tiers and their limits."
            )
        return await self.research(query)

    async def search_gpu_pricing(self, gpu_type: str = "") -> str:
        """Search for GPU instance/server pricing across providers."""
        query = (
            f"What are the current GPU cloud pricing options{f' for {gpu_type}' if gpu_type else ''}? "
            "Compare AWS, GCP, Azure, RunPod, Lambda Labs, and other GPU cloud providers. "
            "Include hourly and monthly costs, GPU memory, and availability."
        )
        return await self.research(query)
