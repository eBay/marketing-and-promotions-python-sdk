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

@dataclass
class AdReferences(AdditionalDataHolder, Parsable):
    """
    This type is a container for a list of ad IDs and their associated URIs.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A list of ad IDs. An ad ID is generated for each successfully created ad. Only one ad can be created per operation.
    ads: Optional[list[AdReference]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AdReferences:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AdReferences
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AdReferences()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_reference import AdReference

        from .ad_reference import AdReference

        fields: dict[str, Callable[[Any], None]] = {
            "ads": lambda n : setattr(self, 'ads', n.get_collection_of_object_values(AdReference)),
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
        writer.write_additional_data_value(self.additional_data)
    

