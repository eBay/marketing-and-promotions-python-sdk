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
    from .data_type_enum import DataTypeEnum

@dataclass
class DimensionKeyAnnotation(AdditionalDataHolder, Parsable):
    """
    This type defines the annotation values associated with a dimension. Annotations are metadata of the dimension. For example, annotations for a listing ID could be <code>listing_title</code> or <code>listing_quantity_sold</code>.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # An annotation key associated with the dimension.
    annotation_key: Optional[str] = None
    # The data type of the annotation key value.
    data_type: Optional[DataTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DimensionKeyAnnotation:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DimensionKeyAnnotation
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DimensionKeyAnnotation()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .data_type_enum import DataTypeEnum

        from .data_type_enum import DataTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "annotationKey": lambda n : setattr(self, 'annotation_key', n.get_str_value()),
            "dataType": lambda n : setattr(self, 'data_type', n.get_enum_value(DataTypeEnum)),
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
        writer.write_str_value("annotationKey", self.annotation_key)
        writer.write_enum_value("dataType", self.data_type)
        writer.write_additional_data_value(self.additional_data)
    

