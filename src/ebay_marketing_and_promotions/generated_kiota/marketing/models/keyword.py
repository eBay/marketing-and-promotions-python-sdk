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
    from .amount import Amount
    from .keyword_status_enum import KeywordStatusEnum
    from .match_type_enum import MatchTypeEnum

@dataclass
class Keyword(AdditionalDataHolder, Parsable):
    """
    A type that contains the details for keywords that are associated with an ad group.<br /><br /><span class="tablenote"><b>Note:</b> This type only applies to the Cost Per Click (CPC) funding model; it does not apply to the Cost Per Sale (CPS) funding model.</span>
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field identifies the ad group that the keyword is associated with.
    ad_group_id: Optional[str] = None
    # The bid associated with the keyword. This container will not be returned if the keyword does not have a defined bid value.
    bid: Optional[Amount] = None
    # The unique identifier of a keyword.
    keyword_id: Optional[str] = None
    # The status of the keyword.<br /><br /><b>Valid Values:</b><ul><li><code>ACTIVE</code></li><li><code>PAUSED</code></li><li><code>ARCHIVED</code></li></ul>
    keyword_status: Optional[KeywordStatusEnum] = None
    # The text of the keyword.
    keyword_text: Optional[str] = None
    # A field that defines the match type for the keyword.<br /><br /><b>Valid Values:</b><ul><li><code>BROAD</code></li><li><code>EXACT</code></li><li><code>PHRASE</code></li></ul>
    match_type: Optional[MatchTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Keyword:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Keyword
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Keyword()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .keyword_status_enum import KeywordStatusEnum
        from .match_type_enum import MatchTypeEnum

        from .amount import Amount
        from .keyword_status_enum import KeywordStatusEnum
        from .match_type_enum import MatchTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "adGroupId": lambda n : setattr(self, 'ad_group_id', n.get_str_value()),
            "bid": lambda n : setattr(self, 'bid', n.get_object_value(Amount)),
            "keywordId": lambda n : setattr(self, 'keyword_id', n.get_str_value()),
            "keywordStatus": lambda n : setattr(self, 'keyword_status', n.get_enum_value(KeywordStatusEnum)),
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
        writer.write_str_value("adGroupId", self.ad_group_id)
        writer.write_object_value("bid", self.bid)
        writer.write_str_value("keywordId", self.keyword_id)
        writer.write_enum_value("keywordStatus", self.keyword_status)
        writer.write_str_value("keywordText", self.keyword_text)
        writer.write_enum_value("matchType", self.match_type)
        writer.write_additional_data_value(self.additional_data)
    

