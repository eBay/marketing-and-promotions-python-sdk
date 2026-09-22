"""REST clients package."""

from __future__ import annotations

from .marketing_client import MarketingClient
from .recommendation_client import RecommendationClient

__all__ = [
    "MarketingClient",
    "RecommendationClient",
]
