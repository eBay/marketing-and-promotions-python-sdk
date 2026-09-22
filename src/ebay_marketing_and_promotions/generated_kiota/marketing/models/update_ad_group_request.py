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
    from .ad_group_status_enum import AdGroupStatusEnum
    from .amount import Amount

@dataclass
class UpdateAdGroupRequest(AdditionalDataHolder, Parsable):
    """
    A type that contains the fields used by the <b>UpdateAdGroup</b> request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # An enumeration value representing the current status of the ad group.<p>If the status of the ad is currently <code>ACTIVE</code>, you can change status to <code>PAUSED</code> or <code>ARCHIVED</code>. If ad group is currently in <code>PAUSED</code> status, you can change the status back to <code>ACTIVE</code>. Ads that are currently in <code>ARCHIVED</code> status cannot be made <code>ACTIVE</code> again.<br /><br /><b>Valid Values:</b><ul><li><code>ACTIVE</code></li><li><code>PAUSED</code></li><li><code>ARCHIVED</code></li></ul>
    ad_group_status: Optional[AdGroupStatusEnum] = None
    # A bid amount that applies to all of the keywords in an ad group that do not have individual bids.
    default_bid: Optional[Amount] = None
    # The updated name for the specified ad group.
    name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateAdGroupRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateAdGroupRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateAdGroupRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_group_status_enum import AdGroupStatusEnum
        from .amount import Amount

        from .ad_group_status_enum import AdGroupStatusEnum
        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "adGroupStatus": lambda n : setattr(self, 'ad_group_status', n.get_enum_value(AdGroupStatusEnum)),
            "defaultBid": lambda n : setattr(self, 'default_bid', n.get_object_value(Amount)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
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
        writer.write_enum_value("adGroupStatus", self.ad_group_status)
        writer.write_object_value("defaultBid", self.default_bid)
        writer.write_str_value("name", self.name)
        writer.write_additional_data_value(self.additional_data)
    

