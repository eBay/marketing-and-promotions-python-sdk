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
"""Typed Recommendation REST wrapper.

One method per operationId, delegating to the generated Kiota
`RecommendationApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.marketing_and_promotions_configuration import (
    MarketingAndPromotionsConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...generated_kiota.recommendation.find.find_request_builder import (
    FindRequestBuilder,
)
from ...generated_kiota.recommendation.recommendation_api_client import (
    RecommendationApiClient,
)
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.recommendation.models.find_listing_recommendation_request import (
        FindListingRecommendationRequest,
    )

class RecommendationClient(KiotaRestClient):
    def __init__(self, kiota: RecommendationApiClient, config: MarketingAndPromotionsConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def find_listing_recommendations(
        self,
        body: "FindListingRecommendationRequest",
        *,
        filter: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        query_parameters = FindRequestBuilder.FindRequestBuilderPostQueryParameters(filter=filter, limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters, extra_headers=extra_headers)
        await self._run(
            access_token,
            lambda: self._kiota.find.post(body, request_configuration=config),
        )
        return None

