"""Pricing fetcher that orchestrates API calls and Perplexity fallback."""

from __future__ import annotations

import json
from typing import Optional

from .cache import PricingCache
from .perplexity import PerplexityClient


class PricingFetcher:
    """Fetches pricing data using provider APIs with Perplexity as fallback."""

    def __init__(
        self,
        perplexity: Optional[PerplexityClient] = None,
        cache: Optional[PricingCache] = None,
    ):
        self.perplexity = perplexity or PerplexityClient()
        self.cache = cache or PricingCache()

    async def close(self) -> None:
        await self.perplexity.close()
        await self.cache.close()

    async def get_pricing(
        self,
        provider: str,
        service: str,
        region: str = "us-east-1",
        force_refresh: bool = False,
    ) -> dict:
        """Get pricing for a provider/service, using cache then Perplexity."""
        cache_id = f"{provider}:{service}:{region}"

        if not force_refresh:
            cached = await self.cache.get("pricing", cache_id)
            if cached:
                return cached

        # Fetch via Perplexity
        raw_response = await self.perplexity.search_pricing(provider, service, region)
        result = {
            "provider": provider,
            "service": service,
            "region": region,
            "raw_data": raw_response,
            "source": "perplexity",
        }

        await self.cache.set("pricing", cache_id, result, ttl_hours=24)
        return result

    async def compare_pricing(
        self,
        service_type: str,
        providers: list[str],
        requirements: str = "",
        force_refresh: bool = False,
    ) -> dict:
        """Compare pricing across providers."""
        cache_id = f"compare:{service_type}:{','.join(sorted(providers))}:{requirements}"

        if not force_refresh:
            cached = await self.cache.get("comparison", cache_id)
            if cached:
                return cached

        raw_response = await self.perplexity.compare_providers(
            service_type, providers, requirements
        )
        result = {
            "service_type": service_type,
            "providers": providers,
            "requirements": requirements,
            "raw_data": raw_response,
            "source": "perplexity",
        }

        await self.cache.set("comparison", cache_id, result, ttl_hours=24)
        return result

    async def get_free_tiers(
        self, provider: Optional[str] = None, force_refresh: bool = False
    ) -> dict:
        """Get free tier info, optionally filtered by provider."""
        cache_id = f"free_tiers:{provider or 'all'}"

        if not force_refresh:
            cached = await self.cache.get("free_tiers", cache_id)
            if cached:
                return cached

        raw_response = await self.perplexity.search_free_tiers(provider)
        result = {
            "provider": provider or "all",
            "raw_data": raw_response,
            "source": "perplexity",
        }

        await self.cache.set("free_tiers", cache_id, result, ttl_hours=168)  # 7 days
        return result

    async def get_gpu_pricing(
        self, gpu_type: str = "", force_refresh: bool = False
    ) -> dict:
        """Get GPU pricing across providers."""
        cache_id = f"gpu:{gpu_type or 'all'}"

        if not force_refresh:
            cached = await self.cache.get("gpu_pricing", cache_id)
            if cached:
                return cached

        raw_response = await self.perplexity.search_gpu_pricing(gpu_type)
        result = {
            "gpu_type": gpu_type or "all",
            "raw_data": raw_response,
            "source": "perplexity",
        }

        await self.cache.set("gpu_pricing", cache_id, result, ttl_hours=24)
        return result

    async def research(self, query: str, context: str = "") -> str:
        """General research query via Perplexity."""
        cache_id = f"research:{query[:100]}"

        cached = await self.cache.get("research", cache_id)
        if cached:
            return cached.get("raw_data", "")

        raw_response = await self.perplexity.research(query, context)
        await self.cache.set(
            "research", cache_id, {"raw_data": raw_response}, ttl_hours=12
        )
        return raw_response
