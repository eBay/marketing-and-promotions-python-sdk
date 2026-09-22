"""eBay Marketing and Promotions SDK for Python."""

from __future__ import annotations

from .client import MarketingAndPromotionsClient
from .clients.rest import MarketingClient, RecommendationClient
from .configuration import (
    KiotaAuthProvider,
    MarketingAndPromotionsConfiguration,
    RequestOptions,
    TokenContext,
)
from .exceptions import MarketingAndPromotionsException

__all__ = [
    "MarketingAndPromotionsClient",
    "MarketingAndPromotionsConfiguration",
    "TokenContext",
    "RequestOptions",
    "KiotaAuthProvider",
    "MarketingClient",
    "RecommendationClient",
    "MarketingAndPromotionsException",
]
