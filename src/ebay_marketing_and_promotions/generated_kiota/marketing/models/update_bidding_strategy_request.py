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
    from .bidding_strategy_enum import BiddingStrategyEnum
    from .bid_preference import BidPreference

@dataclass
class UpdateBiddingStrategyRequest(AdditionalDataHolder, Parsable):
    """
    This type defines the fields used in the <b>updatedBiddingStrategy</b> request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container indicates the bidding preferences of the campaign, such as the maximum CPC amount.<br><br><span class="tablenote"><b>Note:</b> This container is only applicable for smart targeting campaigns.</span><br>This container is required if the user wants to create a Smart Targeting campaign.
    bid_preferences: Optional[list[BidPreference]] = None
    # The new bidding strategy for the specified Cost Per Click (CPC) campaign.
    bidding_strategy: Optional[BiddingStrategyEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateBiddingStrategyRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateBiddingStrategyRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateBiddingStrategyRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .bidding_strategy_enum import BiddingStrategyEnum
        from .bid_preference import BidPreference

        from .bidding_strategy_enum import BiddingStrategyEnum
        from .bid_preference import BidPreference

        fields: dict[str, Callable[[Any], None]] = {
            "bidPreferences": lambda n : setattr(self, 'bid_preferences', n.get_collection_of_object_values(BidPreference)),
            "biddingStrategy": lambda n : setattr(self, 'bidding_strategy', n.get_enum_value(BiddingStrategyEnum)),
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
        writer.write_collection_of_object_values("bidPreferences", self.bid_preferences)
        writer.write_enum_value("biddingStrategy", self.bidding_strategy)
        writer.write_additional_data_value(self.additional_data)
    

