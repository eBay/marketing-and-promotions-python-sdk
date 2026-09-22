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
    from .error_detail_v3 import ErrorDetailV3
    from .inventory_reference_type_enum import InventoryReferenceTypeEnum

@dataclass
class DeleteAdsByInventoryReferenceResponse(AdditionalDataHolder, Parsable):
    """
    This type defines the fields returned by request to delete a set of ads by inventory reference ID.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the ad that was deleted, or the ad that the seller attempted to delete.<span class="tablenote"><b>Note:</b>Although the field name is plural and it is an array, only one ad ID will be returned here since there can be only one ad per listing.</span>
    ad_ids: Optional[list[str]] = None
    # The container for the errors associated with the request.
    errors: Optional[list[ErrorDetailV3]] = None
    # The inventory reference ID is a seller-defined SKU value for a single-item listing, or a seller-defined identifier for an inventory item group. Both of these values are defined when using the Inventory API, and an inventory item group is used to create a multiple-variation listing.
    inventory_reference_id: Optional[str] = None
    # The enumeration value returned here indicates if the ad was for a single-variation listing or a multiple-variation listing.
    inventory_reference_type: Optional[InventoryReferenceTypeEnum] = None
    # An HTTP status code indicating if the corresponding ad was successfully deleted or not. <code>200 Successful</code> should be returned for successfully deleted ads. <span class="tablenote"><b>Note:</b>A status code is returned for each ad that the seller deletes, or attempts to delete.</span>
    status_code: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DeleteAdsByInventoryReferenceResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DeleteAdsByInventoryReferenceResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DeleteAdsByInventoryReferenceResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .error_detail_v3 import ErrorDetailV3
        from .inventory_reference_type_enum import InventoryReferenceTypeEnum

        from .error_detail_v3 import ErrorDetailV3
        from .inventory_reference_type_enum import InventoryReferenceTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "adIds": lambda n : setattr(self, 'ad_ids', n.get_collection_of_primitive_values(str)),
            "errors": lambda n : setattr(self, 'errors', n.get_collection_of_object_values(ErrorDetailV3)),
            "inventoryReferenceId": lambda n : setattr(self, 'inventory_reference_id', n.get_str_value()),
            "inventoryReferenceType": lambda n : setattr(self, 'inventory_reference_type', n.get_enum_value(InventoryReferenceTypeEnum)),
            "statusCode": lambda n : setattr(self, 'status_code', n.get_int_value()),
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
        writer.write_collection_of_primitive_values("adIds", self.ad_ids)
        writer.write_collection_of_object_values("errors", self.errors)
        writer.write_str_value("inventoryReferenceId", self.inventory_reference_id)
        writer.write_enum_value("inventoryReferenceType", self.inventory_reference_type)
        writer.write_int_value("statusCode", self.status_code)
        writer.write_additional_data_value(self.additional_data)
    

