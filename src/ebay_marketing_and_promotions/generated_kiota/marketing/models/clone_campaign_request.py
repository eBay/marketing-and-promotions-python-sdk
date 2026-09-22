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
    from .funding_strategy import FundingStrategy

@dataclass
class CloneCampaignRequest(AdditionalDataHolder, Parsable):
    """
    This type defines the fields needed for a clone-campaign request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A seller-defined name for the newly-cloned campaign. This value must be unique for the seller.<br><br>You can use any alphanumeric characters in the name, except the less than (&lt;) or greater than (&gt;) characters.<br><br><b>Max length: </b>80 characters
    campaign_name: Optional[str] = None
    # The date and time the campaign ends, in UTC format (<code>yyyy-MM-ddThh:mm:ssZ</code>). If this field is omitted, the campaign will have no defined end date, and will not end until the seller makes a decision to end the campaign with an <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-endcampaign">endCampaign</a> call, or if they update the campaign at a later time with an end date.
    end_date: Optional[str] = None
    # This container includes parameters that define an ad campaign funding strategy. The set of seller-configurable parameters depends on the selected <b>fundingModel</b> value.
    funding_strategy: Optional[FundingStrategy] = None
    # The date and time the cloned campaign starts, in UTC format (<code>yyyy-MM-ddThh:mm:ssZ</code>). For display purposes, convert this time into the local time of the seller.  <p>On the date specified, the service derives the keywords for each listing in the campaign, creates an ad for each listing, and associates each new ad with the campaign. The campaign starts after this process is completed. The amount of time it takes the service to start the campaign depends on the number of listings in the campaign. Call <b>getCampaign</b> to check the status of the campaign.</p>
    start_date: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CloneCampaignRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CloneCampaignRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CloneCampaignRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .funding_strategy import FundingStrategy

        from .funding_strategy import FundingStrategy

        fields: dict[str, Callable[[Any], None]] = {
            "campaignName": lambda n : setattr(self, 'campaign_name', n.get_str_value()),
            "endDate": lambda n : setattr(self, 'end_date', n.get_str_value()),
            "fundingStrategy": lambda n : setattr(self, 'funding_strategy', n.get_object_value(FundingStrategy)),
            "startDate": lambda n : setattr(self, 'start_date', n.get_str_value()),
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
        writer.write_str_value("campaignName", self.campaign_name)
        writer.write_str_value("endDate", self.end_date)
        writer.write_object_value("fundingStrategy", self.funding_strategy)
        writer.write_str_value("startDate", self.start_date)
        writer.write_additional_data_value(self.additional_data)
    

