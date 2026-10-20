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
"""Typed Marketing REST wrapper.

One method per operationId, delegating to the generated Kiota
`MarketingApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.marketing_and_promotions_configuration import (
    MarketingAndPromotionsConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...generated_kiota.marketing.ad_campaign.ad_campaign_request_builder import (
    Ad_campaignRequestBuilder,
)
from ...generated_kiota.marketing.ad_campaign.find_campaign_by_ad_reference.find_campaign_by_ad_reference_request_builder import (
    Find_campaign_by_ad_referenceRequestBuilder,
)
from ...generated_kiota.marketing.ad_campaign.find_campaign_by_ad_reference.get_inventory_reference_type_query_parameter_type import (
    GetInventory_reference_typeQueryParameterType as GetInventory_reference_typeQueryParameterTypeGetInventoryReferenceTypeQueryParameterType,
)
from ...generated_kiota.marketing.ad_campaign.get_campaign_by_name.get_campaign_by_name_request_builder import (
    Get_campaign_by_nameRequestBuilder,
)
from ...generated_kiota.marketing.ad_campaign.get_campaign_status_query_parameter_type import (
    GetCampaign_statusQueryParameterType,
)
from ...generated_kiota.marketing.ad_campaign.get_campaign_targeting_types_query_parameter_type import (
    GetCampaign_targeting_typesQueryParameterType,
)
from ...generated_kiota.marketing.ad_campaign.get_channels_query_parameter_type import (
    GetChannelsQueryParameterType,
)
from ...generated_kiota.marketing.ad_campaign.get_funding_strategy_query_parameter_type import (
    GetFunding_strategyQueryParameterType,
)
from ...generated_kiota.marketing.ad_campaign.item.ad.ad_request_builder import (
    AdRequestBuilder,
)
from ...generated_kiota.marketing.ad_campaign.item.ad.get_ad_status_query_parameter_type import (
    GetAd_statusQueryParameterType,
)
from ...generated_kiota.marketing.ad_campaign.item.ad.get_fieldgroups_query_parameter_type import (
    GetFieldgroupsQueryParameterType as GetFieldgroupsQueryParameterTypeGetFieldgroupsQueryParameterType,
)
from ...generated_kiota.marketing.ad_campaign.item.ad.item.get_fieldgroups_query_parameter_type import (
    GetFieldgroupsQueryParameterType as GetFieldgroupsQueryParameterTypeGetFieldgroupsQueryParameterType2,
)
from ...generated_kiota.marketing.ad_campaign.item.ad.item.with_ad_item_request_builder import (
    WithAd_ItemRequestBuilder,
)
from ...generated_kiota.marketing.ad_campaign.item.ad_group.ad_group_request_builder import (
    Ad_groupRequestBuilder,
)
from ...generated_kiota.marketing.ad_campaign.item.ad_group.get_ad_group_status_query_parameter_type import (
    GetAd_group_statusQueryParameterType,
)
from ...generated_kiota.marketing.ad_campaign.item.get_ads_by_inventory_reference.get_ads_by_inventory_reference_request_builder import (
    Get_ads_by_inventory_referenceRequestBuilder,
)
from ...generated_kiota.marketing.ad_campaign.item.get_ads_by_inventory_reference.get_inventory_reference_type_query_parameter_type import (
    GetInventory_reference_typeQueryParameterType as GetInventory_reference_typeQueryParameterTypeGetInventoryReferenceTypeQueryParameterType2,
)
from ...generated_kiota.marketing.ad_campaign.item.keyword.get_keyword_status_query_parameter_type import (
    GetKeyword_statusQueryParameterType,
)
from ...generated_kiota.marketing.ad_campaign.item.keyword.keyword_request_builder import (
    KeywordRequestBuilder,
)
from ...generated_kiota.marketing.ad_campaign.item.suggest_items.suggest_items_request_builder import (
    Suggest_itemsRequestBuilder,
)
from ...generated_kiota.marketing.ad_report_metadata.ad_report_metadata_request_builder import (
    Ad_report_metadataRequestBuilder,
)
from ...generated_kiota.marketing.ad_report_metadata.item.with_report_type_item_request_builder import (
    WithReport_typeItemRequestBuilder,
)
from ...generated_kiota.marketing.ad_report_task.ad_report_task_request_builder import (
    Ad_report_taskRequestBuilder,
)
from ...generated_kiota.marketing.email_campaign.audience.audience_request_builder import (
    AudienceRequestBuilder,
)
from ...generated_kiota.marketing.email_campaign.email_campaign_request_builder import (
    Email_campaignRequestBuilder,
)
from ...generated_kiota.marketing.email_campaign.report.report_request_builder import (
    ReportRequestBuilder,
)
from ...generated_kiota.marketing.marketing_api_client import MarketingApiClient
from ...generated_kiota.marketing.negative_keyword.get_negative_keyword_status_query_parameter_type import (
    GetNegative_keyword_statusQueryParameterType,
)
from ...generated_kiota.marketing.negative_keyword.negative_keyword_request_builder import (
    Negative_keywordRequestBuilder,
)
from ...generated_kiota.marketing.promotion.item.get_listing_set.get_listing_set_request_builder import (
    Get_listing_setRequestBuilder,
)
from ...generated_kiota.marketing.promotion.promotion_request_builder import (
    PromotionRequestBuilder,
)
from ...generated_kiota.marketing.promotion_report.promotion_report_request_builder import (
    Promotion_reportRequestBuilder,
)
from ...generated_kiota.marketing.promotion_summary_report.promotion_summary_report_request_builder import (
    Promotion_summary_reportRequestBuilder,
)
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.marketing.models.ad import Ad
    from ...generated_kiota.marketing.models.ad_group import AdGroup
    from ...generated_kiota.marketing.models.ad_group_paged_collection_response import (
        AdGroupPagedCollectionResponse,
    )
    from ...generated_kiota.marketing.models.ad_ids import AdIds
    from ...generated_kiota.marketing.models.ad_paged_collection_response import (
        AdPagedCollectionResponse,
    )
    from ...generated_kiota.marketing.models.ad_references import AdReferences
    from ...generated_kiota.marketing.models.ads import Ads
    from ...generated_kiota.marketing.models.base_response import BaseResponse
    from ...generated_kiota.marketing.models.bulk_ad_response import BulkAdResponse
    from ...generated_kiota.marketing.models.bulk_ad_update_response import (
        BulkAdUpdateResponse,
    )
    from ...generated_kiota.marketing.models.bulk_ad_update_status_by_listing_id_response import (
        BulkAdUpdateStatusByListingIdResponse,
    )
    from ...generated_kiota.marketing.models.bulk_ad_update_status_response import (
        BulkAdUpdateStatusResponse,
    )
    from ...generated_kiota.marketing.models.bulk_create_ad_request import (
        BulkCreateAdRequest,
    )
    from ...generated_kiota.marketing.models.bulk_create_ads_by_inventory_reference_request import (
        BulkCreateAdsByInventoryReferenceRequest,
    )
    from ...generated_kiota.marketing.models.bulk_create_ads_by_inventory_reference_response import (
        BulkCreateAdsByInventoryReferenceResponse,
    )
    from ...generated_kiota.marketing.models.bulk_create_keyword_request import (
        BulkCreateKeywordRequest,
    )
    from ...generated_kiota.marketing.models.bulk_create_keyword_response import (
        BulkCreateKeywordResponse,
    )
    from ...generated_kiota.marketing.models.bulk_create_negative_keyword_request import (
        BulkCreateNegativeKeywordRequest,
    )
    from ...generated_kiota.marketing.models.bulk_create_negative_keyword_response import (
        BulkCreateNegativeKeywordResponse,
    )
    from ...generated_kiota.marketing.models.bulk_delete_ad_request import (
        BulkDeleteAdRequest,
    )
    from ...generated_kiota.marketing.models.bulk_delete_ad_response import (
        BulkDeleteAdResponse,
    )
    from ...generated_kiota.marketing.models.bulk_delete_ads_by_inventory_reference_request import (
        BulkDeleteAdsByInventoryReferenceRequest,
    )
    from ...generated_kiota.marketing.models.bulk_delete_ads_by_inventory_reference_response import (
        BulkDeleteAdsByInventoryReferenceResponse,
    )
    from ...generated_kiota.marketing.models.bulk_update_ad_status_by_listing_id_request import (
        BulkUpdateAdStatusByListingIdRequest,
    )
    from ...generated_kiota.marketing.models.bulk_update_ad_status_request import (
        BulkUpdateAdStatusRequest,
    )
    from ...generated_kiota.marketing.models.bulk_update_ads_by_inventory_reference_response import (
        BulkUpdateAdsByInventoryReferenceResponse,
    )
    from ...generated_kiota.marketing.models.bulk_update_keyword_request import (
        BulkUpdateKeywordRequest,
    )
    from ...generated_kiota.marketing.models.bulk_update_keyword_response import (
        BulkUpdateKeywordResponse,
    )
    from ...generated_kiota.marketing.models.bulk_update_negative_keyword_request import (
        BulkUpdateNegativeKeywordRequest,
    )
    from ...generated_kiota.marketing.models.bulk_update_negative_keyword_response import (
        BulkUpdateNegativeKeywordResponse,
    )
    from ...generated_kiota.marketing.models.bulk_upsert_video_ads_preferences_request import (
        BulkUpsertVideoAdsPreferencesRequest,
    )
    from ...generated_kiota.marketing.models.bulk_upsert_video_ads_preferences_response import (
        BulkUpsertVideoAdsPreferencesResponse,
    )
    from ...generated_kiota.marketing.models.campaign import Campaign
    from ...generated_kiota.marketing.models.campaign_paged_collection_response import (
        CampaignPagedCollectionResponse,
    )
    from ...generated_kiota.marketing.models.campaigns import Campaigns
    from ...generated_kiota.marketing.models.clone_campaign_request import (
        CloneCampaignRequest,
    )
    from ...generated_kiota.marketing.models.create_ad_group_request import (
        CreateAdGroupRequest,
    )
    from ...generated_kiota.marketing.models.create_ad_request import CreateAdRequest
    from ...generated_kiota.marketing.models.create_ads_by_inventory_reference_request import (
        CreateAdsByInventoryReferenceRequest,
    )
    from ...generated_kiota.marketing.models.create_campaign_request import (
        CreateCampaignRequest,
    )
    from ...generated_kiota.marketing.models.create_email_campaign_request import (
        CreateEmailCampaignRequest,
    )
    from ...generated_kiota.marketing.models.create_email_campaign_response import (
        CreateEmailCampaignResponse,
    )
    from ...generated_kiota.marketing.models.create_keyword_request import (
        CreateKeywordRequest,
    )
    from ...generated_kiota.marketing.models.create_negative_keyword_request import (
        CreateNegativeKeywordRequest,
    )
    from ...generated_kiota.marketing.models.create_report_task import CreateReportTask
    from ...generated_kiota.marketing.models.delete_ads_by_inventory_reference_request import (
        DeleteAdsByInventoryReferenceRequest,
    )
    from ...generated_kiota.marketing.models.delete_email_campaign_response import (
        DeleteEmailCampaignResponse,
    )
    from ...generated_kiota.marketing.models.error import Error
    from ...generated_kiota.marketing.models.get_email_campaign_audiences_response import (
        GetEmailCampaignAudiencesResponse,
    )
    from ...generated_kiota.marketing.models.get_email_campaign_response import (
        GetEmailCampaignResponse,
    )
    from ...generated_kiota.marketing.models.get_email_campaigns_response import (
        GetEmailCampaignsResponse,
    )
    from ...generated_kiota.marketing.models.get_email_preview_response import (
        GetEmailPreviewResponse,
    )
    from ...generated_kiota.marketing.models.get_email_report_response import (
        GetEmailReportResponse,
    )
    from ...generated_kiota.marketing.models.item_markdown_status_enum import (
        ItemMarkdownStatusEnum,
    )
    from ...generated_kiota.marketing.models.item_price_markdown import (
        ItemPriceMarkdown,
    )
    from ...generated_kiota.marketing.models.item_promotion import ItemPromotion
    from ...generated_kiota.marketing.models.item_promotion_response import (
        ItemPromotionResponse,
    )
    from ...generated_kiota.marketing.models.items_paged_collection import (
        ItemsPagedCollection,
    )
    from ...generated_kiota.marketing.models.keyword import Keyword
    from ...generated_kiota.marketing.models.keyword_paged_collection_response import (
        KeywordPagedCollectionResponse,
    )
    from ...generated_kiota.marketing.models.marketplace_id_enum import (
        MarketplaceIdEnum,
    )
    from ...generated_kiota.marketing.models.negative_keyword import NegativeKeyword
    from ...generated_kiota.marketing.models.negative_keyword_paged_collection_response import (
        NegativeKeywordPagedCollectionResponse,
    )
    from ...generated_kiota.marketing.models.promotion_sign_up_request import (
        PromotionSignUpRequest,
    )
    from ...generated_kiota.marketing.models.promotion_sign_up_response import (
        PromotionSignUpResponse,
    )
    from ...generated_kiota.marketing.models.promotions_paged_collection import (
        PromotionsPagedCollection,
    )
    from ...generated_kiota.marketing.models.promotions_report_paged_collection import (
        PromotionsReportPagedCollection,
    )
    from ...generated_kiota.marketing.models.report_metadata import ReportMetadata
    from ...generated_kiota.marketing.models.report_metadatas import ReportMetadatas
    from ...generated_kiota.marketing.models.report_task import ReportTask
    from ...generated_kiota.marketing.models.report_task_paged_collection import (
        ReportTaskPagedCollection,
    )
    from ...generated_kiota.marketing.models.seller_promotional_offers_response import (
        SellerPromotionalOffersResponse,
    )
    from ...generated_kiota.marketing.models.suggest_budget_response import (
        SuggestBudgetResponse,
    )
    from ...generated_kiota.marketing.models.suggest_max_cpc_request import (
        SuggestMaxCpcRequest,
    )
    from ...generated_kiota.marketing.models.suggest_max_cpc_response import (
        SuggestMaxCpcResponse,
    )
    from ...generated_kiota.marketing.models.summary_report_response import (
        SummaryReportResponse,
    )
    from ...generated_kiota.marketing.models.targeted_ads_paged_collection import (
        TargetedAdsPagedCollection,
    )
    from ...generated_kiota.marketing.models.targeted_bid_request import (
        TargetedBidRequest,
    )
    from ...generated_kiota.marketing.models.targeted_bids_paged_collection import (
        TargetedBidsPagedCollection,
    )
    from ...generated_kiota.marketing.models.targeted_keyword_request import (
        TargetedKeywordRequest,
    )
    from ...generated_kiota.marketing.models.targeted_keywords_paged_collection import (
        TargetedKeywordsPagedCollection,
    )
    from ...generated_kiota.marketing.models.update_ad_group_request import (
        UpdateAdGroupRequest,
    )
    from ...generated_kiota.marketing.models.update_adrate_strategy_request import (
        UpdateAdrateStrategyRequest,
    )
    from ...generated_kiota.marketing.models.update_bid_percentage_request import (
        UpdateBidPercentageRequest,
    )
    from ...generated_kiota.marketing.models.update_bidding_strategy_request import (
        UpdateBiddingStrategyRequest,
    )
    from ...generated_kiota.marketing.models.update_campaign_budget_request import (
        UpdateCampaignBudgetRequest,
    )
    from ...generated_kiota.marketing.models.update_campaign_identification_request import (
        UpdateCampaignIdentificationRequest,
    )
    from ...generated_kiota.marketing.models.update_campaign_request import (
        UpdateCampaignRequest,
    )
    from ...generated_kiota.marketing.models.update_email_campaign_response import (
        UpdateEmailCampaignResponse,
    )
    from ...generated_kiota.marketing.models.update_keyword_request import (
        UpdateKeywordRequest,
    )
    from ...generated_kiota.marketing.models.update_keyword_response import (
        UpdateKeywordResponse,
    )
    from ...generated_kiota.marketing.models.update_negative_keyword_request import (
        UpdateNegativeKeywordRequest,
    )
    from ...generated_kiota.marketing.models.upsert_video_ads_preferences_request import (
        UpsertVideoAdsPreferencesRequest,
    )
    from ...generated_kiota.marketing.models.upsert_video_ads_preferences_response import (
        UpsertVideoAdsPreferencesResponse,
    )

class MarketingClient(KiotaRestClient):
    def __init__(self, kiota: MarketingApiClient, config: MarketingAndPromotionsConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def bulk_create_ads_by_inventory_reference(
        self,
        campaign_id: str,
        body: "BulkCreateAdsByInventoryReferenceRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkCreateAdsByInventoryReferenceResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).bulk_create_ads_by_inventory_reference.post(body, request_configuration=config),
        )

    async def bulk_create_ads_by_listing_id(
        self,
        campaign_id: str,
        body: "BulkCreateAdRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkAdResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).bulk_create_ads_by_listing_id.post(body, request_configuration=config),
        )

    async def bulk_delete_ads_by_inventory_reference(
        self,
        campaign_id: str,
        body: "BulkDeleteAdsByInventoryReferenceRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkDeleteAdsByInventoryReferenceResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).bulk_delete_ads_by_inventory_reference.post(body, request_configuration=config),
        )

    async def bulk_delete_ads_by_listing_id(
        self,
        campaign_id: str,
        body: "BulkDeleteAdRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkDeleteAdResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).bulk_delete_ads_by_listing_id.post(body, request_configuration=config),
        )

    async def bulk_update_ads_bid_by_inventory_reference(
        self,
        campaign_id: str,
        body: "BulkCreateAdsByInventoryReferenceRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkUpdateAdsByInventoryReferenceResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).bulk_update_ads_bid_by_inventory_reference.post(body, request_configuration=config),
        )

    async def bulk_update_ads_bid_by_listing_id(
        self,
        campaign_id: str,
        body: "BulkCreateAdRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkAdUpdateResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).bulk_update_ads_bid_by_listing_id.post(body, request_configuration=config),
        )

    async def bulk_update_ads_status(
        self,
        campaign_id: str,
        body: "BulkUpdateAdStatusRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkAdUpdateStatusResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).bulk_update_ads_status.post(body, request_configuration=config),
        )

    async def bulk_update_ads_status_by_listing_id(
        self,
        campaign_id: str,
        body: "BulkUpdateAdStatusByListingIdRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkAdUpdateStatusByListingIdResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).bulk_update_ads_status_by_listing_id.post(body, request_configuration=config),
        )

    async def get_ads(
        self,
        campaign_id: str,
        *,
        ad_group_ids: Optional[str] = None,
        ad_status: Optional["GetAd_statusQueryParameterType"] = None,
        limit: Optional[str] = None,
        listing_ids: Optional[str] = None,
        offset: Optional[str] = None,
        fieldgroups: Optional["GetFieldgroupsQueryParameterTypeGetFieldgroupsQueryParameterType"] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["AdPagedCollectionResponse"]:
        query_parameters = AdRequestBuilder.AdRequestBuilderGetQueryParameters(ad_group_ids=ad_group_ids, ad_status=ad_status, limit=limit, listing_ids=listing_ids, offset=offset, fieldgroups=fieldgroups)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).ad.get(request_configuration=config),
        )

    async def create_ad_by_listing_id(
        self,
        campaign_id: str,
        body: "CreateAdRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).ad.post(body, request_configuration=config),
        )
        return None

    async def create_ads_by_inventory_reference(
        self,
        campaign_id: str,
        body: "CreateAdsByInventoryReferenceRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["AdReferences"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).create_ads_by_inventory_reference.post(body, request_configuration=config),
        )

    async def get_ad(
        self,
        ad_id: str,
        campaign_id: str,
        *,
        fieldgroups: Optional["GetFieldgroupsQueryParameterTypeGetFieldgroupsQueryParameterType2"] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Ad"]:
        query_parameters = WithAd_ItemRequestBuilder.WithAd_ItemRequestBuilderGetQueryParameters(fieldgroups=fieldgroups)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).ad.by_ad_id(ad_id).get(request_configuration=config),
        )

    async def delete_ad(
        self,
        ad_id: str,
        campaign_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).ad.by_ad_id(ad_id).delete(request_configuration=config),
        )
        return None

    async def delete_ads_by_inventory_reference(
        self,
        campaign_id: str,
        body: "DeleteAdsByInventoryReferenceRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["AdIds"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).delete_ads_by_inventory_reference.post(body, request_configuration=config),
        )

    async def get_ads_by_inventory_reference(
        self,
        campaign_id: str,
        *,
        inventory_reference_id: Optional[str] = None,
        inventory_reference_type: Optional["GetInventory_reference_typeQueryParameterTypeGetInventoryReferenceTypeQueryParameterType2"] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Ads"]:
        query_parameters = Get_ads_by_inventory_referenceRequestBuilder.Get_ads_by_inventory_referenceRequestBuilderGetQueryParameters(inventory_reference_id=inventory_reference_id, inventory_reference_type=inventory_reference_type)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).get_ads_by_inventory_reference.get(request_configuration=config),
        )

    async def update_bid(
        self,
        ad_id: str,
        campaign_id: str,
        body: "UpdateBidPercentageRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).ad.by_ad_id(ad_id).update_bid.post(body, request_configuration=config),
        )
        return None

    async def get_ad_groups(
        self,
        campaign_id: str,
        *,
        ad_group_status: Optional["GetAd_group_statusQueryParameterType"] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["AdGroupPagedCollectionResponse"]:
        query_parameters = Ad_groupRequestBuilder.Ad_groupRequestBuilderGetQueryParameters(ad_group_status=ad_group_status, limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).ad_group.get(request_configuration=config),
        )

    async def create_ad_group(
        self,
        campaign_id: str,
        body: "CreateAdGroupRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).ad_group.post(body, request_configuration=config),
        )
        return None

    async def get_ad_group(
        self,
        ad_group_id: str,
        campaign_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["AdGroup"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).ad_group.by_ad_group_id(ad_group_id).get(request_configuration=config),
        )

    async def update_ad_group(
        self,
        ad_group_id: str,
        campaign_id: str,
        body: "UpdateAdGroupRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).ad_group.by_ad_group_id(ad_group_id).put(body, request_configuration=config),
        )
        return None

    async def suggest_bids(
        self,
        ad_group_id: str,
        campaign_id: str,
        body: "TargetedBidRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["TargetedBidsPagedCollection"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).ad_group.by_ad_group_id(ad_group_id).suggest_bids.post(body, request_configuration=config),
        )

    async def suggest_keywords(
        self,
        ad_group_id: str,
        campaign_id: str,
        body: "TargetedKeywordRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["TargetedKeywordsPagedCollection"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).ad_group.by_ad_group_id(ad_group_id).suggest_keywords.post(body, request_configuration=config),
        )

    async def clone_campaign(
        self,
        campaign_id: str,
        body: "CloneCampaignRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).clone.post(body, request_configuration=config),
        )
        return None

    async def get_campaigns(
        self,
        *,
        campaign_name: Optional[str] = None,
        campaign_status: Optional["GetCampaign_statusQueryParameterType"] = None,
        campaign_targeting_types: Optional["GetCampaign_targeting_typesQueryParameterType"] = None,
        channels: Optional["GetChannelsQueryParameterType"] = None,
        end_date_range: Optional[str] = None,
        funding_strategy: Optional["GetFunding_strategyQueryParameterType"] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        start_date_range: Optional[str] = None,
        marketplace_id: Optional["MarketplaceIdEnum"] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CampaignPagedCollectionResponse"]:
        query_parameters = Ad_campaignRequestBuilder.Ad_campaignRequestBuilderGetQueryParameters(campaign_name=campaign_name, campaign_status=campaign_status, campaign_targeting_types=campaign_targeting_types, channels=channels, end_date_range=end_date_range, funding_strategy=funding_strategy, limit=limit, offset=offset, start_date_range=start_date_range, marketplace_id=marketplace_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.get(request_configuration=config),
        )

    async def create_campaign(
        self,
        body: "CreateCampaignRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.post(body, request_configuration=config),
        )
        return None

    async def get_campaign(
        self,
        campaign_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Campaign"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).get(request_configuration=config),
        )

    async def delete_campaign(
        self,
        campaign_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).delete(request_configuration=config),
        )
        return None

    async def end_campaign(
        self,
        campaign_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).end.post(request_configuration=config),
        )
        return None

    async def find_campaign_by_ad_reference(
        self,
        *,
        inventory_reference_id: Optional[str] = None,
        inventory_reference_type: Optional["GetInventory_reference_typeQueryParameterTypeGetInventoryReferenceTypeQueryParameterType"] = None,
        listing_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Campaigns"]:
        query_parameters = Find_campaign_by_ad_referenceRequestBuilder.Find_campaign_by_ad_referenceRequestBuilderGetQueryParameters(inventory_reference_id=inventory_reference_id, inventory_reference_type=inventory_reference_type, listing_id=listing_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.find_campaign_by_ad_reference.get(request_configuration=config),
        )

    async def get_campaign_by_name(
        self,
        *,
        campaign_name: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Campaign"]:
        query_parameters = Get_campaign_by_nameRequestBuilder.Get_campaign_by_nameRequestBuilderGetQueryParameters(campaign_name=campaign_name)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.get_campaign_by_name.get(request_configuration=config),
        )

    async def pause_campaign(
        self,
        campaign_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).pause.post(request_configuration=config),
        )
        return None

    async def resume_campaign(
        self,
        campaign_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).resume.post(request_configuration=config),
        )
        return None

    async def suggest_budget(
        self,
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SuggestBudgetResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.suggest_budget.get(request_configuration=config),
        )

    async def suggest_items(
        self,
        campaign_id: str,
        *,
        category_ids: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["TargetedAdsPagedCollection"]:
        query_parameters = Suggest_itemsRequestBuilder.Suggest_itemsRequestBuilderGetQueryParameters(category_ids=category_ids, limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).suggest_items.get(request_configuration=config),
        )

    async def suggest_max_cpc(
        self,
        body: "SuggestMaxCpcRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SuggestMaxCpcResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.suggest_max_cpc.post(body, request_configuration=config),
        )

    async def update_ad_rate_strategy(
        self,
        campaign_id: str,
        body: "UpdateAdrateStrategyRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).update_ad_rate_strategy.post(body, request_configuration=config),
        )
        return None

    async def update_bidding_strategy(
        self,
        campaign_id: str,
        body: "UpdateBiddingStrategyRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).update_bidding_strategy.post(body, request_configuration=config),
        )
        return None

    async def update_campaign_budget(
        self,
        campaign_id: str,
        body: "UpdateCampaignBudgetRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).update_campaign_budget.post(body, request_configuration=config),
        )
        return None

    async def update_campaign_identification(
        self,
        campaign_id: str,
        body: "UpdateCampaignIdentificationRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).update_campaign_identification.post(body, request_configuration=config),
        )
        return None

    async def bulk_create_keyword(
        self,
        campaign_id: str,
        body: "BulkCreateKeywordRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkCreateKeywordResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).bulk_create_keyword.post(body, request_configuration=config),
        )

    async def bulk_update_keyword(
        self,
        campaign_id: str,
        body: "BulkUpdateKeywordRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkUpdateKeywordResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).bulk_update_keyword.post(body, request_configuration=config),
        )

    async def get_keywords(
        self,
        campaign_id: str,
        *,
        ad_group_ids: Optional[str] = None,
        keyword_status: Optional["GetKeyword_statusQueryParameterType"] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["KeywordPagedCollectionResponse"]:
        query_parameters = KeywordRequestBuilder.KeywordRequestBuilderGetQueryParameters(ad_group_ids=ad_group_ids, keyword_status=keyword_status, limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).keyword.get(request_configuration=config),
        )

    async def create_keyword(
        self,
        campaign_id: str,
        body: "CreateKeywordRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).keyword.post(body, request_configuration=config),
        )
        return None

    async def get_keyword(
        self,
        campaign_id: str,
        keyword_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Keyword"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).keyword.by_keyword_id(keyword_id).get(request_configuration=config),
        )

    async def update_keyword(
        self,
        campaign_id: str,
        keyword_id: str,
        body: "UpdateKeywordRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["UpdateKeywordResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).keyword.by_keyword_id(keyword_id).put(body, request_configuration=config),
        )

    async def bulk_create_negative_keyword(
        self,
        body: "BulkCreateNegativeKeywordRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkCreateNegativeKeywordResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.bulk_create_negative_keyword.post(body, request_configuration=config),
        )

    async def bulk_update_negative_keyword(
        self,
        body: "BulkUpdateNegativeKeywordRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkUpdateNegativeKeywordResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.bulk_update_negative_keyword.post(body, request_configuration=config),
        )

    async def get_negative_keywords(
        self,
        *,
        ad_group_ids: Optional[str] = None,
        campaign_ids: Optional[str] = None,
        limit: Optional[str] = None,
        negative_keyword_status: Optional["GetNegative_keyword_statusQueryParameterType"] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["NegativeKeywordPagedCollectionResponse"]:
        query_parameters = Negative_keywordRequestBuilder.Negative_keywordRequestBuilderGetQueryParameters(ad_group_ids=ad_group_ids, campaign_ids=campaign_ids, limit=limit, negative_keyword_status=negative_keyword_status, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.negative_keyword.get(request_configuration=config),
        )

    async def create_negative_keyword(
        self,
        body: "CreateNegativeKeywordRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.negative_keyword.post(body, request_configuration=config),
        )
        return None

    async def get_negative_keyword(
        self,
        negative_keyword_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["NegativeKeyword"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.negative_keyword.by_negative_keyword_id(negative_keyword_id).get(request_configuration=config),
        )

    async def update_negative_keyword(
        self,
        negative_keyword_id: str,
        body: "UpdateNegativeKeywordRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.negative_keyword.by_negative_keyword_id(negative_keyword_id).put(body, request_configuration=config),
        )
        return None

    async def get_report(
        self,
        report_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_report.by_report_id(report_id).get(request_configuration=config),
        )
        return None

    async def get_report_metadata(
        self,
        *,
        funding_model: Optional[str] = None,
        channel: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ReportMetadatas"]:
        query_parameters = Ad_report_metadataRequestBuilder.Ad_report_metadataRequestBuilderGetQueryParameters(funding_model=funding_model, channel=channel)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_report_metadata.get(request_configuration=config),
        )

    async def get_report_metadata_for_report_type(
        self,
        report_type: str,
        *,
        funding_model: Optional[str] = None,
        channel: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ReportMetadata"]:
        query_parameters = WithReport_typeItemRequestBuilder.WithReport_typeItemRequestBuilderGetQueryParameters(funding_model=funding_model, channel=channel)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_report_metadata.by_report_type(report_type).get(request_configuration=config),
        )

    async def get_report_tasks(
        self,
        *,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        report_task_statuses: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ReportTaskPagedCollection"]:
        query_parameters = Ad_report_taskRequestBuilder.Ad_report_taskRequestBuilderGetQueryParameters(limit=limit, offset=offset, report_task_statuses=report_task_statuses)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_report_task.get(request_configuration=config),
        )

    async def create_report_task(
        self,
        body: "CreateReportTask",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Error"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_report_task.post(body, request_configuration=config),
        )

    async def get_report_task(
        self,
        report_task_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ReportTask"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_report_task.by_report_task_id(report_task_id).get(request_configuration=config),
        )

    async def delete_report_task(
        self,
        report_task_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.ad_report_task.by_report_task_id(report_task_id).delete(request_configuration=config),
        )
        return None

    async def create_item_price_markdown_promotion(
        self,
        body: "ItemPriceMarkdown",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.item_price_markdown.post(body, request_configuration=config),
        )
        return None

    async def get_item_price_markdown_promotion(
        self,
        promotion_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ItemPriceMarkdown"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.item_price_markdown.by_promotion_id(promotion_id).get(request_configuration=config),
        )

    async def update_item_price_markdown_promotion(
        self,
        promotion_id: str,
        body: "ItemPriceMarkdown",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BaseResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.item_price_markdown.by_promotion_id(promotion_id).put(body, request_configuration=config),
        )

    async def delete_item_price_markdown_promotion(
        self,
        promotion_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.item_price_markdown.by_promotion_id(promotion_id).delete(request_configuration=config),
        )
        return None

    async def create_item_promotion(
        self,
        body: "ItemPromotion",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BaseResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.item_promotion.post(body, request_configuration=config),
        )

    async def get_item_promotion(
        self,
        promotion_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ItemPromotionResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.item_promotion.by_promotion_id(promotion_id).get(request_configuration=config),
        )

    async def update_item_promotion(
        self,
        promotion_id: str,
        body: "ItemPromotion",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BaseResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.item_promotion.by_promotion_id(promotion_id).put(body, request_configuration=config),
        )

    async def delete_item_promotion(
        self,
        promotion_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.item_promotion.by_promotion_id(promotion_id).delete(request_configuration=config),
        )
        return None

    async def get_listing_set(
        self,
        promotion_id: str,
        *,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        q: Optional[str] = None,
        sort: Optional[str] = None,
        status: Optional["ItemMarkdownStatusEnum"] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ItemsPagedCollection"]:
        query_parameters = Get_listing_setRequestBuilder.Get_listing_setRequestBuilderGetQueryParameters(limit=limit, offset=offset, q=q, sort=sort, status=status)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.promotion.by_promotion_id(promotion_id).get_listing_set.get(request_configuration=config),
        )

    async def get_promotions(
        self,
        *,
        limit: Optional[str] = None,
        marketplace_id: Optional[str] = None,
        offset: Optional[str] = None,
        promotion_status: Optional[str] = None,
        promotion_type: Optional[str] = None,
        q: Optional[str] = None,
        sort: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PromotionsPagedCollection"]:
        query_parameters = PromotionRequestBuilder.PromotionRequestBuilderGetQueryParameters(limit=limit, marketplace_id=marketplace_id, offset=offset, promotion_status=promotion_status, promotion_type=promotion_type, q=q, sort=sort)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.promotion.get(request_configuration=config),
        )

    async def pause_promotion(
        self,
        promotion_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.promotion.by_promotion_id(promotion_id).pause.post(request_configuration=config),
        )
        return None

    async def resume_promotion(
        self,
        promotion_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.promotion.by_promotion_id(promotion_id).resume.post(request_configuration=config),
        )
        return None

    async def get_promotion_reports(
        self,
        *,
        limit: Optional[str] = None,
        marketplace_id: Optional[str] = None,
        offset: Optional[str] = None,
        promotion_status: Optional[str] = None,
        promotion_type: Optional[str] = None,
        q: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PromotionsReportPagedCollection"]:
        query_parameters = Promotion_reportRequestBuilder.Promotion_reportRequestBuilderGetQueryParameters(limit=limit, marketplace_id=marketplace_id, offset=offset, promotion_status=promotion_status, promotion_type=promotion_type, q=q)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.promotion_report.get(request_configuration=config),
        )

    async def get_promotion_summary_report(
        self,
        *,
        marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SummaryReportResponse"]:
        query_parameters = Promotion_summary_reportRequestBuilder.Promotion_summary_reportRequestBuilderGetQueryParameters(marketplace_id=marketplace_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.promotion_summary_report.get(request_configuration=config),
        )

    async def get_email_campaigns(
        self,
        *,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        q: Optional[str] = None,
        sort: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetEmailCampaignsResponse"]:
        query_parameters = Email_campaignRequestBuilder.Email_campaignRequestBuilderGetQueryParameters(limit=limit, offset=offset, q=q, sort=sort)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.email_campaign.get(request_configuration=config),
        )

    async def create_email_campaign(
        self,
        body: "CreateEmailCampaignRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CreateEmailCampaignResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.email_campaign.post(body, request_configuration=config),
        )

    async def get_email_campaign(
        self,
        email_campaign_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetEmailCampaignResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.email_campaign.by_email_campaign_id(email_campaign_id).get(request_configuration=config),
        )

    async def update_email_campaign(
        self,
        email_campaign_id: str,
        body: "UpdateCampaignRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["UpdateEmailCampaignResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.email_campaign.by_email_campaign_id(email_campaign_id).put(body, request_configuration=config),
        )

    async def delete_email_campaign(
        self,
        email_campaign_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["DeleteEmailCampaignResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.email_campaign.by_email_campaign_id(email_campaign_id).delete(request_configuration=config),
        )

    async def get_audiences(
        self,
        *,
        email_campaign_type: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetEmailCampaignAudiencesResponse"]:
        query_parameters = AudienceRequestBuilder.AudienceRequestBuilderGetQueryParameters(email_campaign_type=email_campaign_type, limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.email_campaign.audience.get(request_configuration=config),
        )

    async def get_email_preview(
        self,
        email_campaign_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetEmailPreviewResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.email_campaign.by_email_campaign_id(email_campaign_id).email_preview.get(request_configuration=config),
        )

    async def get_email_report(
        self,
        *,
        end_date: Optional[str] = None,
        start_date: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetEmailReportResponse"]:
        query_parameters = ReportRequestBuilder.ReportRequestBuilderGetQueryParameters(end_date=end_date, start_date=start_date)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.email_campaign.report.get(request_configuration=config),
        )

    async def upsert_video_ads_preferences(
        self,
        campaign_id: str,
        body: "UpsertVideoAdsPreferencesRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["UpsertVideoAdsPreferencesResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).upsert_video_ads_preferences.put(body, request_configuration=config),
        )

    async def bulk_upsert_video_ads_preferences(
        self,
        campaign_id: str,
        body: "BulkUpsertVideoAdsPreferencesRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkUpsertVideoAdsPreferencesResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.ad_campaign.by_campaign_id(campaign_id).bulk_upsert_video_ads_preferences.put(body, request_configuration=config),
        )

    async def get_seller_promotional_offers(
        self,
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SellerPromotionalOffersResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.seller_promotional_offers.get(request_configuration=config),
        )

    async def activate_promotion(
        self,
        body: "PromotionSignUpRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PromotionSignUpResponse"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        if accept_language is not None:
            extra_headers["Accept-Language"] = accept_language
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.seller_promotional_offers.activate_promotion.post(body, request_configuration=config),
        )

