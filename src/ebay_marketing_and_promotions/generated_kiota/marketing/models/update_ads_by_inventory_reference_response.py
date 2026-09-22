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
    from .ad_reference import AdReference
    from .error_detail_v3 import ErrorDetailV3
    from .inventory_reference_type_enum import InventoryReferenceTypeEnum

@dataclass
class UpdateAdsByInventoryReferenceResponse(AdditionalDataHolder, Parsable):
    """
    A type that contains the response fields used by the <b>UpdateAdsByInventoryReference</b> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A list of ad IDs and links to retrieve them.
    ads: Optional[list[AdReference]] = None
    # A container for all of the errors associated with the specified inventory reference ID.
    errors: Optional[list[ErrorDetailV3]] = None
    # The reference ID associated with the ad. The reference ID could be a SKU number or Inventory Item Group, depending on value of <code>inventoryReferenceType</code>.
    inventory_reference_id: Optional[str] = None
    # The inventory reference type associated with the ad. The inventory reference type could be a SKU number or Inventory Item Group.
    inventory_reference_type: Optional[InventoryReferenceTypeEnum] = None
    # An HTTP status code that indicates whether or not the CPS ad was successfully updated.
    status_code: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateAdsByInventoryReferenceResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateAdsByInventoryReferenceResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateAdsByInventoryReferenceResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_reference import AdReference
        from .error_detail_v3 import ErrorDetailV3
        from .inventory_reference_type_enum import InventoryReferenceTypeEnum

        from .ad_reference import AdReference
        from .error_detail_v3 import ErrorDetailV3
        from .inventory_reference_type_enum import InventoryReferenceTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "ads": lambda n : setattr(self, 'ads', n.get_collection_of_object_values(AdReference)),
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
        writer.write_collection_of_object_values("ads", self.ads)
        writer.write_collection_of_object_values("errors", self.errors)
        writer.write_str_value("inventoryReferenceId", self.inventory_reference_id)
        writer.write_enum_value("inventoryReferenceType", self.inventory_reference_type)
        writer.write_int_value("statusCode", self.status_code)
        writer.write_additional_data_value(self.additional_data)
    

