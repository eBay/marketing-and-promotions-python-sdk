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
    from .discount_benefit import DiscountBenefit
    from .inventory_criterion import InventoryCriterion

@dataclass
class SelectedInventoryDiscount(AdditionalDataHolder, Parsable):
    """
    This type defines the fields that describe the discounts applied to a set of inventory items and the order in which the selection rules are applied.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container defines the discount as either a monetary amount or a percentage applied to the sales price.
    discount_benefit: Optional[DiscountBenefit] = None
    # A unique, eBay-generated ID that you can use to identify the discount. This field is ignored in POST and PUT operations.
    discount_id: Optional[str] = None
    # A container that defines either the listing IDs or the selection rules that specify the items to include in the discount. Listing IDs can be either eBay listing IDs or a list of the seller's inventory reference IDs (know as SKUs or custom labels). See the <b>selectionRules</b> container for the rule criteria you can use to select inventory.  <p class="tablenote"><b>Note:</b> All listings in Discounts Manager discounts must support an electronic payment method.</p>
    inventory_criterion: Optional[InventoryCriterion] = None
    # For markdown discounts, this field is reserved for future use. <!--This field specifies the precedence of this set of inventory criteria, which is taken into account if an item is selected for multiple discounts by different sets of criteria. The criteria with the highest priority (lowest <b>ruleOrder</b> value) takes precedence over criteria with a lower precedence.-->
    rule_order: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SelectedInventoryDiscount:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SelectedInventoryDiscount
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SelectedInventoryDiscount()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .discount_benefit import DiscountBenefit
        from .inventory_criterion import InventoryCriterion

        from .discount_benefit import DiscountBenefit
        from .inventory_criterion import InventoryCriterion

        fields: dict[str, Callable[[Any], None]] = {
            "discountBenefit": lambda n : setattr(self, 'discount_benefit', n.get_object_value(DiscountBenefit)),
            "discountId": lambda n : setattr(self, 'discount_id', n.get_str_value()),
            "inventoryCriterion": lambda n : setattr(self, 'inventory_criterion', n.get_object_value(InventoryCriterion)),
            "ruleOrder": lambda n : setattr(self, 'rule_order', n.get_int_value()),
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
        writer.write_object_value("discountBenefit", self.discount_benefit)
        writer.write_str_value("discountId", self.discount_id)
        writer.write_object_value("inventoryCriterion", self.inventory_criterion)
        writer.write_int_value("ruleOrder", self.rule_order)
        writer.write_additional_data_value(self.additional_data)
    

