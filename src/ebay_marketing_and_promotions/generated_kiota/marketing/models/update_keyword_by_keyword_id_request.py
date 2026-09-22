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

@dataclass
class UpdateKeywordByKeywordIdRequest(AdditionalDataHolder, Parsable):
    """
    A type that contains the fields for the <b>UpdateKeywordByKeywordId</b> request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container is used to set or change the bid percentage for the keyword. Each time a listing is retrieved in search results using this keyword and clicked on, the seller will be charged this amount. Each click goes toward the daily budget set up for the Cost Per Click (CPC) campaign.
    bid: Optional[Amount] = None
    # This field is used to identify the keyword to be updated. The <a href="/develop/api/sell/marketing_api#sell-marketing_api-keyword-getkeyword">getKeyword</a> method can be used to retrieve keywordId values.
    keyword_id: Optional[str] = None
    # Include this field if you wish to change the status of the keyword. The status value specified here must be different than the keyword's current status. To confirm the current status of a keyword, you can use the <a href="/develop/api/sell/marketing_api#sell-marketing_api-keyword-getkeyword">getKeyword</a> method.</p><p>If the status of the ad is currently <code>ACTIVE</code>, you can change status to <code>PAUSED</code> or <code>ARCHIVED</code>. If ad group is currently in <code>PAUSED</code> status, you can change the status back to <code>ACTIVE</code>. Ads that are currently in <code>ARCHIVED</code> status cannot be made <code>ACTIVE</code> again.
    keyword_status: Optional[KeywordStatusEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateKeywordByKeywordIdRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateKeywordByKeywordIdRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateKeywordByKeywordIdRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .keyword_status_enum import KeywordStatusEnum

        from .amount import Amount
        from .keyword_status_enum import KeywordStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "bid": lambda n : setattr(self, 'bid', n.get_object_value(Amount)),
            "keywordId": lambda n : setattr(self, 'keyword_id', n.get_str_value()),
            "keywordStatus": lambda n : setattr(self, 'keyword_status', n.get_enum_value(KeywordStatusEnum)),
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
        writer.write_object_value("bid", self.bid)
        writer.write_str_value("keywordId", self.keyword_id)
        writer.write_enum_value("keywordStatus", self.keyword_status)
        writer.write_additional_data_value(self.additional_data)
    

