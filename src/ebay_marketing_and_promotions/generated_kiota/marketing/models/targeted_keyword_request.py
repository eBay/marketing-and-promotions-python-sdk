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
    from .additional_info_enum import AdditionalInfoEnum
    from .exclusions_enum import ExclusionsEnum
    from .match_type_enum import MatchTypeEnum

@dataclass
class TargetedKeywordRequest(AdditionalDataHolder, Parsable):
    """
    A type that provides details for the targeted keywords.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A field used to indicate whether additional information and insight data shall be provided for suggested keywords.<br><br>Use this array to retrieve keyword insights, including active seller count and search volume.<br /><br /><strong>Valid Value:</strong> <code>KEYWORD_INSIGHTS</code>
    additional_info: Optional[list[AdditionalInfoEnum]] = None
    # A field used to indicate that the keywords already selected by sellers for the specified listing IDs should be filtered out of the response, and only new and unique keyword recommendations shall be returned.<br /><br /><strong>Valid Value:</strong> <code>ADOPTED_KEYWORDS</code>
    exclusions: Optional[list[ExclusionsEnum]] = None
    # A set of comma-separated listing IDs for the specific listings you wish to retrieve suggested keywords. <br /><br /><b>Maximum number of listings requested: </b>300
    listing_ids: Optional[list[str]] = None
    # A field that defines the match type for the keyword.<br /><br /><b>Valid Values:</b><ul><li><code>BROAD</code></li><li><code>EXACT</code></li><li><code>PHRASE</code></li></ul>
    match_type: Optional[MatchTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TargetedKeywordRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TargetedKeywordRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TargetedKeywordRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .additional_info_enum import AdditionalInfoEnum
        from .exclusions_enum import ExclusionsEnum
        from .match_type_enum import MatchTypeEnum

        from .additional_info_enum import AdditionalInfoEnum
        from .exclusions_enum import ExclusionsEnum
        from .match_type_enum import MatchTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "additionalInfo": lambda n : setattr(self, 'additional_info', n.get_collection_of_enum_values(AdditionalInfoEnum)),
            "exclusions": lambda n : setattr(self, 'exclusions', n.get_collection_of_enum_values(ExclusionsEnum)),
            "listingIds": lambda n : setattr(self, 'listing_ids', n.get_collection_of_primitive_values(str)),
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
        writer.write_collection_of_enum_values("additionalInfo", self.additional_info)
        writer.write_collection_of_enum_values("exclusions", self.exclusions)
        writer.write_collection_of_primitive_values("listingIds", self.listing_ids)
        writer.write_enum_value("matchType", self.match_type)
        writer.write_additional_data_value(self.additional_data)
    

