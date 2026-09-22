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
    from .additional_info import AdditionalInfo
    from .match_type_enum import MatchTypeEnum

@dataclass
class SuggestedKeywords(AdditionalDataHolder, Parsable):
    """
    This type defines the suggested keywords for the item.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A container for the additional information and compiled insight data for suggested keywords. 
    additional_info: Optional[list[AdditionalInfo]] = None
    # The text for the keyword.
    keyword_text: Optional[str] = None
    # A field that defines the match type for the keyword.<br /><br /><b>Valid Values:</b><ul><li><code>BROAD</code></li><li><code>EXACT</code></li><li><code>PHRASE</code></li></ul>
    match_type: Optional[MatchTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SuggestedKeywords:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SuggestedKeywords
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SuggestedKeywords()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .additional_info import AdditionalInfo
        from .match_type_enum import MatchTypeEnum

        from .additional_info import AdditionalInfo
        from .match_type_enum import MatchTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "additionalInfo": lambda n : setattr(self, 'additional_info', n.get_collection_of_object_values(AdditionalInfo)),
            "keywordText": lambda n : setattr(self, 'keyword_text', n.get_str_value()),
            "matchType": lambda n : setattr(self, 'match_type', n.get_enum_value(MatchTypeEnum)),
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
        writer.write_collection_of_object_values("additionalInfo", self.additional_info)
        writer.write_str_value("keywordText", self.keyword_text)
        writer.write_enum_value("matchType", self.match_type)
        writer.write_additional_data_value(self.additional_data)
    

