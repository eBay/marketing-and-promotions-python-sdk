# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Main facade for the Marketing and Promotions SDK."""

from __future__ import annotations

import os
from typing import TypeVar

import httpx
from kiota_abstractions.authentication.base_bearer_token_authentication_provider import (
    BaseBearerTokenAuthenticationProvider,
)
from kiota_http.httpx_request_adapter import HttpxRequestAdapter

from .clients.rest.marketing_client import MarketingClient
from .clients.rest.recommendation_client import RecommendationClient
from .configuration.kiota_auth_provider import KiotaAuthProvider
from .configuration.marketing_and_promotions_configuration import (
    MarketingAndPromotionsConfiguration,
)
from .generated_kiota.marketing.marketing_api_client import MarketingApiClient
from .generated_kiota.recommendation.recommendation_api_client import (
    RecommendationApiClient,
)

T = TypeVar("T", MarketingApiClient, RecommendationApiClient)


class MarketingAndPromotionsClient:
    def __init__(self, config: MarketingAndPromotionsConfiguration | None = None) -> None:
        if config is None:
            config = MarketingAndPromotionsConfiguration()
        self.configuration = config

        verify_tls = os.getenv("EBAY_QA_TLS_VERIFY", "true").lower() != "false"
        self._rest_http_client: httpx.AsyncClient = httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            verify=verify_tls,
        )

        auth = BaseBearerTokenAuthenticationProvider(KiotaAuthProvider(config))
        self.marketing = MarketingClient(
            self._create_kiota_client(MarketingApiClient, auth, config.get_marketing_base_url()), config
        )
        self.recommendation = RecommendationClient(
            self._create_kiota_client(RecommendationApiClient, auth, config.get_recommendation_base_url()), config
        )

    def _create_kiota_client(
        self,
        client_type: type[T],
        auth: BaseBearerTokenAuthenticationProvider,
        base_url: str,
    ) -> T:
        adapter = HttpxRequestAdapter(auth, base_url=base_url, http_client=self._rest_http_client)
        adapter.base_url = base_url
        client = client_type(adapter)
        client.path_parameters["base_url"] = base_url
        return client


    async def aclose(self) -> None:
        await self._rest_http_client.aclose()

    async def close(self) -> None:
        await self.aclose()

