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
    from .alert import Alert
    from .campaign_budget import CampaignBudget
    from .campaign_criterion import CampaignCriterion
    from .campaign_status_enum import CampaignStatusEnum
    from .campaign_targeting_type_enum import CampaignTargetingTypeEnum
    from .channel_enum import ChannelEnum
    from .funding_strategy import FundingStrategy
    from .marketplace_id_enum import MarketplaceIdEnum

@dataclass
class Campaign(AdditionalDataHolder, Parsable):
    """
    This type defines the fields that describe an ad campaign.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array contains alert messages for the campaign.
    alerts: Optional[list[Alert]] = None
    # The allocated budget for the Cost Per Click (CPC) Promoted Listings campaign.<span class="tablenote"><b>Note:</b> This field will only be returned for campaigns using the CPC funding model; it does not apply to the Cost Per Sale (CPS) funding model.</span>
    budget: Optional[CampaignBudget] = None
    # The selection rules (criterion) used to select the listings for a campaign. If you populate the <b>campaignCriterion</b> object in your <b>createCampaign</b> request, ads for the campaign are created by rule for the listings that meet the criteria you specify, and these ads are associated with the campaign.<span class="tablenote"><b>Note:</b> This container is only returned for rules-based campaigns using the Cost Per Sale (CPS) funding model.</span>
    campaign_criterion: Optional[CampaignCriterion] = None
    # A unique eBay-assigned ID for a campaign. This ID is generated when a campaign is created.
    campaign_id: Optional[str] = None
    # A seller-defined name for the campaign. This value must be unique for the seller. <p>You can use any alphanumeric characters in the name, except the less than (&lt;) or greater than (&gt;) characters.</p><b>Max length:</b> 80 characters
    campaign_name: Optional[str] = None
    # Indicates the status of the campaign, such as <code>RUNNING</code>, <code>PAUSED</code>, and <code>ENDED</code>.
    campaign_status: Optional[CampaignStatusEnum] = None
    # The targeting type of the campaign. This value indicates whether the campaign is a manual targeting or smart targeting ad campaign.
    campaign_targeting_type: Optional[CampaignTargetingTypeEnum] = None
    # The channel for the campaign. This value indicates whether the campaign is an Onsite or Offsite advertising campaign. <br><br><b>Valid Values:</b><ul><li><code>ON_SITE</code></li><li><code>OFF_SITE</code></li></ul>
    channels: Optional[list[ChannelEnum]] = None
    # The date and time the campaign ends, in UTC format (<code>yyyy-MM-ddThh:mm:ssZ</code>). If this field is omitted, the campaign will have no defined end date, and will not end until the seller makes a decision to end the campaign with an <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-endcampaign">endCampaign</a> call, or if they update the campaign at a later time with an end date.
    end_date: Optional[str] = None
    # This container includes parameters that define an ad campaign funding strategy. The set of seller-configurable parameters depends on the selected <b>fundingModel</b> value.<br/><br/>Currently, the supported funding models are <code>COST_PER_SALE</code> (CPS) and <code>COST_PER_CLICK</code> (CPC). For onsite ads, the CPC model supports two bidding strategies: <code>FIXED</code> and <code>DYNAMIC</code>.
    funding_strategy: Optional[FundingStrategy] = None
    # The ID of the eBay marketplace where the campaign is hosted.
    marketplace_id: Optional[MarketplaceIdEnum] = None
    # The date and time the campaign starts, in UTC format (<code>yyyy-MM-ddThh:mm:ssZ</code>). For display purposes, convert this time into the local time of the seller.  <p>On the date specified, the service derives the keywords for each listing in the campaign, creates an ad for each listing, and associates each new ad with the campaign. The campaign starts after this process is completed. The amount of time it takes the service to start the campaign depends on the number of listings in the campaign. Call <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaign">getCampaign</a> to check the status of the campaign.</p>
    start_date: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Campaign:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Campaign
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Campaign()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .alert import Alert
        from .campaign_budget import CampaignBudget
        from .campaign_criterion import CampaignCriterion
        from .campaign_status_enum import CampaignStatusEnum
        from .campaign_targeting_type_enum import CampaignTargetingTypeEnum
        from .channel_enum import ChannelEnum
        from .funding_strategy import FundingStrategy
        from .marketplace_id_enum import MarketplaceIdEnum

        from .alert import Alert
        from .campaign_budget import CampaignBudget
        from .campaign_criterion import CampaignCriterion
        from .campaign_status_enum import CampaignStatusEnum
        from .campaign_targeting_type_enum import CampaignTargetingTypeEnum
        from .channel_enum import ChannelEnum
        from .funding_strategy import FundingStrategy
        from .marketplace_id_enum import MarketplaceIdEnum

        fields: dict[str, Callable[[Any], None]] = {
            "alerts": lambda n : setattr(self, 'alerts', n.get_collection_of_object_values(Alert)),
            "budget": lambda n : setattr(self, 'budget', n.get_object_value(CampaignBudget)),
            "campaignCriterion": lambda n : setattr(self, 'campaign_criterion', n.get_object_value(CampaignCriterion)),
            "campaignId": lambda n : setattr(self, 'campaign_id', n.get_str_value()),
            "campaignName": lambda n : setattr(self, 'campaign_name', n.get_str_value()),
            "campaignStatus": lambda n : setattr(self, 'campaign_status', n.get_enum_value(CampaignStatusEnum)),
            "campaignTargetingType": lambda n : setattr(self, 'campaign_targeting_type', n.get_enum_value(CampaignTargetingTypeEnum)),
            "channels": lambda n : setattr(self, 'channels', n.get_collection_of_enum_values(ChannelEnum)),
            "endDate": lambda n : setattr(self, 'end_date', n.get_str_value()),
            "fundingStrategy": lambda n : setattr(self, 'funding_strategy', n.get_object_value(FundingStrategy)),
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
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
        writer.write_collection_of_object_values("alerts", self.alerts)
        writer.write_object_value("budget", self.budget)
        writer.write_object_value("campaignCriterion", self.campaign_criterion)
        writer.write_str_value("campaignId", self.campaign_id)
        writer.write_str_value("campaignName", self.campaign_name)
        writer.write_enum_value("campaignStatus", self.campaign_status)
        writer.write_enum_value("campaignTargetingType", self.campaign_targeting_type)
        writer.write_collection_of_enum_values("channels", self.channels)
        writer.write_str_value("endDate", self.end_date)
        writer.write_object_value("fundingStrategy", self.funding_strategy)
        writer.write_enum_value("marketplaceId", self.marketplace_id)
        writer.write_str_value("startDate", self.start_date)
        writer.write_additional_data_value(self.additional_data)
    

