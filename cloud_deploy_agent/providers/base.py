"""Abstract base class for cloud providers."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Optional

from ..agent.models import (
    ComputeOption,
    CostBreakdown,
    DatabaseOption,
    FreeTierInfo,
    GPUOption,
    WorkloadRequirement,
)


class CloudProvider(ABC):
    """Base class for all cloud provider modules."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Provider name (e.g., 'AWS', 'Hetzner')."""
        ...

    @property
    @abstractmethod
    def slug(self) -> str:
        """URL-safe identifier (e.g., 'aws', 'hetzner')."""
        ...

    @property
    @abstractmethod
    def website(self) -> str:
        """Provider website URL."""
        ...

    @property
    def description(self) -> str:
        """Short description of the provider."""
        return ""

    @property
    def supported_regions(self) -> list[str]:
        """List of supported regions."""
        return []

    @property
    def has_free_tier(self) -> bool:
        """Whether the provider offers a free tier."""
        return False

    @property
    def supports_gpu(self) -> bool:
        """Whether the provider offers GPU instances."""
        return False

    @abstractmethod
    def get_compute_options(self) -> list[ComputeOption]:
        """Return known compute options with pricing."""
        ...

    @abstractmethod
    def get_database_options(self) -> list[DatabaseOption]:
        """Return known database options with pricing."""
        ...

    def get_gpu_options(self) -> list[GPUOption]:
        """Return known GPU options with pricing. Override if provider supports GPU."""
        return []

    @abstractmethod
    def get_free_tier(self) -> FreeTierInfo:
        """Return free tier information."""
        ...

    def get_summary(self) -> dict:
        """Return a summary of this provider for the agent."""
        compute = self.get_compute_options()
        cheapest = min(compute, key=lambda x: x.monthly_cost_usd) if compute else None
        return {
            "name": self.name,
            "slug": self.slug,
            "website": self.website,
            "description": self.description,
            "has_free_tier": self.has_free_tier,
            "supports_gpu": self.supports_gpu,
            "regions": self.supported_regions,
            "cheapest_compute": {
                "instance": cheapest.instance_type,
                "vcpus": cheapest.vcpus,
                "ram_gb": cheapest.ram_gb,
                "monthly_usd": cheapest.monthly_cost_usd,
            } if cheapest else None,
            "compute_options_count": len(compute),
            "database_options_count": len(self.get_database_options()),
            "gpu_options_count": len(self.get_gpu_options()),
        }
