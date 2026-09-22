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
    from .ad_rate_strategy_enum import AdRateStrategyEnum
    from .dynamic_ad_rate_preference import DynamicAdRatePreference

@dataclass
class UpdateAdrateStrategyRequest(AdditionalDataHolder, Parsable):
    """
    A type that defines the request fields used to update the ad rate strategy for a Promoted Listings ad campaign.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field is used to change the current ad rate strategy for a Cost Per Sale (CPS) campaign. It is not needed if the ad rate strategy is not being changed for the campaign.<br><br><span class="tablenote"><b>Note:</b> This field is not applicable for offsite campaigns.</span>
    ad_rate_strategy: Optional[AdRateStrategyEnum] = None
    # The user-defined <b>bid percentage</b> (also known as the <i>ad rate</i>) sets the level that eBay increases the visibility in search results for the associated listing. The higher the <b>bidPercentage</b> value, the more eBay promotes the listing.  <br><br>The value specified here is also used to calculate the Promoted Listings fee. This percentage value is multiplied by the final sales price to determine the fee. <br><br>The Promoted Listings fee is determined at the time the transaction completes and the seller is assessed the fee only when an item sells through a Promoted Listings ad campaign. <br><br>The <b>bidPercentage</b> is a single precision value that is guided by the following rules: <ul><li>These values are <b>valid</b>:<br>&nbsp;&nbsp;&nbsp;<code>4.1</code>, &nbsp;&nbsp;&nbsp;<code>5.0</code>, &nbsp;&nbsp;&nbsp;<code>5.5</code>, ...</li>  <li>These values are <b>not valid</b>:<br /> &nbsp;&nbsp;&nbsp;<code>0.01</code>, &nbsp;&nbsp;&nbsp;<code>10.75</code>, &nbsp;&nbsp;&nbsp;<code>99.99</code>,<br /> &nbsp;&nbsp;&nbsp;and so on.</li></ul>This is the default bid percentage for the campaigns using the Cost Per Sale (CPS) funding model, and this value will be overridden by any ads in the campaign that have their own set bid percentages.<br /><br />If a bid percentage is not provided for an ad, eBay uses the default bid percentage of the associated campaign.<br><br><span class="tablenote"><b>Note:</b> This field has a minimum value of <code>2.0</code> and a maximum value of <code>100.0</code>.</span>
    bid_percentage: Optional[str] = None
    # A field that indicates whether a single, user-defined bid percentage (also known as the <i>ad rate</i>) should be used, or whether eBay should automatically adjust listings to maintain the daily suggested bid percentage.<br /><br /><span class="tablenote"><span style="color:#004680"><strong>Note:</strong></span> Dynamic adjustment is only applicable when the <b>adRateStrategy</b> is set to <code>DYNAMIC</code>.</span><br /><b>Default:</b> <code>FIXED</code>
    dynamic_ad_rate_preferences: Optional[list[DynamicAdRatePreference]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateAdrateStrategyRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateAdrateStrategyRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateAdrateStrategyRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_rate_strategy_enum import AdRateStrategyEnum
        from .dynamic_ad_rate_preference import DynamicAdRatePreference

        from .ad_rate_strategy_enum import AdRateStrategyEnum
        from .dynamic_ad_rate_preference import DynamicAdRatePreference

        fields: dict[str, Callable[[Any], None]] = {
            "adRateStrategy": lambda n : setattr(self, 'ad_rate_strategy', n.get_enum_value(AdRateStrategyEnum)),
            "bidPercentage": lambda n : setattr(self, 'bid_percentage', n.get_str_value()),
            "dynamicAdRatePreferences": lambda n : setattr(self, 'dynamic_ad_rate_preferences', n.get_collection_of_object_values(DynamicAdRatePreference)),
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
        writer.write_enum_value("adRateStrategy", self.ad_rate_strategy)
        writer.write_str_value("bidPercentage", self.bid_percentage)
        writer.write_collection_of_object_values("dynamicAdRatePreferences", self.dynamic_ad_rate_preferences)
        writer.write_additional_data_value(self.additional_data)
    

