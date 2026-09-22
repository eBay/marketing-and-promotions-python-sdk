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
    from .negative_keyword_status_enum import NegativeKeywordStatusEnum

@dataclass
class UpdateNegativeKeywordIdRequest(AdditionalDataHolder, Parsable):
    """
    A type that defines the fields used to update a negative keyword.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A unique eBay-assigned ID for a negative keyword. This keyword ID will be generated for each successfully created negative keyword.<br><br>Use the <a href="/develop/api/sell/marketing_api#sell-marketing_api-negative_keyword-getnegativekeywords">getNegativeKeywords</a> method to retrieve negative keyword IDs.
    negative_keyword_id: Optional[str] = None
    # A field that defines the status of the negative keyword.<br><br>See <a href="/develop/api/sell/marketing_api#sell-marketing_api-negative_keyword-getnegativekeyword.negativekeywordstatusenum">NegativeKeywordStatusEnum</a> for supported values.
    negative_keyword_status: Optional[NegativeKeywordStatusEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateNegativeKeywordIdRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateNegativeKeywordIdRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateNegativeKeywordIdRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .negative_keyword_status_enum import NegativeKeywordStatusEnum

        from .negative_keyword_status_enum import NegativeKeywordStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "negativeKeywordId": lambda n : setattr(self, 'negative_keyword_id', n.get_str_value()),
            "negativeKeywordStatus": lambda n : setattr(self, 'negative_keyword_status', n.get_enum_value(NegativeKeywordStatusEnum)),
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
        writer.write_str_value("negativeKeywordId", self.negative_keyword_id)
        writer.write_enum_value("negativeKeywordStatus", self.negative_keyword_status)
        writer.write_additional_data_value(self.additional_data)
    

