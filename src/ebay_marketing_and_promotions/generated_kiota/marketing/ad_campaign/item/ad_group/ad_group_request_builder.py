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
    from ....models.ad_group_paged_collection_response import AdGroupPagedCollectionResponse
    from ....models.create_ad_group_request import CreateAdGroupRequest
    from ....models.error_detail_v3 import ErrorDetailV3
    from .ad_group_post_response import Ad_groupPostResponse
    from .get_ad_group_status_query_parameter_type import GetAd_group_statusQueryParameterType
    from .item.with_ad_group_item_request_builder import WithAd_group_ItemRequestBuilder

class Ad_groupRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /ad_campaign/{campaign_id}/ad_group
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Ad_groupRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/ad_campaign/{campaign_id}/ad_group{?ad_group_status*,limit*,offset*}", path_parameters)
    
    def by_ad_group_id(self,ad_group_id: str) -> WithAd_group_ItemRequestBuilder:
        """
        Gets an item from the ebay_marketing_and_promotions.generated_kiota.marketing.ad_campaign.item.ad_group.item collection
        param ad_group_id: This path parameter specifies the unique identifier of the ad group being retrieved.<br><br> Use the <a href="/develop/api/sell/marketing_api#sell-marketing_api-ad_group-getadgroups">getAdGroups</a> method to retrieve ad group IDs.
        Returns: WithAd_group_ItemRequestBuilder
        """
        if ad_group_id is None:
            raise TypeError("ad_group_id cannot be null.")
        from .item.with_ad_group_item_request_builder import WithAd_group_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["ad_group_id"] = ad_group_id
        return WithAd_group_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[Ad_groupRequestBuilderGetQueryParameters]] = None) -> Optional[AdGroupPagedCollectionResponse]:
        """
        This method retrieves ad groups for the specified campaign.<br /><br />Each campaign can only have <b>one</b> ad group.<br /><br />In the request, supply the <b>campaign_id</b> as the path parameter.<br /><br />Call <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaigns">getCampaigns</a> to retrieve a list of the current campaign IDs for a seller.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[AdGroupPagedCollectionResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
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
        from ....models.ad_group_paged_collection_response import AdGroupPagedCollectionResponse

        return await self.request_adapter.send_async(request_info, AdGroupPagedCollectionResponse, error_mapping)
    
    async def post(self,body: CreateAdGroupRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[Ad_groupPostResponse]:
        """
        This method adds an ad group to an existing priority strategy campaign that uses manual targeting.<br /><br />To create an ad group for a campaign, specify the <b>defaultBid</b> for the ad group in the payload of the request. Then specify the campaign to which the ad group should be associated using the <b>campaign_id</b> path parameter.<br /><br />Each campaign can have one or more associated ad groups.
        param body: This type defines the fields for the <b>createAdGroup</b> request.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[Ad_groupPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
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
        from .ad_group_post_response import Ad_groupPostResponse

        return await self.request_adapter.send_async(request_info, Ad_groupPostResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[Ad_groupRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method retrieves ad groups for the specified campaign.<br /><br />Each campaign can only have <b>one</b> ad group.<br /><br />In the request, supply the <b>campaign_id</b> as the path parameter.<br /><br />Call <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaigns">getCampaigns</a> to retrieve a list of the current campaign IDs for a seller.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: CreateAdGroupRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method adds an ad group to an existing priority strategy campaign that uses manual targeting.<br /><br />To create an ad group for a campaign, specify the <b>defaultBid</b> for the ad group in the payload of the request. Then specify the campaign to which the ad group should be associated using the <b>campaign_id</b> path parameter.<br /><br />Each campaign can have one or more associated ad groups.
        param body: This type defines the fields for the <b>createAdGroup</b> request.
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
    
    def with_url(self,raw_url: str) -> Ad_groupRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Ad_groupRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Ad_groupRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Ad_groupRequestBuilderGetQueryParameters():
        """
        This method retrieves ad groups for the specified campaign.<br /><br />Each campaign can only have <b>one</b> ad group.<br /><br />In the request, supply the <b>campaign_id</b> as the path parameter.<br /><br />Call <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaigns">getCampaigns</a> to retrieve a list of the current campaign IDs for a seller.
        """
        # A comma-separated list of ad group statuses. The results will be filtered to only include the given statuses of the ad group.<br><br> See <a href="/develop/api/sell/marketing_api#sell-marketing_api-ad_group-getadgroups.adgroupstatusenum">AdGroupStatusEnum</a> for supported values.
        ad_group_status: Optional[GetAd_group_statusQueryParameterType] = None

        # The number of results, from the current result set, to be returned in a single page.
        limit: Optional[str] = None

        # The number of results that will be skipped in the result set. This is used with the <b>limit</b> field to control the pagination of the output.<br /><br />For example, if the <b>offset</b> is set to <code>0</code> and the <b>limit</b> is set to <code>10</code>, the method will retrieve items 1 through 10 from the list of items returned. If the <b>offset</b> is set to <code>10</code> and the <b>limit</b> is set to <code>10</code>, the method will retrieve items 11 through 20 from the list of items returned.<br><br><b>Default</b>: <code>0</code>
        offset: Optional[str] = None

    
    @dataclass
    class Ad_groupRequestBuilderGetRequestConfiguration(RequestConfiguration[Ad_groupRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class Ad_groupRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

