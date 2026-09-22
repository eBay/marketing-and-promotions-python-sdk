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
    from .item_markdown_status_enum import ItemMarkdownStatusEnum

@dataclass
class ItemMarkdownStatus(AdditionalDataHolder, Parsable):
    """
    This type defines the status of a markdown discount.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Indicates the state assigned to the markdown discount using one of the <b>status</b> values.
    listing_markdown_status: Optional[ItemMarkdownStatusEnum] = None
    # Identifies the date the last time the state of the discount changed. Both both markdown and markup events can trigger a status change.
    status_changed_date: Optional[str] = None
    # An eBay-assigned text string that describes the status of the discount.
    status_message: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ItemMarkdownStatus:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ItemMarkdownStatus
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ItemMarkdownStatus()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .item_markdown_status_enum import ItemMarkdownStatusEnum

        from .item_markdown_status_enum import ItemMarkdownStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "listingMarkdownStatus": lambda n : setattr(self, 'listing_markdown_status', n.get_enum_value(ItemMarkdownStatusEnum)),
            "statusChangedDate": lambda n : setattr(self, 'status_changed_date', n.get_str_value()),
            "statusMessage": lambda n : setattr(self, 'status_message', n.get_str_value()),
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
        writer.write_enum_value("listingMarkdownStatus", self.listing_markdown_status)
        writer.write_str_value("statusChangedDate", self.status_changed_date)
        writer.write_str_value("statusMessage", self.status_message)
        writer.write_additional_data_value(self.additional_data)
    

