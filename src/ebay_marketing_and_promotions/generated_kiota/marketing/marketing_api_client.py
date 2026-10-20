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
from kiota_abstractions.api_client_builder import enable_backing_store_for_serialization_writer_factory, register_default_deserializer, register_default_serializer
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.serialization import ParseNodeFactoryRegistry, SerializationWriterFactoryRegistry
from kiota_serialization_form.form_parse_node_factory import FormParseNodeFactory
from kiota_serialization_form.form_serialization_writer_factory import FormSerializationWriterFactory
from kiota_serialization_json.json_parse_node_factory import JsonParseNodeFactory
from kiota_serialization_json.json_serialization_writer_factory import JsonSerializationWriterFactory
from kiota_serialization_multipart.multipart_serialization_writer_factory import MultipartSerializationWriterFactory
from kiota_serialization_text.text_parse_node_factory import TextParseNodeFactory
from kiota_serialization_text.text_serialization_writer_factory import TextSerializationWriterFactory
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .ad_campaign.ad_campaign_request_builder import Ad_campaignRequestBuilder
    from .ad_report.ad_report_request_builder import Ad_reportRequestBuilder
    from .ad_report_metadata.ad_report_metadata_request_builder import Ad_report_metadataRequestBuilder
    from .ad_report_task.ad_report_task_request_builder import Ad_report_taskRequestBuilder
    from .bulk_create_negative_keyword.bulk_create_negative_keyword_request_builder import Bulk_create_negative_keywordRequestBuilder
    from .bulk_update_negative_keyword.bulk_update_negative_keyword_request_builder import Bulk_update_negative_keywordRequestBuilder
    from .email_campaign.email_campaign_request_builder import Email_campaignRequestBuilder
    from .item_price_markdown.item_price_markdown_request_builder import Item_price_markdownRequestBuilder
    from .item_promotion.item_promotion_request_builder import Item_promotionRequestBuilder
    from .negative_keyword.negative_keyword_request_builder import Negative_keywordRequestBuilder
    from .promotion.promotion_request_builder import PromotionRequestBuilder
    from .promotion_report.promotion_report_request_builder import Promotion_reportRequestBuilder
    from .promotion_summary_report.promotion_summary_report_request_builder import Promotion_summary_reportRequestBuilder
    from .seller_promotional_offers.seller_promotional_offers_request_builder import Seller_promotional_offersRequestBuilder

class MarketingApiClient(BaseRequestBuilder):
    """
    The main entry point of the SDK, exposes the configuration and the fluent API.
    """
    def __init__(self,request_adapter: RequestAdapter) -> None:
        """
        Instantiates a new MarketingApiClient and sets the default values.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        if request_adapter is None:
            raise TypeError("request_adapter cannot be null.")
        super().__init__(request_adapter, "{+baseurl}", None)
        register_default_serializer(JsonSerializationWriterFactory)
        register_default_serializer(TextSerializationWriterFactory)
        register_default_serializer(FormSerializationWriterFactory)
        register_default_serializer(MultipartSerializationWriterFactory)
        register_default_deserializer(JsonParseNodeFactory)
        register_default_deserializer(TextParseNodeFactory)
        register_default_deserializer(FormParseNodeFactory)
        if not self.request_adapter.base_url:
            self.request_adapter.base_url = "https://api.ebay.com{basePath}"
        self.path_parameters["base_url"] = self.request_adapter.base_url
    
    @property
    def ad_campaign(self) -> Ad_campaignRequestBuilder:
        """
        The ad_campaign property
        """
        from .ad_campaign.ad_campaign_request_builder import Ad_campaignRequestBuilder

        return Ad_campaignRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def ad_report(self) -> Ad_reportRequestBuilder:
        """
        The ad_report property
        """
        from .ad_report.ad_report_request_builder import Ad_reportRequestBuilder

        return Ad_reportRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def ad_report_metadata(self) -> Ad_report_metadataRequestBuilder:
        """
        The ad_report_metadata property
        """
        from .ad_report_metadata.ad_report_metadata_request_builder import Ad_report_metadataRequestBuilder

        return Ad_report_metadataRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def ad_report_task(self) -> Ad_report_taskRequestBuilder:
        """
        The ad_report_task property
        """
        from .ad_report_task.ad_report_task_request_builder import Ad_report_taskRequestBuilder

        return Ad_report_taskRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_create_negative_keyword(self) -> Bulk_create_negative_keywordRequestBuilder:
        """
        The bulk_create_negative_keyword property
        """
        from .bulk_create_negative_keyword.bulk_create_negative_keyword_request_builder import Bulk_create_negative_keywordRequestBuilder

        return Bulk_create_negative_keywordRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_update_negative_keyword(self) -> Bulk_update_negative_keywordRequestBuilder:
        """
        The bulk_update_negative_keyword property
        """
        from .bulk_update_negative_keyword.bulk_update_negative_keyword_request_builder import Bulk_update_negative_keywordRequestBuilder

        return Bulk_update_negative_keywordRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def email_campaign(self) -> Email_campaignRequestBuilder:
        """
        The email_campaign property
        """
        from .email_campaign.email_campaign_request_builder import Email_campaignRequestBuilder

        return Email_campaignRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def item_price_markdown(self) -> Item_price_markdownRequestBuilder:
        """
        The item_price_markdown property
        """
        from .item_price_markdown.item_price_markdown_request_builder import Item_price_markdownRequestBuilder

        return Item_price_markdownRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def item_promotion(self) -> Item_promotionRequestBuilder:
        """
        The item_promotion property
        """
        from .item_promotion.item_promotion_request_builder import Item_promotionRequestBuilder

        return Item_promotionRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def negative_keyword(self) -> Negative_keywordRequestBuilder:
        """
        The negative_keyword property
        """
        from .negative_keyword.negative_keyword_request_builder import Negative_keywordRequestBuilder

        return Negative_keywordRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def promotion(self) -> PromotionRequestBuilder:
        """
        The promotion property
        """
        from .promotion.promotion_request_builder import PromotionRequestBuilder

        return PromotionRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def promotion_report(self) -> Promotion_reportRequestBuilder:
        """
        The promotion_report property
        """
        from .promotion_report.promotion_report_request_builder import Promotion_reportRequestBuilder

        return Promotion_reportRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def promotion_summary_report(self) -> Promotion_summary_reportRequestBuilder:
        """
        The promotion_summary_report property
        """
        from .promotion_summary_report.promotion_summary_report_request_builder import Promotion_summary_reportRequestBuilder

        return Promotion_summary_reportRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def seller_promotional_offers(self) -> Seller_promotional_offersRequestBuilder:
        """
        Seller promotional offers
        """
        from .seller_promotional_offers.seller_promotional_offers_request_builder import Seller_promotional_offersRequestBuilder

        return Seller_promotional_offersRequestBuilder(self.request_adapter, self.path_parameters)
    

