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
    from .inventory_reference_type_enum import InventoryReferenceTypeEnum

@dataclass
class InventoryReference(AdditionalDataHolder, Parsable):
    """
    This complex type is used to identify an item that is managed by the Inventory API. The type defines the fields contained in an inventory reference ID.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of a single-item listing or a multi-variation listing.<br><br>To create an ad for a single-item listing, set the <b>inventoryReferenceType</b> value to <code>INVENTORY_ITEM</code> and specify an item ID or a SKU (if the SKU is defined in the listing).<br><br>To create an ad for a multi-variation listing, set the <b>inventoryReferenceType</b> value to <code>INVENTORY_ITEM_GROUP</code> and specify the item ID for the multi-variation listing or the <b>inventoryitemGroupKey</b> value as defined in the Inventory API.<br><br><i>Required if </i> if you supply an <b>inventoryReferenceType</b>.
    inventory_reference_id: Optional[str] = None
    # Indicates the type of item indicated by the <b>inventoryReferenceId</b>.<br><br>This value can be set to either <code>INVENTORY_ITEM</code> or <code>INVENTORY_ITEM_GROUP</code>.<br><br><i>Required if </i> if you supply an <b>inventoryReferenceId</b>.
    inventory_reference_type: Optional[InventoryReferenceTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InventoryReference:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InventoryReference
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InventoryReference()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .inventory_reference_type_enum import InventoryReferenceTypeEnum

        from .inventory_reference_type_enum import InventoryReferenceTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "inventoryReferenceId": lambda n : setattr(self, 'inventory_reference_id', n.get_str_value()),
            "inventoryReferenceType": lambda n : setattr(self, 'inventory_reference_type', n.get_enum_value(InventoryReferenceTypeEnum)),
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
        writer.write_str_value("inventoryReferenceId", self.inventory_reference_id)
        writer.write_enum_value("inventoryReferenceType", self.inventory_reference_type)
        writer.write_additional_data_value(self.additional_data)
    

