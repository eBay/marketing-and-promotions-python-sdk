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
    from .ad_status_enum import AdStatusEnum

@dataclass
class UpdateAdStatusRequest(AdditionalDataHolder, Parsable):
    """
    A type that contains the fields for the <b>UpdateAdStatus</b> request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A unique eBay-assigned identifier for an ad that belongs to the specified campaign.<br><br> Use the <a href="/develop/api/sell/marketing_api#sell-marketing_api-ad-getads">getAds</a> method to retrieve ad IDs.
    ad_id: Optional[str] = None
    # An enumeration value representing the status you wish to update the specified ad to.<br /><br /><b>Valid Values:</b><ul><li><code>ACTIVE</code></li><li><code>PAUSED</code></li><li><code>ARCHIVED</code></li></ul>
    ad_status: Optional[AdStatusEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateAdStatusRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateAdStatusRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateAdStatusRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_status_enum import AdStatusEnum

        from .ad_status_enum import AdStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "adId": lambda n : setattr(self, 'ad_id', n.get_str_value()),
            "adStatus": lambda n : setattr(self, 'ad_status', n.get_enum_value(AdStatusEnum)),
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
        writer.write_str_value("adId", self.ad_id)
        writer.write_enum_value("adStatus", self.ad_status)
        writer.write_additional_data_value(self.additional_data)
    

