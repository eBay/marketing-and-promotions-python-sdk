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
    from .campaign_budget import CampaignBudget
    from .channel_enum import ChannelEnum

@dataclass
class BudgetRecommendationResponse(AdditionalDataHolder, Parsable):
    """
    This type indicates the suggested daily keyword budget for an offsite campaign.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The allocated daily budget for the Cost Per Click (CPC) Promoted Listings campaign.
    budget: Optional[CampaignBudget] = None
    # The unique eBay-assigned ID for a campaign. This ID is generated when a campaign is created.
    campaign_id: Optional[str] = None
    # The channel for the campaign. This value indicates whether the campaign is an Onsite or Offsite advertising campaign.<br><br><b>Valid Values:</b><ul><li><code>ON_SITE</code></li><li><code>OFF_SITE</code></li></ul>
    channels: Optional[list[ChannelEnum]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BudgetRecommendationResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BudgetRecommendationResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BudgetRecommendationResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .campaign_budget import CampaignBudget
        from .channel_enum import ChannelEnum

        from .campaign_budget import CampaignBudget
        from .channel_enum import ChannelEnum

        fields: dict[str, Callable[[Any], None]] = {
            "budget": lambda n : setattr(self, 'budget', n.get_object_value(CampaignBudget)),
            "campaignId": lambda n : setattr(self, 'campaign_id', n.get_str_value()),
            "channels": lambda n : setattr(self, 'channels', n.get_collection_of_enum_values(ChannelEnum)),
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
        writer.write_object_value("budget", self.budget)
        writer.write_str_value("campaignId", self.campaign_id)
        writer.write_collection_of_enum_values("channels", self.channels)
        writer.write_additional_data_value(self.additional_data)
    

