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
    from ...models.campaign import Campaign
    from ...models.error import Error
    from ...models.error_detail_v3 import ErrorDetailV3
    from .ad.ad_request_builder import AdRequestBuilder
    from .ad_group.ad_group_request_builder import Ad_groupRequestBuilder
    from .bulk_create_ads_by_inventory_reference.bulk_create_ads_by_inventory_reference_request_builder import Bulk_create_ads_by_inventory_referenceRequestBuilder
    from .bulk_create_ads_by_listing_id.bulk_create_ads_by_listing_id_request_builder import Bulk_create_ads_by_listing_idRequestBuilder
    from .bulk_create_keyword.bulk_create_keyword_request_builder import Bulk_create_keywordRequestBuilder
    from .bulk_delete_ads_by_inventory_reference.bulk_delete_ads_by_inventory_reference_request_builder import Bulk_delete_ads_by_inventory_referenceRequestBuilder
    from .bulk_delete_ads_by_listing_id.bulk_delete_ads_by_listing_id_request_builder import Bulk_delete_ads_by_listing_idRequestBuilder
    from .bulk_update_ads_bid_by_inventory_reference.bulk_update_ads_bid_by_inventory_reference_request_builder import Bulk_update_ads_bid_by_inventory_referenceRequestBuilder
    from .bulk_update_ads_bid_by_listing_id.bulk_update_ads_bid_by_listing_id_request_builder import Bulk_update_ads_bid_by_listing_idRequestBuilder
    from .bulk_update_ads_status.bulk_update_ads_status_request_builder import Bulk_update_ads_statusRequestBuilder
    from .bulk_update_ads_status_by_listing_id.bulk_update_ads_status_by_listing_id_request_builder import Bulk_update_ads_status_by_listing_idRequestBuilder
    from .bulk_update_keyword.bulk_update_keyword_request_builder import Bulk_update_keywordRequestBuilder
    from .bulk_upsert_video_ads_preferences.bulk_upsert_video_ads_preferences_request_builder import Bulk_upsert_video_ads_preferencesRequestBuilder
    from .clone.clone_request_builder import CloneRequestBuilder
    from .create_ads_by_inventory_reference.create_ads_by_inventory_reference_request_builder import Create_ads_by_inventory_referenceRequestBuilder
    from .delete_ads_by_inventory_reference.delete_ads_by_inventory_reference_request_builder import Delete_ads_by_inventory_referenceRequestBuilder
    from .end.end_request_builder import EndRequestBuilder
    from .get_ads_by_inventory_reference.get_ads_by_inventory_reference_request_builder import Get_ads_by_inventory_referenceRequestBuilder
    from .keyword.keyword_request_builder import KeywordRequestBuilder
    from .pause.pause_request_builder import PauseRequestBuilder
    from .resume.resume_request_builder import ResumeRequestBuilder
    from .suggest_items.suggest_items_request_builder import Suggest_itemsRequestBuilder
    from .update_ad_rate_strategy.update_ad_rate_strategy_request_builder import Update_ad_rate_strategyRequestBuilder
    from .update_bidding_strategy.update_bidding_strategy_request_builder import Update_bidding_strategyRequestBuilder
    from .update_campaign_budget.update_campaign_budget_request_builder import Update_campaign_budgetRequestBuilder
    from .update_campaign_identification.update_campaign_identification_request_builder import Update_campaign_identificationRequestBuilder
    from .upsert_video_ads_preferences.upsert_video_ads_preferences_request_builder import Upsert_video_ads_preferencesRequestBuilder

class WithCampaign_ItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /ad_campaign/{campaign_id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithCampaign_ItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/ad_campaign/{campaign_id}", path_parameters)
    
    async def delete(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> None:
        """
        This method deletes the campaign specified by the <code>campaign_id</code> query parameter.<br /><br /><span class="tablenote"><b>Note: </b> You can only delete campaigns that have ended.</span><br />Call <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaigns">getCampaigns</a> to retrieve the <b>campaign_id</b> and the campaign status (<code>RUNNING</code>, <code>PAUSED</code>, <code>ENDED</code>, and so on) for all the seller's campaigns.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: None
        """
        request_info = self.to_delete_request_information(
            request_configuration
        )
        from ...models.error import Error
        from ...models.error_detail_v3 import ErrorDetailV3

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "404": ErrorDetailV3,
            "409": ErrorDetailV3,
            "500": ErrorDetailV3,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        return await self.request_adapter.send_no_response_content_async(request_info, error_mapping)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[Campaign]:
        """
        This method retrieves the details of a single campaign, as specified with the <b>campaign_id</b> query parameter.  <p>This method returns all the details of a campaign (including the campaign's the selection rules), except the for the listing IDs or inventory reference IDs included in the campaign. These IDs are returned by <a href="/develop/api/sell/marketing_api#sell-marketing_api-ad-getads">getAds</a>.</p>  <p>Call <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaigns">getCampaigns</a> to retrieve a list of the seller's campaign IDs.</p>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[Campaign]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ...models.error import Error
        from ...models.error_detail_v3 import ErrorDetailV3

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "404": ErrorDetailV3,
            "409": Error,
            "500": ErrorDetailV3,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ...models.campaign import Campaign

        return await self.request_adapter.send_async(request_info, Campaign, error_mapping)
    
    def to_delete_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method deletes the campaign specified by the <code>campaign_id</code> query parameter.<br /><br /><span class="tablenote"><b>Note: </b> You can only delete campaigns that have ended.</span><br />Call <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaigns">getCampaigns</a> to retrieve the <b>campaign_id</b> and the campaign status (<code>RUNNING</code>, <code>PAUSED</code>, <code>ENDED</code>, and so on) for all the seller's campaigns.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.DELETE, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method retrieves the details of a single campaign, as specified with the <b>campaign_id</b> query parameter.  <p>This method returns all the details of a campaign (including the campaign's the selection rules), except the for the listing IDs or inventory reference IDs included in the campaign. These IDs are returned by <a href="/develop/api/sell/marketing_api#sell-marketing_api-ad-getads">getAds</a>.</p>  <p>Call <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaigns">getCampaigns</a> to retrieve a list of the seller's campaign IDs.</p>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> WithCampaign_ItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithCampaign_ItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithCampaign_ItemRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def ad(self) -> AdRequestBuilder:
        """
        The ad property
        """
        from .ad.ad_request_builder import AdRequestBuilder

        return AdRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def ad_group(self) -> Ad_groupRequestBuilder:
        """
        The ad_group property
        """
        from .ad_group.ad_group_request_builder import Ad_groupRequestBuilder

        return Ad_groupRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_create_ads_by_inventory_reference(self) -> Bulk_create_ads_by_inventory_referenceRequestBuilder:
        """
        The bulk_create_ads_by_inventory_reference property
        """
        from .bulk_create_ads_by_inventory_reference.bulk_create_ads_by_inventory_reference_request_builder import Bulk_create_ads_by_inventory_referenceRequestBuilder

        return Bulk_create_ads_by_inventory_referenceRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_create_ads_by_listing_id(self) -> Bulk_create_ads_by_listing_idRequestBuilder:
        """
        The bulk_create_ads_by_listing_id property
        """
        from .bulk_create_ads_by_listing_id.bulk_create_ads_by_listing_id_request_builder import Bulk_create_ads_by_listing_idRequestBuilder

        return Bulk_create_ads_by_listing_idRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_create_keyword(self) -> Bulk_create_keywordRequestBuilder:
        """
        The bulk_create_keyword property
        """
        from .bulk_create_keyword.bulk_create_keyword_request_builder import Bulk_create_keywordRequestBuilder

        return Bulk_create_keywordRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_delete_ads_by_inventory_reference(self) -> Bulk_delete_ads_by_inventory_referenceRequestBuilder:
        """
        The bulk_delete_ads_by_inventory_reference property
        """
        from .bulk_delete_ads_by_inventory_reference.bulk_delete_ads_by_inventory_reference_request_builder import Bulk_delete_ads_by_inventory_referenceRequestBuilder

        return Bulk_delete_ads_by_inventory_referenceRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_delete_ads_by_listing_id(self) -> Bulk_delete_ads_by_listing_idRequestBuilder:
        """
        The bulk_delete_ads_by_listing_id property
        """
        from .bulk_delete_ads_by_listing_id.bulk_delete_ads_by_listing_id_request_builder import Bulk_delete_ads_by_listing_idRequestBuilder

        return Bulk_delete_ads_by_listing_idRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_update_ads_bid_by_inventory_reference(self) -> Bulk_update_ads_bid_by_inventory_referenceRequestBuilder:
        """
        The bulk_update_ads_bid_by_inventory_reference property
        """
        from .bulk_update_ads_bid_by_inventory_reference.bulk_update_ads_bid_by_inventory_reference_request_builder import Bulk_update_ads_bid_by_inventory_referenceRequestBuilder

        return Bulk_update_ads_bid_by_inventory_referenceRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_update_ads_bid_by_listing_id(self) -> Bulk_update_ads_bid_by_listing_idRequestBuilder:
        """
        The bulk_update_ads_bid_by_listing_id property
        """
        from .bulk_update_ads_bid_by_listing_id.bulk_update_ads_bid_by_listing_id_request_builder import Bulk_update_ads_bid_by_listing_idRequestBuilder

        return Bulk_update_ads_bid_by_listing_idRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_update_ads_status(self) -> Bulk_update_ads_statusRequestBuilder:
        """
        The bulk_update_ads_status property
        """
        from .bulk_update_ads_status.bulk_update_ads_status_request_builder import Bulk_update_ads_statusRequestBuilder

        return Bulk_update_ads_statusRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_update_ads_status_by_listing_id(self) -> Bulk_update_ads_status_by_listing_idRequestBuilder:
        """
        The bulk_update_ads_status_by_listing_id property
        """
        from .bulk_update_ads_status_by_listing_id.bulk_update_ads_status_by_listing_id_request_builder import Bulk_update_ads_status_by_listing_idRequestBuilder

        return Bulk_update_ads_status_by_listing_idRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_update_keyword(self) -> Bulk_update_keywordRequestBuilder:
        """
        The bulk_update_keyword property
        """
        from .bulk_update_keyword.bulk_update_keyword_request_builder import Bulk_update_keywordRequestBuilder

        return Bulk_update_keywordRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_upsert_video_ads_preferences(self) -> Bulk_upsert_video_ads_preferencesRequestBuilder:
        """
        The bulk_upsert_video_ads_preferences property
        """
        from .bulk_upsert_video_ads_preferences.bulk_upsert_video_ads_preferences_request_builder import Bulk_upsert_video_ads_preferencesRequestBuilder

        return Bulk_upsert_video_ads_preferencesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def clone(self) -> CloneRequestBuilder:
        """
        The clone property
        """
        from .clone.clone_request_builder import CloneRequestBuilder

        return CloneRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def create_ads_by_inventory_reference(self) -> Create_ads_by_inventory_referenceRequestBuilder:
        """
        The create_ads_by_inventory_reference property
        """
        from .create_ads_by_inventory_reference.create_ads_by_inventory_reference_request_builder import Create_ads_by_inventory_referenceRequestBuilder

        return Create_ads_by_inventory_referenceRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def delete_ads_by_inventory_reference(self) -> Delete_ads_by_inventory_referenceRequestBuilder:
        """
        The delete_ads_by_inventory_reference property
        """
        from .delete_ads_by_inventory_reference.delete_ads_by_inventory_reference_request_builder import Delete_ads_by_inventory_referenceRequestBuilder

        return Delete_ads_by_inventory_referenceRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def end(self) -> EndRequestBuilder:
        """
        The end property
        """
        from .end.end_request_builder import EndRequestBuilder

        return EndRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def get_ads_by_inventory_reference(self) -> Get_ads_by_inventory_referenceRequestBuilder:
        """
        The get_ads_by_inventory_reference property
        """
        from .get_ads_by_inventory_reference.get_ads_by_inventory_reference_request_builder import Get_ads_by_inventory_referenceRequestBuilder

        return Get_ads_by_inventory_referenceRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def keyword(self) -> KeywordRequestBuilder:
        """
        The keyword property
        """
        from .keyword.keyword_request_builder import KeywordRequestBuilder

        return KeywordRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def pause(self) -> PauseRequestBuilder:
        """
        The pause property
        """
        from .pause.pause_request_builder import PauseRequestBuilder

        return PauseRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def resume(self) -> ResumeRequestBuilder:
        """
        The resume property
        """
        from .resume.resume_request_builder import ResumeRequestBuilder

        return ResumeRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def suggest_items(self) -> Suggest_itemsRequestBuilder:
        """
        The suggest_items property
        """
        from .suggest_items.suggest_items_request_builder import Suggest_itemsRequestBuilder

        return Suggest_itemsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def update_ad_rate_strategy(self) -> Update_ad_rate_strategyRequestBuilder:
        """
        The update_ad_rate_strategy property
        """
        from .update_ad_rate_strategy.update_ad_rate_strategy_request_builder import Update_ad_rate_strategyRequestBuilder

        return Update_ad_rate_strategyRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def update_bidding_strategy(self) -> Update_bidding_strategyRequestBuilder:
        """
        The update_bidding_strategy property
        """
        from .update_bidding_strategy.update_bidding_strategy_request_builder import Update_bidding_strategyRequestBuilder

        return Update_bidding_strategyRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def update_campaign_budget(self) -> Update_campaign_budgetRequestBuilder:
        """
        The update_campaign_budget property
        """
        from .update_campaign_budget.update_campaign_budget_request_builder import Update_campaign_budgetRequestBuilder

        return Update_campaign_budgetRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def update_campaign_identification(self) -> Update_campaign_identificationRequestBuilder:
        """
        The update_campaign_identification property
        """
        from .update_campaign_identification.update_campaign_identification_request_builder import Update_campaign_identificationRequestBuilder

        return Update_campaign_identificationRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def upsert_video_ads_preferences(self) -> Upsert_video_ads_preferencesRequestBuilder:
        """
        The upsert_video_ads_preferences property
        """
        from .upsert_video_ads_preferences.upsert_video_ads_preferences_request_builder import Upsert_video_ads_preferencesRequestBuilder

        return Upsert_video_ads_preferencesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class WithCampaign_ItemRequestBuilderDeleteRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class WithCampaign_ItemRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

