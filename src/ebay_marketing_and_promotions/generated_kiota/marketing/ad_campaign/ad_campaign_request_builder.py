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
    from ..models.campaign_paged_collection_response import CampaignPagedCollectionResponse
    from ..models.create_campaign_request import CreateCampaignRequest
    from ..models.error_detail_v3 import ErrorDetailV3
    from ..models.marketplace_id_enum import MarketplaceIdEnum
    from .ad_campaign_post_response import Ad_campaignPostResponse
    from .find_campaign_by_ad_reference.find_campaign_by_ad_reference_request_builder import Find_campaign_by_ad_referenceRequestBuilder
    from .get_campaign_by_name.get_campaign_by_name_request_builder import Get_campaign_by_nameRequestBuilder
    from .get_campaign_status_query_parameter_type import GetCampaign_statusQueryParameterType
    from .get_campaign_targeting_types_query_parameter_type import GetCampaign_targeting_typesQueryParameterType
    from .get_channels_query_parameter_type import GetChannelsQueryParameterType
    from .get_funding_strategy_query_parameter_type import GetFunding_strategyQueryParameterType
    from .item.with_campaign_item_request_builder import WithCampaign_ItemRequestBuilder
    from .suggest_budget.suggest_budget_request_builder import Suggest_budgetRequestBuilder
    from .suggest_max_cpc.suggest_max_cpc_request_builder import Suggest_max_cpcRequestBuilder

class Ad_campaignRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /ad_campaign
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Ad_campaignRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/ad_campaign{?campaign_name*,campaign_status*,campaign_targeting_types*,channels*,end_date_range*,funding_strategy*,limit*,marketplace_id*,offset*,start_date_range*}", path_parameters)
    
    def by_campaign_id(self,campaign_id: str) -> WithCampaign_ItemRequestBuilder:
        """
        Gets an item from the ebay_marketing_and_promotions.generated_kiota.marketing.ad_campaign.item collection
        param campaign_id: This path parameter specifies the unique eBay-assigned identifier of the ad campaign being retrieved.<br><br> Use the <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaigns">getCampaigns</a> method to retrieve campaign IDs.
        Returns: WithCampaign_ItemRequestBuilder
        """
        if campaign_id is None:
            raise TypeError("campaign_id cannot be null.")
        from .item.with_campaign_item_request_builder import WithCampaign_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["campaign_id"] = campaign_id
        return WithCampaign_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[Ad_campaignRequestBuilderGetQueryParameters]] = None) -> Optional[CampaignPagedCollectionResponse]:
        """
        This method retrieves the details for all of the seller's defined campaigns. Request parameters can be used to retrieve a specific campaign, such as the campaign's name, the start and end date, the channel, the status, and the funding model (i.e., Cost Per Sale (CPS) or Cost Per Click (CPC)). <p>You can filter the result set by a campaign name, end date range, start date range, campaign channel, or campaign status. You can also paginate the records returned from the result set using the <b>limit</b> query parameter, and control which records to return using the  <b>offset</b> parameter.</p>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CampaignPagedCollectionResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ..models.error_detail_v3 import ErrorDetailV3

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ErrorDetailV3,
            "409": ErrorDetailV3,
            "500": ErrorDetailV3,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.campaign_paged_collection_response import CampaignPagedCollectionResponse

        return await self.request_adapter.send_async(request_info, CampaignPagedCollectionResponse, error_mapping)
    
    async def post(self,body: CreateCampaignRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[Ad_campaignPostResponse]:
        """
        This method can be used to create a Promoted Listings general, priority, or offsite campaign.<br><br>A Promoted Listings <i>campaign</i> is the structure in which you place the ads or ad group for the listings you wish to promote.<br><br><span class="tablenote"><b>Note:</b> Campaigns can only contain ads for a maximum of 50,000 items.</span><br>General strategy campaigns utilize a Cost Per Sale (CPS) funding model. Sellers can set the ad rate and bidding strategies that are right for their business through the <b>adRateStrategy</b>, <b>biddingStrategy</b>, <b>bidPercentage</b> fields. For more information on general strategy campaigns, see <a href="/api-docs/sell/static/marketing/pl-campaign-flow-pls.html" target="_blank ">Promoted Listings general strategy campaign flow</a>.<br><br>Priority strategy campaigns utilize a Cost per Click (CPC) funding model. Sellers can create a daily budget through the <b>budget</b> container and choose what <b>channel</b> that their ads appear on. In addition, priority strategy campaigns give sellers the ability to create ad groups and specify keywords to ensure their ads reach their intended audience. For more information on priority strategy campaigns, see <a href="/api-docs/sell/static/marketing/pl-campaign-flow-pla.html" target="_blank ">Promoted listings priority strategy campaign flow</a>.<br><br>Promoted Offsite campaigns give sellers the ability to create their own advertising campaign and promote their eBay listing in leading external search channels. For more information on Promoted Offsite campaigns, see <a href="/api-docs/sell/static/marketing/offsite-ads.html" target="_blank ">Promoted Offsite</a>.<br><br><span class="tablenote"><b>Note:</b> Sellers can use the <a href="/api-docs/sell/account/resources/advertising_eligibility/methods/getAdvertisingEligibility" target="_blank ">getAdvertisingEligibility</a> method of the <a href="/api-docs/sell/account/overview.html" target="_blank ">Account API v1</a> to determine their eligibility status for eBay advertising programs.</span><br>To create a basic campaign, supply: <ul><li>The user-defined campaign name</li> <li>The start date (and optionally the end date) of the campaign</li> <li>The eBay marketplace on which the campaign is hosted</li> <li>Details on the campaign funding model</li></ul>For details on creating Promoted Listings campaigns and how to select the items to be included in your campaigns, see <a href="/api-docs/sell/static/marketing/pl-create-campaign.html" target="_blank">Promoted Listings campaign creation</a>.
        param body: This type defines the fields for the create campaign request.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[Ad_campaignPostResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ..models.error_detail_v3 import ErrorDetailV3

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ErrorDetailV3,
            "409": ErrorDetailV3,
            "500": ErrorDetailV3,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .ad_campaign_post_response import Ad_campaignPostResponse

        return await self.request_adapter.send_async(request_info, Ad_campaignPostResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[Ad_campaignRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method retrieves the details for all of the seller's defined campaigns. Request parameters can be used to retrieve a specific campaign, such as the campaign's name, the start and end date, the channel, the status, and the funding model (i.e., Cost Per Sale (CPS) or Cost Per Click (CPC)). <p>You can filter the result set by a campaign name, end date range, start date range, campaign channel, or campaign status. You can also paginate the records returned from the result set using the <b>limit</b> query parameter, and control which records to return using the  <b>offset</b> parameter.</p>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: CreateCampaignRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method can be used to create a Promoted Listings general, priority, or offsite campaign.<br><br>A Promoted Listings <i>campaign</i> is the structure in which you place the ads or ad group for the listings you wish to promote.<br><br><span class="tablenote"><b>Note:</b> Campaigns can only contain ads for a maximum of 50,000 items.</span><br>General strategy campaigns utilize a Cost Per Sale (CPS) funding model. Sellers can set the ad rate and bidding strategies that are right for their business through the <b>adRateStrategy</b>, <b>biddingStrategy</b>, <b>bidPercentage</b> fields. For more information on general strategy campaigns, see <a href="/api-docs/sell/static/marketing/pl-campaign-flow-pls.html" target="_blank ">Promoted Listings general strategy campaign flow</a>.<br><br>Priority strategy campaigns utilize a Cost per Click (CPC) funding model. Sellers can create a daily budget through the <b>budget</b> container and choose what <b>channel</b> that their ads appear on. In addition, priority strategy campaigns give sellers the ability to create ad groups and specify keywords to ensure their ads reach their intended audience. For more information on priority strategy campaigns, see <a href="/api-docs/sell/static/marketing/pl-campaign-flow-pla.html" target="_blank ">Promoted listings priority strategy campaign flow</a>.<br><br>Promoted Offsite campaigns give sellers the ability to create their own advertising campaign and promote their eBay listing in leading external search channels. For more information on Promoted Offsite campaigns, see <a href="/api-docs/sell/static/marketing/offsite-ads.html" target="_blank ">Promoted Offsite</a>.<br><br><span class="tablenote"><b>Note:</b> Sellers can use the <a href="/api-docs/sell/account/resources/advertising_eligibility/methods/getAdvertisingEligibility" target="_blank ">getAdvertisingEligibility</a> method of the <a href="/api-docs/sell/account/overview.html" target="_blank ">Account API v1</a> to determine their eligibility status for eBay advertising programs.</span><br>To create a basic campaign, supply: <ul><li>The user-defined campaign name</li> <li>The start date (and optionally the end date) of the campaign</li> <li>The eBay marketplace on which the campaign is hosted</li> <li>Details on the campaign funding model</li></ul>For details on creating Promoted Listings campaigns and how to select the items to be included in your campaigns, see <a href="/api-docs/sell/static/marketing/pl-create-campaign.html" target="_blank">Promoted Listings campaign creation</a>.
        param body: This type defines the fields for the create campaign request.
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
    
    def with_url(self,raw_url: str) -> Ad_campaignRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Ad_campaignRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Ad_campaignRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def find_campaign_by_ad_reference(self) -> Find_campaign_by_ad_referenceRequestBuilder:
        """
        The find_campaign_by_ad_reference property
        """
        from .find_campaign_by_ad_reference.find_campaign_by_ad_reference_request_builder import Find_campaign_by_ad_referenceRequestBuilder

        return Find_campaign_by_ad_referenceRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_campaign_by_name(self) -> Get_campaign_by_nameRequestBuilder:
        """
        The get_campaign_by_name property
        """
        from .get_campaign_by_name.get_campaign_by_name_request_builder import Get_campaign_by_nameRequestBuilder

        return Get_campaign_by_nameRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def suggest_budget(self) -> Suggest_budgetRequestBuilder:
        """
        The suggest_budget property
        """
        from .suggest_budget.suggest_budget_request_builder import Suggest_budgetRequestBuilder

        return Suggest_budgetRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def suggest_max_cpc(self) -> Suggest_max_cpcRequestBuilder:
        """
        The suggest_max_cpc property
        """
        from .suggest_max_cpc.suggest_max_cpc_request_builder import Suggest_max_cpcRequestBuilder

        return Suggest_max_cpcRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class Ad_campaignRequestBuilderGetQueryParameters():
        """
        This method retrieves the details for all of the seller's defined campaigns. Request parameters can be used to retrieve a specific campaign, such as the campaign's name, the start and end date, the channel, the status, and the funding model (i.e., Cost Per Sale (CPS) or Cost Per Click (CPC)). <p>You can filter the result set by a campaign name, end date range, start date range, campaign channel, or campaign status. You can also paginate the records returned from the result set using the <b>limit</b> query parameter, and control which records to return using the  <b>offset</b> parameter.</p>
        """
        # This query parameter specifies the name of the campaign being retrieved. The results are filtered to include only the campaign by the specified name.<br><br> Use the <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaigns">getCampaigns</a> method to retrieve a list of a seller's campaign names.<br /><br /><b>Note: </b>The results might be null if other filters exclude the campaign with this name. <br /><br /><b>Maximum: </b> 1 campaign name
        campaign_name: Optional[str] = None

        # This query parameter specifies the status of the campaign(s) being retrieved.<br><br><span class="tablenote"><b>Note:</b> The results might not include all the campaigns with this status if other filters exclude them.</span><br><b>Valid values:</b> See <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaigns.campaignstatusenum">CampaignStatusEnum</a> <br /><br /><b>Maximum: </b> 1 status
        campaign_status: Optional[GetCampaign_statusQueryParameterType] = None

        # This query parameter specifies the targeting type of the campaign(s) to be retrieved.<br><br>The results will be filtered to only include campaigns with the specified targeting type. If not specified, all campaigns matching other filter parameters will be returned. The results might not include these campaigns if other search conditions exclude them.<br><br><b>Valid values:</b> See <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaigns.campaigntargetingtypeenum">CampaignTargetingTypeEnum</a>
        campaign_targeting_types: Optional[GetCampaign_targeting_typesQueryParameterType] = None

        # This query parameter specifies the channel for the campaign(s) being retrieved.<br><br>The results will be filtered to only include campaigns with the specified channel. If not specified, all campaigns matching other filter parameters will be returned. The results might not include these campaigns if other search conditions exclude them.<br /><br /><b>Valid Values:</b> See <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaigns.channelenum">ChannelEnum</a>
        channels: Optional[GetChannelsQueryParameterType] = None

        # This query parameter specifies the range of a campaign's end date. The results are filtered to include only campaigns with an end date that is within specified range. <br><br><b>Valid format (UTC)</b>: <ul><li><code> yyyy-MM-ddThh:mm:ssZ..yyyy-MM-ddThh:mm:ssZ </code>  (campaign ends within this range)</li><li><code>yyyy-MM-ddThh:mm:ssZ..</code> (campaign ends on or after this date)</li><li><code>..yyyy-MM-ddThh:mm:ssZ </code> (campaign ends on or before this date)</li><li><code>2016-09-08T00:00.00.000Z..2016-09-09T00:00:00Z</code> (campaign ends on September 08, 2016)</li></ul><br><span class="tablenote"><b>Note:</b>The results might not include all the campaigns ending on this date if other filters exclude them.</span>
        end_date_range: Optional[str] = None

        # This query parameter specifies the funding strategy for the campaign(s) being retrieved.<br /><br />The results will be filtered to only include campaigns with the specified funding model. If not specified, all campaigns matching the other filter parameters will be returned. The results might not include these campaigns if other search conditions exclude them.<br /><br /><b>Valid Values:</b> See <a href="/develop/api/sell/marketing_api#sell-marketing_api-ad_report_task-getreporttasks.fundingmodelenum">FundingModelEnum</a>
        funding_strategy: Optional[GetFunding_strategyQueryParameterType] = None

        # <p>This query parameter specifies the maximum number of campaigns to return on a page in the paginated response.</p>  <b>Default: </b>10<br><br><b>Maximum: </b> 500
        limit: Optional[str] = None

        # This parameter specifies the eBay marketplace ID of the site for which you want to retrieve campaigns.<br><br>See <a href="/develop/api/sell/request_headers#marketplace-id-values" target="_blank">Marketplace ID values</a> for supported Marketplace ID values.
        marketplace_id: Optional[MarketplaceIdEnum] = None

        # This query parameter specifies the number of campaigns to skip in the result set before returning the first report in the paginated response.<br><br>Combine <b>offset</b> with the <b>limit</b> query parameter to control the items returned in the response. For example, if you supply an <b>offset</b> of <code>0</code> and a <b>limit</b> of <code>10</code>, the first page of the response contains the first 10 items from the complete list of items retrieved by the call. If <b>offset</b> is <code>10</code> and <b>limit</b> is <code>20</code>, the first page of the response contains items 11-30 from the complete result set.<br><br> <b>Default:</b> 0
        offset: Optional[str] = None

        # This query parameter specifies the range of a campaign's start date in which to filter the results. The results are filtered to include only campaigns with a start date that is equal to this date or is within specified range.<br><br><b>Valid format (UTC): </b> <ul><li><code>yyyy-MM-ddThh:mm:ssZ..yyyy-MM-ddThh:mm:ssZ</code> (starts within this range)</li><li><code>yyyy-MM-ddThh:mm:ssZ</code> (campaign starts on or after this date)</li><li><code>..yyyy-MM-ddThh:mm:ssZ </code>(campaign starts on or before this date)</li><li><code>2016-09-08T00:00.00.000Z..2016-09-09T00:00:00Z</code> (campaign starts on September 08, 2016)</li></ul><br><span class="tablenote"><b>Note:</b> The results might not include all the campaigns with this start date if other filters exclude them.</span>
        start_date_range: Optional[str] = None

    
    @dataclass
    class Ad_campaignRequestBuilderGetRequestConfiguration(RequestConfiguration[Ad_campaignRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class Ad_campaignRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

