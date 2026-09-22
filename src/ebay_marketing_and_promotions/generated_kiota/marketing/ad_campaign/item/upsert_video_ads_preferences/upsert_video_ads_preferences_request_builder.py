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

from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ....models.error_detail_v3 import ErrorDetailV3
    from ....models.upsert_video_ads_preferences_request import UpsertVideoAdsPreferencesRequest
    from ....models.upsert_video_ads_preferences_response import UpsertVideoAdsPreferencesResponse

class Upsert_video_ads_preferencesRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /ad_campaign/{campaign_id}/upsert_video_ads_preferences
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Upsert_video_ads_preferencesRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/ad_campaign/{campaign_id}/upsert_video_ads_preferences", path_parameters)
    
    async def put(self,body: UpsertVideoAdsPreferencesRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[UpsertVideoAdsPreferencesResponse]:
        """
        Call this method to create or update video ads preferences for a single listing in an ad campaign. This operation accepts one <b>listingId</b> and one <b>videoAdsPreferences</b> object and updates the seller's video ads preference for a single listing. A video ad is served only when the video is available and approved. If the video is unavailable or not approved, the ad may fall back to the static listing image.<br><br>Use <b>upsertVideoAdsPreferences</b> when your application is handling one listing at a time and you want a simple way to enable or disable video ads for that listing. Setting <b>videoAdsEnabled</b> to <code>true</code> enables video ads for any ads associated with the specified listing ID within the campaign, while <code>false</code> opts any ads associated with that listing ID within the campaign out of video ads. <p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Use this operation only for listings in Promoted Listings priority campaigns that use the Cost Per Click (CPC) funding model and already have a video attached to the listing. Video ads preferences are managed at the campaign level, not the ad group level. When a listing ID is opted into video ads for a given campaign, all ads associated with that listing ID within the campaign are opted into video ads.</span></span></p><p>To confirm the updated state, retrieve the affected ad or ads with the <b>fieldgroups</b> query parameter set to <code>VIDEO</code> so <b>videoAdsPreferences</b> is included in the response.</p>
        param body: This request type defines the video ads preference create or update settings for a single listing in a campaign that uses the CPC funding model. It is used both for each listing item in the <b>bulkUpsertVideoAdsPreferences</b> request and as the request body for <b>upsertVideoAdsPreferences</b>.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[UpsertVideoAdsPreferencesResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_put_request_information(
            body, request_configuration
        )
        from ....models.error_detail_v3 import ErrorDetailV3

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ErrorDetailV3,
            "404": ErrorDetailV3,
            "409": ErrorDetailV3,
            "500": ErrorDetailV3,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ....models.upsert_video_ads_preferences_response import UpsertVideoAdsPreferencesResponse

        return await self.request_adapter.send_async(request_info, UpsertVideoAdsPreferencesResponse, error_mapping)
    
    def to_put_request_information(self,body: UpsertVideoAdsPreferencesRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Call this method to create or update video ads preferences for a single listing in an ad campaign. This operation accepts one <b>listingId</b> and one <b>videoAdsPreferences</b> object and updates the seller's video ads preference for a single listing. A video ad is served only when the video is available and approved. If the video is unavailable or not approved, the ad may fall back to the static listing image.<br><br>Use <b>upsertVideoAdsPreferences</b> when your application is handling one listing at a time and you want a simple way to enable or disable video ads for that listing. Setting <b>videoAdsEnabled</b> to <code>true</code> enables video ads for any ads associated with the specified listing ID within the campaign, while <code>false</code> opts any ads associated with that listing ID within the campaign out of video ads. <p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Use this operation only for listings in Promoted Listings priority campaigns that use the Cost Per Click (CPC) funding model and already have a video attached to the listing. Video ads preferences are managed at the campaign level, not the ad group level. When a listing ID is opted into video ads for a given campaign, all ads associated with that listing ID within the campaign are opted into video ads.</span></span></p><p>To confirm the updated state, retrieve the affected ad or ads with the <b>fieldgroups</b> query parameter set to <code>VIDEO</code> so <b>videoAdsPreferences</b> is included in the response.</p>
        param body: This request type defines the video ads preference create or update settings for a single listing in a campaign that uses the CPC funding model. It is used both for each listing item in the <b>bulkUpsertVideoAdsPreferences</b> request and as the request body for <b>upsertVideoAdsPreferences</b>.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.PUT, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> Upsert_video_ads_preferencesRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Upsert_video_ads_preferencesRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Upsert_video_ads_preferencesRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Upsert_video_ads_preferencesRequestBuilderPutRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

