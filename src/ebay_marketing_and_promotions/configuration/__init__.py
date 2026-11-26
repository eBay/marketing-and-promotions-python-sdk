"""Configuration package."""

from __future__ import annotations

from .kiota_auth_provider import KiotaAuthProvider
from .marketing_and_promotions_configuration import (
    DEFAULT_ALLOWED_HOSTS,
    LOOPBACK_HOSTS,
    MarketingAndPromotionsConfiguration,
)
from .request_options import RequestOptions
from .token_context import TokenContext

__all__ = [
    "DEFAULT_ALLOWED_HOSTS",
    "KiotaAuthProvider",
    "LOOPBACK_HOSTS",
    "MarketingAndPromotionsConfiguration",
    "RequestOptions",
    "TokenContext",
]
