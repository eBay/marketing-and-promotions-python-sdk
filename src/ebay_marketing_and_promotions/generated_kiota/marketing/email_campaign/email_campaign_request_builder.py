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
    from ..models.create_email_campaign_request import CreateEmailCampaignRequest
    from ..models.create_email_campaign_response import CreateEmailCampaignResponse
    from ..models.error import Error
    from ..models.get_email_campaigns_response import GetEmailCampaignsResponse
    from .audience.audience_request_builder import AudienceRequestBuilder
    from .item.with_email_campaign_item_request_builder import WithEmail_campaign_ItemRequestBuilder
    from .report.report_request_builder import ReportRequestBuilder

class Email_campaignRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /email_campaign
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Email_campaignRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/email_campaign{?limit*,offset*,q*,sort*}", path_parameters)
    
    def by_email_campaign_id(self,email_campaign_id: str) -> WithEmail_campaign_ItemRequestBuilder:
        """
        Gets an item from the ebay_marketing_and_promotions.generated_kiota.marketing.email_campaign.item collection
        param email_campaign_id: This path parameter specifies the unique eBay-assigned identifier of the email campaign being retrieved.<br><br>Use the <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns">getEmailCampaigns</a> method to retrieve a list of email campaign IDs for a seller.
        Returns: WithEmail_campaign_ItemRequestBuilder
        """
        if email_campaign_id is None:
            raise TypeError("email_campaign_id cannot be null.")
        from .item.with_email_campaign_item_request_builder import WithEmail_campaign_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["email_campaign_id"] = email_campaign_id
        return WithEmail_campaign_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[Email_campaignRequestBuilderGetQueryParameters]] = None) -> Optional[GetEmailCampaignsResponse]:
        """
        This method retrieves a list of email campaigns from a seller's eBay store.<br><br>Users can filter the results by <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.campaigntypeenum">email campaign type</a>, <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.emailcampaignstatusenum">email campaign status</a>, and <a href="/develop/api/sell/request_headers#marketplace-id-values" target="_blank">marketplace ID</a> using the <code>q</code> query parameter.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetEmailCampaignsResponse]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ..models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "409": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.get_email_campaigns_response import GetEmailCampaignsResponse

        return await self.request_adapter.send_async(request_info, GetEmailCampaignsResponse, error_mapping)
    
    async def post(self,body: CreateEmailCampaignRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CreateEmailCampaignResponse]:
        """
        This method creates a new email campaign. An eBay store owner can create six different types of email campaigns: Welcome, New products & collections, Coupon, Sale event + markdown, Order discount, and Volume pricing.<br><br>A successful <b>createEmailCampaign</b> request returns the <b>emailCampaignId</b> assigned to the new email campaign.<br><br>The fields <b>emailCampaignType</b>, <b>audienceCodes</b>, <b>itemSelectMode</b>, <b>subject</b>, and <b>personalizedMessage</b> are required for all email campaign types. <br><br>Specific email campaign types have required values for additional fields. For more information on the email campaign types, see the <a href="/api-docs/sell/static/marketing/store-email-campaigns.html#email-campain-types" target="_blank">Store Email Campaigns</a> section of the Selling Integration Guide. 
        param body: Create a new email campaign request.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CreateEmailCampaignResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ..models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "409": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.create_email_campaign_response import CreateEmailCampaignResponse

        return await self.request_adapter.send_async(request_info, CreateEmailCampaignResponse, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[Email_campaignRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method retrieves a list of email campaigns from a seller's eBay store.<br><br>Users can filter the results by <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.campaigntypeenum">email campaign type</a>, <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.emailcampaignstatusenum">email campaign status</a>, and <a href="/develop/api/sell/request_headers#marketplace-id-values" target="_blank">marketplace ID</a> using the <code>q</code> query parameter.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: CreateEmailCampaignRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method creates a new email campaign. An eBay store owner can create six different types of email campaigns: Welcome, New products & collections, Coupon, Sale event + markdown, Order discount, and Volume pricing.<br><br>A successful <b>createEmailCampaign</b> request returns the <b>emailCampaignId</b> assigned to the new email campaign.<br><br>The fields <b>emailCampaignType</b>, <b>audienceCodes</b>, <b>itemSelectMode</b>, <b>subject</b>, and <b>personalizedMessage</b> are required for all email campaign types. <br><br>Specific email campaign types have required values for additional fields. For more information on the email campaign types, see the <a href="/api-docs/sell/static/marketing/store-email-campaigns.html#email-campain-types" target="_blank">Store Email Campaigns</a> section of the Selling Integration Guide. 
        param body: Create a new email campaign request.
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
    
    def with_url(self,raw_url: str) -> Email_campaignRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Email_campaignRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Email_campaignRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def audience(self) -> AudienceRequestBuilder:
        """
        The audience property
        """
        from .audience.audience_request_builder import AudienceRequestBuilder

        return AudienceRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def report(self) -> ReportRequestBuilder:
        """
        The report property
        """
        from .report.report_request_builder import ReportRequestBuilder

        return ReportRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class Email_campaignRequestBuilderGetQueryParameters():
        """
        This method retrieves a list of email campaigns from a seller's eBay store.<br><br>Users can filter the results by <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.campaigntypeenum">email campaign type</a>, <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.emailcampaignstatusenum">email campaign status</a>, and <a href="/develop/api/sell/request_headers#marketplace-id-values" target="_blank">marketplace ID</a> using the <code>q</code> query parameter.
        """
        # The maximum number of email campaigns returned in a page.<br><br><b>Min value</b>: 1<br><br><b>Max value</b>: 200
        limit: Optional[str] = None

        # The number of results to skip in a pagination query. This value cannot be less than zero.<br><br><b>Default value</b>: 0
        offset: Optional[str] = None

        # This field contains filter criteria for the results returned. Filter by <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.campaigntypeenum">email campaign type</a>, <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.emailcampaignstatusenum">email campaign status</a>, and <a href="/develop/api/sell/request_headers#marketplace-id-values" target="_blank">marketplace ID</a>.<br><br>For example, setting <code>q=campaignType:WELCOME,ITEM_SHOWCASE</code> will return only Welcome and Item Showcase email campaigns.<br><br><span class="tablenote"><b>Note:</b> At least one <code>campaignType</code> value must be set through the <code>q</code> query parameter. If no other filters are set, all email campaigns for the specified campaign type(s) will be returned in the results set.</span>
        q: Optional[str] = None

        # The criteria for sorting email campaign results. See <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-createemailcampaign.itemsortenum">ItemSortEnum</a> for sorting options and their enum values.<br><br><b>Default</b>: <code>NEWLY_LISTED</code>
        sort: Optional[str] = None

    
    @dataclass
    class Email_campaignRequestBuilderGetRequestConfiguration(RequestConfiguration[Email_campaignRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class Email_campaignRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

