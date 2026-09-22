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
    from .campaign_type_enum import CampaignTypeEnum
    from .category_type_enum import CategoryTypeEnum
    from .item_select_mode_enum import ItemSelectModeEnum
    from .item_sort_enum import ItemSortEnum
    from .price_range import PriceRange
    from .promotion_select_mode_enum import PromotionSelectModeEnum

@dataclass
class CreateEmailCampaignRequest(AdditionalDataHolder, Parsable):
    """
    This type defines the <b>createEmailCampaign</b> request payload.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # An array of audience codes for the audiences of the email campaign. At least one audience code is required. There is no upper limit to the number of audience codes.<br><br>To retrieve seller audiences, call <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getaudiences">getAudiences</a>. Use the <b>code</b> values in the response to populate <b>audienceCodes</b>.
    audience_codes: Optional[list[str]] = None
    # The unique identifier of either an eBay category or a store category.<br><br>This field is used if a seller wants to apply an email campaign to a specific eBay category or store category. The <b>categoryType</b> determines whether the <b>categoryId</b> value is an eBay category or store category.<br><br>Use the <a href="/api-docs/commerce/taxonomy/overview.html"  target="_blank">Taxonomy API</a> to retrieve eBay categories. To retrieve seller store categories, use the <a href="https://developer.ebay.com/devzone/xml/docs/reference/ebay/GetStore.html" target="_blank">getStore</a> call. Use the <b>categoryId</b> value of the desired category from the results as the value in the request.<br><br><b>itemSelectMode</b> must be set to <code>AUTO</code> in order to use a category ID.
    category_id: Optional[str] = None
    # This field must be set when applying an email campaign to a specific eBay category or store category. The enumeration value used indicates which type of category the <b>categoryId</b> belongs to.
    category_type: Optional[CategoryTypeEnum] = None
    # The email campaign type of the email campaign being created. There are six <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.campaigntypeenum">email campaigns</a> that a user can create:<ul><li><code>WELCOME</code> - an email sent automatically to new subscribers.</li><li><code>ITEM_SHOWCASE</code> - an email featuring new products & collections that the seller wants to highlight.</li><li><code>COUPON</code> - an email containing a coupon code and up to 4 items that this coupon can be applied to.</li><li><code>ORDER_DISCOUNT</code> - an email containing an order discount and up to 10 items that this discount can be applied to.</li><li><code>SALE_EVENT</code> - an email about a sale event and up to 10 items that the sale can be applied to.</li><li><code>VOLUME_PRICING</code> - an email containing up to 10 items that are eligible for volume pricing.</li></ul><br><span class="tablenote"><b>Note:</b> <b>emailCampaignType</b> cannot be updated once the email campaign is created.</span>
    email_campaign_type: Optional[CampaignTypeEnum] = None
    # An array of unique identifiers for the listings displayed in an email campaign. Used if the seller wishes to select the eBay listings in the email campaign rather than have eBay automatically select them. <br><br>Call <a href="/DevZone/XML/docs/Reference/eBay/GetSellerList.html#GetSellerList">getSellerList</a> to retrieve all seller listings. Each <b>Item</b> result contains an <b>ItemID</b> value. Use this value in <b>itemIds</b> to feature that listing.<br><br>The maximum number of <b>itemIds</b> for the <code>COUPON</code> campaign type is 4, and for every other campaign type is 10<br><br><b>itemSelectMode</b> must be set to <code>MANUAL</code> in order to use this field.
    item_ids: Optional[list[str]] = None
    # Determines whether listings featured in an email campaign are selected by the seller or by eBay.<br><br>If <b>itemSelectMode</b> is set to <code>AUTO</code>, eBay automatically choses listings based on values set for <b>sort</b>, <b>categoryType</b>, <b>categoryId</b>, and <b>priceRange</b>.<br><br>If <b>itemSelectMode</b> is set to <code>MANUAL</code>, listings are set by the seller by populating the <b>itemIds</b> array.<br><br><span class="tablenote"><b>Note: </b><b>itemSelectMode</b> is always set to <code>AUTO</code> for <code>WELCOME</code> email campaigns.</span>
    item_select_mode: Optional[ItemSelectModeEnum] = None
    # The body of the email campaign. Accepts HTML and CSS.<br><br><b>Max length:</b> 1000
    personalized_message: Optional[str] = None
    # This container is used if the seller wants to apply the email campaign to listings based on a price range.<br><br>The <b>priceRange</b> container consists of the <b>currency</b>, <b>gte</b>, and <b>lte</b> fields.<br><br> "gte" stands for "greater than or equal to" and "lte" stands for "less than or equal to". Either <b>gte</b>, <b>lte</b>, or both must be used.<br><br><b>currency</b> is a required field if including a price range. One of the three-digit currency codes from <b>CurrencyCodeEnum</b> must be specified.<br><br><span class="tablenote"><b>Note: </b>Use this object when the <b>itemSelectMode</b> is set to <code>AUTO</code>.</span>
    price_range: Optional[PriceRange] = None
    # The unique identifier of the discount used for an email campaign if the <b>emailCampaignType</b> is set to <code>COUPON</code>, <code>SALE_EVENT</code>, or <code>ORDER_DISCOUNT</code>. <b>promotionSelectModeEnum</b> must set to <code>MANUAL</code> if a discount is selected.<br><br>Call <a href="/develop/api/sell/marketing_api#sell-marketing_api-promotion-getpromotions">getPromotions</a> to retrieve a list of the seller's discounts. Use the <b>promotionId</b> from an individual <b>PromotionDetail</b> in the result to populate the request.
    promotion_id: Optional[str] = None
    # The selection mode for the discount used if the <b>emailCampaignType</b> is set to <code>COUPON</code>, <code>SALE_EVENT</code>, or <code>ORDER_DISCOUNT</code>.<br><br>If <b>promotionSelectModeEnum</b> is set to <code>AUTO</code>, eBay will choose the discount to include in the email campaign. If set to <code>MANUAL</code>, the seller must specify the discount in the <b>promotionId</b> field.
    promotion_select_mode_enum: Optional[PromotionSelectModeEnum] = None
    # The date and time that the email campaign newsletter will be sent, given in UTC format. Example: 2023-05-20T03:13:35Z<br><br>This field should be used if the seller wishes to send the email campaign on a future date. If no <b>scheduleDate</b> is set, the email campaign will send once it is created or updated.
    schedule_date: Optional[str] = None
    # The sort rule is used to display the listings featured in the email campaign.<br><br>Sort rules are only used if <b>itemSelectMode</b> is set to <code>AUTO</code>. If <b>itemSelectMode</b> is <code>MANUAL</code>, listings are displayed in the order in which they are listed in the <b>itemIds</b> array. The following sort rules are available:<ul><li><code>ENDING_FIRST</code> displays listings by ending date, from soonest to latest.</li><li><code>LOWEST_PRICED</code> displays listings by price, from lowest to highest.</li><li><code>HIGHEST_PRICED</code> displays listings by price, from highest to lowest.</li><li><code>NEWLY_LISTED</code> displays listings by date listed, with the newest first.</li></ul><br><br>The default sort rule is <code>NEWLY_LISTED</code>.
    sort: Optional[ItemSortEnum] = None
    # The subject line of the email campaign.<br><br><b>Max length:</b> 70
    subject: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateEmailCampaignRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateEmailCampaignRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateEmailCampaignRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .campaign_type_enum import CampaignTypeEnum
        from .category_type_enum import CategoryTypeEnum
        from .item_select_mode_enum import ItemSelectModeEnum
        from .item_sort_enum import ItemSortEnum
        from .price_range import PriceRange
        from .promotion_select_mode_enum import PromotionSelectModeEnum

        from .campaign_type_enum import CampaignTypeEnum
        from .category_type_enum import CategoryTypeEnum
        from .item_select_mode_enum import ItemSelectModeEnum
        from .item_sort_enum import ItemSortEnum
        from .price_range import PriceRange
        from .promotion_select_mode_enum import PromotionSelectModeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "audienceCodes": lambda n : setattr(self, 'audience_codes', n.get_collection_of_primitive_values(str)),
            "categoryId": lambda n : setattr(self, 'category_id', n.get_str_value()),
            "categoryType": lambda n : setattr(self, 'category_type', n.get_enum_value(CategoryTypeEnum)),
            "emailCampaignType": lambda n : setattr(self, 'email_campaign_type', n.get_enum_value(CampaignTypeEnum)),
            "itemIds": lambda n : setattr(self, 'item_ids', n.get_collection_of_primitive_values(str)),
            "itemSelectMode": lambda n : setattr(self, 'item_select_mode', n.get_enum_value(ItemSelectModeEnum)),
            "personalizedMessage": lambda n : setattr(self, 'personalized_message', n.get_str_value()),
            "priceRange": lambda n : setattr(self, 'price_range', n.get_object_value(PriceRange)),
            "promotionId": lambda n : setattr(self, 'promotion_id', n.get_str_value()),
            "promotionSelectModeEnum": lambda n : setattr(self, 'promotion_select_mode_enum', n.get_enum_value(PromotionSelectModeEnum)),
            "scheduleDate": lambda n : setattr(self, 'schedule_date', n.get_str_value()),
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
        writer.write_collection_of_primitive_values("audienceCodes", self.audience_codes)
        writer.write_str_value("categoryId", self.category_id)
        writer.write_enum_value("categoryType", self.category_type)
        writer.write_enum_value("emailCampaignType", self.email_campaign_type)
        writer.write_collection_of_primitive_values("itemIds", self.item_ids)
        writer.write_enum_value("itemSelectMode", self.item_select_mode)
        writer.write_str_value("personalizedMessage", self.personalized_message)
        writer.write_object_value("priceRange", self.price_range)
        writer.write_str_value("promotionId", self.promotion_id)
        writer.write_enum_value("promotionSelectModeEnum", self.promotion_select_mode_enum)
        writer.write_str_value("scheduleDate", self.schedule_date)
        writer.write_enum_value("sort", self.sort)
        writer.write_str_value("subject", self.subject)
        writer.write_additional_data_value(self.additional_data)
    

