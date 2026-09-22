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
    from ...models.error import Error
    from ...models.error_detail_v3 import ErrorDetailV3
    from ...models.suggest_max_cpc_request import SuggestMaxCpcRequest
    from ...models.suggest_max_cpc_response import SuggestMaxCpcResponse

class Suggest_max_cpcRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /ad_campaign/suggest_max_cpc
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Suggest_max_cpcRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/ad_campaign/suggest_max_cpc", path_parameters)
    
    async def post(self,body: SuggestMaxCpcRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[SuggestMaxCpcResponse]:
        """
        <span class="tablenote"><b>Note:</b> This method is only supported for smart targeting priority strategy campaigns. Sellers can use the <a href="/api-docs/sell/account/resources/advertising_eligibility/methods/getAdvertisingEligibility " target="_blank ">getAdvertisingEligibility</a> method of the Account API v1 to determine if they are eligible for a priority strategy campaign.</span><br />This method allows sellers to retrieve the suggested maximum cost-per-click value for a smart targeting campaign. This value is required when creating a smart targeting campaign and indicates the maximum amount for which the eBay suggested bid can be adjusted.
        param body: This type defines the fields used in the <b>suggestMaxCpc</b> request.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[SuggestMaxCpcResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ...models.error import Error
        from ...models.error_detail_v3 import ErrorDetailV3

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ErrorDetailV3,
            "404": Error,
            "409": ErrorDetailV3,
            "500": ErrorDetailV3,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ...models.suggest_max_cpc_response import SuggestMaxCpcResponse

        return await self.request_adapter.send_async(request_info, SuggestMaxCpcResponse, error_mapping)
    
    def to_post_request_information(self,body: SuggestMaxCpcRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        <span class="tablenote"><b>Note:</b> This method is only supported for smart targeting priority strategy campaigns. Sellers can use the <a href="/api-docs/sell/account/resources/advertising_eligibility/methods/getAdvertisingEligibility " target="_blank ">getAdvertisingEligibility</a> method of the Account API v1 to determine if they are eligible for a priority strategy campaign.</span><br />This method allows sellers to retrieve the suggested maximum cost-per-click value for a smart targeting campaign. This value is required when creating a smart targeting campaign and indicates the maximum amount for which the eBay suggested bid can be adjusted.
        param body: This type defines the fields used in the <b>suggestMaxCpc</b> request.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> Suggest_max_cpcRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Suggest_max_cpcRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Suggest_max_cpcRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Suggest_max_cpcRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

