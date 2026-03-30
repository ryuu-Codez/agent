"""Provider registry — auto-discovers and manages cloud providers."""

from __future__ import annotations

from typing import Optional

from .base import CloudProvider


class ProviderRegistry:
    """Registry for all cloud provider modules."""

    def __init__(self) -> None:
        self._providers: dict[str, CloudProvider] = {}

    def register(self, provider: CloudProvider) -> None:
        self._providers[provider.slug] = provider

    def get(self, slug: str) -> Optional[CloudProvider]:
        return self._providers.get(slug)

    def list_all(self) -> list[CloudProvider]:
        return list(self._providers.values())

    def list_slugs(self) -> list[str]:
        return list(self._providers.keys())

    def get_summaries(self) -> list[dict]:
        return [p.get_summary() for p in self._providers.values()]

    def filter_by_gpu(self) -> list[CloudProvider]:
        return [p for p in self._providers.values() if p.supports_gpu]

    def filter_by_free_tier(self) -> list[CloudProvider]:
        return [p for p in self._providers.values() if p.has_free_tier]


def create_default_registry() -> ProviderRegistry:
    """Create a registry with all built-in providers."""
    from .aws import AWSProvider
    from .gcp import GCPProvider
    from .azure import AzureProvider
    from .digitalocean import DigitalOceanProvider
    from .hetzner import HetznerProvider
    from .vultr import VultrProvider
    from .linode import LinodeProvider
    from .ovh import OVHProvider
    from .oracle import OracleProvider
    from .flyio import FlyioProvider
    from .railway import RailwayProvider
    from .render import RenderProvider
    from .vercel import VercelProvider
    from .netlify import NetlifyProvider
    from .cloudflare import CloudflareProvider
    from .runpod import RunPodProvider
    from .lambda_labs import LambdaLabsProvider

    registry = ProviderRegistry()
    for provider_cls in [
        AWSProvider, GCPProvider, AzureProvider,
        DigitalOceanProvider, HetznerProvider, VultrProvider,
        LinodeProvider, OVHProvider, OracleProvider,
        FlyioProvider, RailwayProvider, RenderProvider,
        VercelProvider, NetlifyProvider, CloudflareProvider,
        RunPodProvider, LambdaLabsProvider,
    ]:
        registry.register(provider_cls())

    return registry
