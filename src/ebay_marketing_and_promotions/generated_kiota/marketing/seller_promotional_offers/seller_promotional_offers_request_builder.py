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
    from ..models.error import Error
    from ..models.seller_promotional_offers_response import SellerPromotionalOffersResponse
    from .activate_promotion.activate_promotion_request_builder import Activate_promotionRequestBuilder

class Seller_promotional_offersRequestBuilder(BaseRequestBuilder):
    """
    Seller promotional offers
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Seller_promotional_offersRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/seller_promotional_offers", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[SellerPromotionalOffersResponse]:
        """
        <div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> When implementing the eBay Promotions API, partners are required to surface links to eBay's promotion terms and conditions for sellers before allowing sellers to activate the promotions. The link should remain surfaced once the promotion has been activated. eBay will provide the relevant promotion link(s) and instructions. Additionally, Partners are required to ask sellers to take action to activate a promotion themselves.</p></div><br>This method can be used to retrieve a list of promotional offers available to the seller on a specified marketplace.<br><br>If a returned promotional offer is in <code>REQUIRES_ACTIVATION</code> state, the returned <b>promotionHash</b> and <b>promotionId</b> values can be used with the <a href="/api-docs/marketing-private/sell/marketing/resources/seller_promotional_offers/methods/activatePromotion" target="_blank ">activatePromotion</a> method to activate the promotion on the seller's account.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[SellerPromotionalOffersResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ..models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.seller_promotional_offers_response import SellerPromotionalOffersResponse

        return await self.request_adapter.send_async(request_info, SellerPromotionalOffersResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        <div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> When implementing the eBay Promotions API, partners are required to surface links to eBay's promotion terms and conditions for sellers before allowing sellers to activate the promotions. The link should remain surfaced once the promotion has been activated. eBay will provide the relevant promotion link(s) and instructions. Additionally, Partners are required to ask sellers to take action to activate a promotion themselves.</p></div><br>This method can be used to retrieve a list of promotional offers available to the seller on a specified marketplace.<br><br>If a returned promotional offer is in <code>REQUIRES_ACTIVATION</code> state, the returned <b>promotionHash</b> and <b>promotionId</b> values can be used with the <a href="/api-docs/marketing-private/sell/marketing/resources/seller_promotional_offers/methods/activatePromotion" target="_blank ">activatePromotion</a> method to activate the promotion on the seller's account.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> Seller_promotional_offersRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Seller_promotional_offersRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Seller_promotional_offersRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def activate_promotion(self) -> Activate_promotionRequestBuilder:
        """
        Activate a seller promotion
        """
        from .activate_promotion.activate_promotion_request_builder import Activate_promotionRequestBuilder

        return Activate_promotionRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class Seller_promotional_offersRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

