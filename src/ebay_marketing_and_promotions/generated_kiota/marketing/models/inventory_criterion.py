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
    from .inventory_criterion_enum import InventoryCriterionEnum
    from .inventory_item import InventoryItem
    from .rule_criteria import RuleCriteria

@dataclass
class InventoryCriterion(AdditionalDataHolder, Parsable):
    """
    This type defines either the selections rules or the list of listing IDs for the discount. The "listing IDs" are either the seller's item IDs or the eBay listing IDs.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Indicates how the items to be discounted are selected. You can include inventory by ID, using rules, or globally include all your inventory. 
    inventory_criterion_type: Optional[InventoryCriterionEnum] = None
    # An array of containers for the seller's inventory reference IDs (also known as an "SKU" or "custom label") to be added to the discount.<br><p class="tablenote"><b>Note:</b> The request can have either <b>inventoryItems</b> or <b>listingIds</b>, but not both.</p><br><b>Maximum:</b> 2000 parent items <br><br><b>Maximum SKU or custom label length:</b> 50 characters <br><br><i>Required if</i> <b>InventoryCriterionType</b> is set to <code>INVENTORY_BY_VALUE</code>, you must specify either <b>inventoryItems</b> or <b>listingIds</b>.
    inventory_items: Optional[list[InventoryItem]] = None
    # An array of eBay listing IDs to be discounted. <br><p class="tablenote"><b>Note:</b> The request can have either <b>inventoryItems</b> or <b>listingIds</b>, but not both.</p>  <br><b>Required:</b> All listings being discounted must offer an electronic payment method.<br><br><b>Maximum:</b> 2000 parent items <br><br><b>Maximum SKU or custom label length:</b> 50 characters <br><br><i>Required if</i> <b>InventoryCriterionType</b> is set to <code>INVENTORY_BY_VALUE</code>, you must specify either <b>inventoryItems</b> or <b>listingIds</b>.
    listing_ids: Optional[list[str]] = None
    # This container defines a set of inventory selection rules for a discount.  <br><br>When defining rule criteria, you must limit item exclusions to 100 IDs when you choose from live inventory.  <br><br>Required if  <b>InventoryCriterionEnum</b> is set to <code>INVENTORY_BY_RULE</code> or <code>INVENTORY_ANY</code>.
    rule_criteria: Optional[RuleCriteria] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InventoryCriterion:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InventoryCriterion
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InventoryCriterion()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .inventory_criterion_enum import InventoryCriterionEnum
        from .inventory_item import InventoryItem
        from .rule_criteria import RuleCriteria

        from .inventory_criterion_enum import InventoryCriterionEnum
        from .inventory_item import InventoryItem
        from .rule_criteria import RuleCriteria

        fields: dict[str, Callable[[Any], None]] = {
            "inventoryCriterionType": lambda n : setattr(self, 'inventory_criterion_type', n.get_enum_value(InventoryCriterionEnum)),
            "inventoryItems": lambda n : setattr(self, 'inventory_items', n.get_collection_of_object_values(InventoryItem)),
            "listingIds": lambda n : setattr(self, 'listing_ids', n.get_collection_of_primitive_values(str)),
            "ruleCriteria": lambda n : setattr(self, 'rule_criteria', n.get_object_value(RuleCriteria)),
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
        writer.write_enum_value("inventoryCriterionType", self.inventory_criterion_type)
        writer.write_collection_of_object_values("inventoryItems", self.inventory_items)
        writer.write_collection_of_primitive_values("listingIds", self.listing_ids)
        writer.write_object_value("ruleCriteria", self.rule_criteria)
        writer.write_additional_data_value(self.additional_data)
    

