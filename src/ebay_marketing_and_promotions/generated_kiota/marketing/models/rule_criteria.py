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
    from .inventory_item import InventoryItem
    from .selection_rule import SelectionRule

@dataclass
class RuleCriteria(AdditionalDataHolder, Parsable):
    """
    This type defines the fields for a set of inventory selection rules.  <br><br><b>Required:</b> When <b>inventoryCriterionType</b> is set to <code>INVENTORY_BY_RULE</code> or <code>INVENTORY_ANY</code>.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A list of seller inventory reference IDs to exclude from the discount.<br><p class="tablenote"><b>Note:</b> The request can have either <b>excludeInventoryItems</b> or <b>excludeListingIds</b> but not both.</p> <b>Maximum:</b> 100 parent items<br><br><b>Maximum SKU or custom label length:</b> 50 characters
    exclude_inventory_items: Optional[list[InventoryItem]] = None
    # A list of eBay listing IDs to exclude from the discount.  <br><br><p class="tablenote"><b>Note:</b> The request can have either <b>excludeInventoryItems</b> or <b>excludeListingIds</b> but not both.</p> <b>Maximum:</b> 100 parent items <br><b>Maximum SKU or custom label length:</b> 50 characters
    exclude_listing_ids: Optional[list[str]] = None
    # A list of SKUs to remove from a markdown discount. The listed SKUs are 'marked up' to their standard price after being part of the markdown discount.
    markup_inventory_items: Optional[list[InventoryItem]] = None
    # A list of listing IDs to remove from a markdown discount. The listed items are 'marked up' to their standard price after being part of the markdown discount.
    markup_listing_ids: Optional[list[str]] = None
    # The container for the rules that select the items to be discounted.  <br><br><i>Required if </i> <b>inventoryCriterionType</b> is set to <code>INVENTORY_BY_RULE</code>. <br><br>For information on using the contained fields, see <a href= "/api-docs/sell/static/marketing/using-the-selectionrules-container.html#Promotio ">Item discounts</a>.
    selection_rules: Optional[list[SelectionRule]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RuleCriteria:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RuleCriteria
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RuleCriteria()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .inventory_item import InventoryItem
        from .selection_rule import SelectionRule

        from .inventory_item import InventoryItem
        from .selection_rule import SelectionRule

        fields: dict[str, Callable[[Any], None]] = {
            "excludeInventoryItems": lambda n : setattr(self, 'exclude_inventory_items', n.get_collection_of_object_values(InventoryItem)),
            "excludeListingIds": lambda n : setattr(self, 'exclude_listing_ids', n.get_collection_of_primitive_values(str)),
            "markupInventoryItems": lambda n : setattr(self, 'markup_inventory_items', n.get_collection_of_object_values(InventoryItem)),
            "markupListingIds": lambda n : setattr(self, 'markup_listing_ids', n.get_collection_of_primitive_values(str)),
            "selectionRules": lambda n : setattr(self, 'selection_rules', n.get_collection_of_object_values(SelectionRule)),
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
        writer.write_collection_of_object_values("excludeInventoryItems", self.exclude_inventory_items)
        writer.write_collection_of_primitive_values("excludeListingIds", self.exclude_listing_ids)
        writer.write_collection_of_object_values("markupInventoryItems", self.markup_inventory_items)
        writer.write_collection_of_primitive_values("markupListingIds", self.markup_listing_ids)
        writer.write_collection_of_object_values("selectionRules", self.selection_rules)
        writer.write_additional_data_value(self.additional_data)
    

