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
    from .amount import Amount
    from .item_markdown_status import ItemMarkdownStatus

@dataclass
class ListingDetail(AdditionalDataHolder, Parsable):
    """
    This type defines the fields that describe a listing that is in a discount.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The container that returns the current price of the listing.
    current_price: Optional[Amount] = None
    # If set to <code>true</code>, the seller pays for the shipping (or that the item is marked for local pickup only) In this case, the listing does not have an associated shipping cost for the first listed domestic-shipping option (even if the first domestic-shipping option specifies a flat-rate or calculated shipping option). If <code>false</code>, the buyer is required to pay for a flat-rate or calculated cost shipping service.
    free_shipping: Optional[bool] = None
    # The seller's inventory reference ID for a listing. Also known as the "SKU" or "custom label," an inventory reference ID is either the ID of the listing or, if the listing has variations (such as a shirt that's available in multiple sizes and colors), the ID of the parent listing.
    inventory_reference_id: Optional[str] = None
    # Indicates the type of the <b>inventoryReferenceId</b>, which can be either a single-SKU or a multi-SKU listing (<code>INVENTORY_ITEM</code> and <code>INVENTORY_ITEM_GROUP</code>, respectively).  <br><br><b>Note:</b> This value is not currently returned in the response.
    inventory_reference_type: Optional[str] = None
    # The ID of the category that listing belongs to. The ID is a numeric and unique identifier for the category that is assigned by eBay.
    listing_category_id: Optional[str] = None
    # An eBay-assigned value that indicates condition of the associated item. For more information, see <a href="/api-docs/sell/static/metadata/condition-id-values.html" target="_blank">Item condition ID and name values</a>.
    listing_condition: Optional[str] = None
    # The ID of the condition associated with the item. For more information, see <a href="/api-docs/sell/static/metadata/condition-id-values.html" target="_blank">Item condition ID and name values</a>.<br /><br /><span class="tablenote"><b>Note: </b> This value is not currently returned in the response.</span>
    listing_condition_id: Optional[str] = None
    # A unique eBay-assigned ID that is generated when the item is listed.
    listing_id: Optional[str] = None
    # A list of the status values assigned to the item and the date that each new status was assigned.
    listing_promotion_statuses: Optional[list[ItemMarkdownStatus]] = None
    # The number of items being sold in the listing.
    quantity: Optional[int] = None
    # Store CategoryId (if any) that to which the listing belongs. This field is blank if there is no seller Store category ID.
    store_category_id: Optional[str] = None
    # The seller-defined title of the listing that a seller can use to identify the item.  This label is not displayed in end-user flows.
    title: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ListingDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ListingDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ListingDetail()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .item_markdown_status import ItemMarkdownStatus

        from .amount import Amount
        from .item_markdown_status import ItemMarkdownStatus

        fields: dict[str, Callable[[Any], None]] = {
            "currentPrice": lambda n : setattr(self, 'current_price', n.get_object_value(Amount)),
            "freeShipping": lambda n : setattr(self, 'free_shipping', n.get_bool_value()),
            "inventoryReferenceId": lambda n : setattr(self, 'inventory_reference_id', n.get_str_value()),
            "inventoryReferenceType": lambda n : setattr(self, 'inventory_reference_type', n.get_str_value()),
            "listingCategoryId": lambda n : setattr(self, 'listing_category_id', n.get_str_value()),
            "listingCondition": lambda n : setattr(self, 'listing_condition', n.get_str_value()),
            "listingConditionId": lambda n : setattr(self, 'listing_condition_id', n.get_str_value()),
            "listingId": lambda n : setattr(self, 'listing_id', n.get_str_value()),
            "listingPromotionStatuses": lambda n : setattr(self, 'listing_promotion_statuses', n.get_collection_of_object_values(ItemMarkdownStatus)),
            "quantity": lambda n : setattr(self, 'quantity', n.get_int_value()),
            "storeCategoryId": lambda n : setattr(self, 'store_category_id', n.get_str_value()),
            "title": lambda n : setattr(self, 'title', n.get_str_value()),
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
        writer.write_object_value("currentPrice", self.current_price)
        writer.write_bool_value("freeShipping", self.free_shipping)
        writer.write_str_value("inventoryReferenceId", self.inventory_reference_id)
        writer.write_str_value("inventoryReferenceType", self.inventory_reference_type)
        writer.write_str_value("listingCategoryId", self.listing_category_id)
        writer.write_str_value("listingCondition", self.listing_condition)
        writer.write_str_value("listingConditionId", self.listing_condition_id)
        writer.write_str_value("listingId", self.listing_id)
        writer.write_collection_of_object_values("listingPromotionStatuses", self.listing_promotion_statuses)
        writer.write_int_value("quantity", self.quantity)
        writer.write_str_value("storeCategoryId", self.store_category_id)
        writer.write_str_value("title", self.title)
        writer.write_additional_data_value(self.additional_data)
    

