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
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .campaign_audience import CampaignAudience
    from .campaign_type_enum import CampaignTypeEnum
    from .category_type_enum import CategoryTypeEnum
    from .email_campaign_status_enum import EmailCampaignStatusEnum
    from .item_select_mode_enum import ItemSelectModeEnum
    from .item_sort_enum import ItemSortEnum
    from .price_range import PriceRange
    from .promotion_select_mode_enum import PromotionSelectModeEnum
    from .schedule_date_type_enum import ScheduleDateTypeEnum

@dataclass
class GetEmailCampaignResponse(AdditionalDataHolder, Parsable):
    """
    This type defines the response payload for the <b>getEmailCampaign</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # An array of one or more audiences associated with the email campaign.
    audiences: Optional[list[CampaignAudience]] = None
    # The unique identifier of an eBay category or an eBay store category. This field is returned if a seller has applied the email campaign to a specific category.<br><br>The <b>categoryType</b> value will indicate if the category ID is for an eBay category or an eBay store category.
    category_id: Optional[str] = None
    # The enumeration value returned here indicates if the <b>categoryId</b> value is the identifier of an eBay category or an eBay store category.<br><br>This field is returned if a seller has applied the email campaign to a specific category.
    category_type: Optional[CategoryTypeEnum] = None
    # The date and time that the email campaign was created, given in UTC format.
    creation_date: Optional[str] = None
    # The unique identifier of the email campaign.
    email_campaign_id: Optional[str] = None
    # The email campaign status. See <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.emailcampaignstatusenum">EmailCampaignStatusEnum</a> for a list of valid statuses.
    email_campaign_status: Optional[EmailCampaignStatusEnum] = None
    # The email campaign type. See <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.campaigntypeenum">CampaignTypeEnum</a> for valid email campaign types.
    email_campaign_type: Optional[CampaignTypeEnum] = None
    # The listing IDs of the items that were manually added to the email campaign.<br><br>Only listings added manually by the seller are returned. Returns a null array if no listings were added.
    item_ids: Optional[list[str]] = None
    # The mode used to select the items listed in the email campaign.
    item_select_mode: Optional[ItemSelectModeEnum] = None
    # The eBay marketplace where the email campaign is active. See <b>MarketplaceIdEnum</b> for a list of marketplace IDs.
    marketplace_id: Optional[str] = None
    # The date and time the email campaign was last modified, given in UTC format.
    modification_date: Optional[str] = None
    # The body of the email campaign sent to the audience.
    personalized_message: Optional[str] = None
    # The price range and currency set within the email campaign. This container will only return if a price range was set.
    price_range: Optional[PriceRange] = None
    # The ID of the discount that was assigned to the email campaign.
    promotion_id: Optional[str] = None
    # Indicates whether the listings that the discount was applied to were selected manually or automatically.<br><br>This field will only return if a discount was applied.
    promotion_select_mode: Optional[PromotionSelectModeEnum] = None
    # The date and time that the email campaign newsletter is scheduled to send, given in UTC format. This field is only returned if the seller set the start of the email campaign to a date in the future.
    schedule_date: Optional[str] = None
    # The schedule type of the email campaign. See <b>ScheduleDateTypeEnum</b>.
    schedule_date_type: Optional[ScheduleDateTypeEnum] = None
    # The date and time that the email campaign was sent, given in UTC format.
    sent_date: Optional[str] = None
    # The sort rule is used to display the items in the email campaign. If no sort rule was selected, the default will be <code>NEWLY_LISTED</code>.
    sort: Optional[ItemSortEnum] = None
    # The email campaign subject.
    subject: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetEmailCampaignResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetEmailCampaignResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetEmailCampaignResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .campaign_audience import CampaignAudience
        from .campaign_type_enum import CampaignTypeEnum
        from .category_type_enum import CategoryTypeEnum
        from .email_campaign_status_enum import EmailCampaignStatusEnum
        from .item_select_mode_enum import ItemSelectModeEnum
        from .item_sort_enum import ItemSortEnum
        from .price_range import PriceRange
        from .promotion_select_mode_enum import PromotionSelectModeEnum
        from .schedule_date_type_enum import ScheduleDateTypeEnum

        from .campaign_audience import CampaignAudience
        from .campaign_type_enum import CampaignTypeEnum
        from .category_type_enum import CategoryTypeEnum
        from .email_campaign_status_enum import EmailCampaignStatusEnum
        from .item_select_mode_enum import ItemSelectModeEnum
        from .item_sort_enum import ItemSortEnum
        from .price_range import PriceRange
        from .promotion_select_mode_enum import PromotionSelectModeEnum
        from .schedule_date_type_enum import ScheduleDateTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "audiences": lambda n : setattr(self, 'audiences', n.get_collection_of_object_values(CampaignAudience)),
            "categoryId": lambda n : setattr(self, 'category_id', n.get_str_value()),
            "categoryType": lambda n : setattr(self, 'category_type', n.get_enum_value(CategoryTypeEnum)),
            "creationDate": lambda n : setattr(self, 'creation_date', n.get_str_value()),
            "emailCampaignId": lambda n : setattr(self, 'email_campaign_id', n.get_str_value()),
            "emailCampaignStatus": lambda n : setattr(self, 'email_campaign_status', n.get_enum_value(EmailCampaignStatusEnum)),
            "emailCampaignType": lambda n : setattr(self, 'email_campaign_type', n.get_enum_value(CampaignTypeEnum)),
            "itemIds": lambda n : setattr(self, 'item_ids', n.get_collection_of_primitive_values(str)),
            "itemSelectMode": lambda n : setattr(self, 'item_select_mode', n.get_enum_value(ItemSelectModeEnum)),
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_str_value()),
            "modificationDate": lambda n : setattr(self, 'modification_date', n.get_str_value()),
            "personalizedMessage": lambda n : setattr(self, 'personalized_message', n.get_str_value()),
            "priceRange": lambda n : setattr(self, 'price_range', n.get_object_value(PriceRange)),
            "promotionId": lambda n : setattr(self, 'promotion_id', n.get_str_value()),
            "promotionSelectMode": lambda n : setattr(self, 'promotion_select_mode', n.get_enum_value(PromotionSelectModeEnum)),
            "scheduleDate": lambda n : setattr(self, 'schedule_date', n.get_str_value()),
            "scheduleDateType": lambda n : setattr(self, 'schedule_date_type', n.get_enum_value(ScheduleDateTypeEnum)),
            "sentDate": lambda n : setattr(self, 'sent_date', n.get_str_value()),
            "sort": lambda n : setattr(self, 'sort', n.get_enum_value(ItemSortEnum)),
            "subject": lambda n : setattr(self, 'subject', n.get_str_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_collection_of_object_values("audiences", self.audiences)
        writer.write_str_value("categoryId", self.category_id)
        writer.write_enum_value("categoryType", self.category_type)
        writer.write_str_value("creationDate", self.creation_date)
        writer.write_str_value("emailCampaignId", self.email_campaign_id)
        writer.write_enum_value("emailCampaignStatus", self.email_campaign_status)
        writer.write_enum_value("emailCampaignType", self.email_campaign_type)
        writer.write_collection_of_primitive_values("itemIds", self.item_ids)
        writer.write_enum_value("itemSelectMode", self.item_select_mode)
        writer.write_str_value("marketplaceId", self.marketplace_id)
        writer.write_str_value("modificationDate", self.modification_date)
        writer.write_str_value("personalizedMessage", self.personalized_message)
        writer.write_object_value("priceRange", self.price_range)
        writer.write_str_value("promotionId", self.promotion_id)
        writer.write_enum_value("promotionSelectMode", self.promotion_select_mode)
        writer.write_str_value("scheduleDate", self.schedule_date)
        writer.write_enum_value("scheduleDateType", self.schedule_date_type)
        writer.write_str_value("sentDate", self.sent_date)
        writer.write_enum_value("sort", self.sort)
        writer.write_str_value("subject", self.subject)
        writer.write_additional_data_value(self.additional_data)
    

