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
    from .alert import Alert
    from .inventory_reference_type_enum import InventoryReferenceTypeEnum
    from .video_ads_preferences import VideoAdsPreferences

@dataclass
class Ad(AdditionalDataHolder, Parsable):
    """
    A type that defines the fields for an ad.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A unique eBay-assigned ID for an ad group in a campaign that uses the Cost Per Click (CPC) funding model. This ID is created after a successful <a href="/develop/api/sell/marketing_api#sell-marketing_api-ad_group-createadgroup">createAdGroup</a> call, and all ad groups must be associated with a CPC campaign.
    ad_group_id: Optional[str] = None
    # A unique eBay-assigned ID that is generated when the ad is created.
    ad_id: Optional[str] = None
    # The current status of the CPC ad.<br /><br /><b>Valid Values:</b><ul><li><code>ACTIVE</code></li><li><code>PAUSED</code></li><li><code>ARCHIVED</code></li></ul><span class="tablenote"><b>Note:</b> This type only applies to the Cost Per Click (CPC) funding model; it does not apply to the Cost Per Sale (CPS) funding model.</span>
    ad_status: Optional[AdStatusEnum] = None
    # An array containing alert messages for the ad.
    alerts: Optional[list[Alert]] = None
    # The user-defined <b>bid percentage</b> (also known as the <i>ad rate</i>) sets the level that eBay increases the visibility in search results for the associated listing. The higher the <b>bidPercentage</b> value, the more eBay promotes the listing.  <br><br>The value specified here is also used to calculate the Promoted Listings fee. This percentage value is multiplied by the final sales price to determine the fee. <br><br>The Promoted Listings fee is determined at the time the transaction completes and the seller is assessed the fee only when an item sells through a Promoted Listings ad campaign. <br><br>The <b>bidPercentage</b> is a single precision value that is guided by the following rules: <ul><li>These values are <b>valid</b>:<br>&nbsp;&nbsp;&nbsp;<code>4.1</code>, &nbsp;&nbsp;&nbsp;<code>5.0</code>, &nbsp;&nbsp;&nbsp;<code>5.5</code>, ...</li>  <li>These values are <b>not valid</b>:<br /> &nbsp;&nbsp;&nbsp;<code>0.01</code>, &nbsp;&nbsp;&nbsp;<code>10.75</code>, &nbsp;&nbsp;&nbsp;<code>99.99</code>,<br /> &nbsp;&nbsp;&nbsp;and so on.</li></ul>This is default bid percentage for the campaigns using the Cost Per Sale (CPS) funding model, and this value will be overridden by any ads in the campaign that have their own set bid percentages.<br /><br />If a bid percentage is not provided for an ad, eBay uses the default bid percentage of the associated campaign.<br /><br /><span class="tablenote"><b>Note:</b>This field will always be returned for campaigns that use the Cost Per Sale (CPS) funding model. It will not be returned for campaigns that use the Cost Per Click (CPC) funding model.</span><br><span class="tablenote"><b>Note:</b> This field has a minimum value of <code>2.0</code> and a maximum value of <code>100.0</code>.</span>
    bid_percentage: Optional[str] = None
    # An ID that identifies a single-item listing or multiple-variation listing that is managed with the <a href="/api-docs/sell/inventory/resources/methods" title="Inventory API Reference" target="_blank">Inventory API</a>. <p>The <i>inventory reference ID</i> is a seller-defined value that can be either an <b>SKU</b> for a single-item listing or an <b>inventoryItemGroupKey</b> for a multiple-value listing.</p>  <p>An <i>inventoryItemGroupKey</i> is a value that the seller defines to indicate a listing that's the parent of an inventory item group (a multiple-variation listing, such as a listing for a shirt that's available in multiple sizes and colors).</p><p>This field is only returned if the ad is associated with a SKU or an inventory item group value.</p>
    inventory_reference_id: Optional[str] = None
    # The enumeration value returned here indicates the type of listing the inventoryReferenceId references. The value returned here will be <code>INVENTORY_ITEM</code> for a single-variation listing, or <code>INVENTORY_ITEM_GROUP</code> for a multiple-variation listing. <p>This field is only returned if the ad is associated with a SKU or an inventory item group value.</p>
    inventory_reference_type: Optional[InventoryReferenceTypeEnum] = None
    # A unique eBay-assigned ID that is generated when a listing is created.
    listing_id: Optional[str] = None
    # A container for the details of video ads that are associated with an ad. This container is returned only when the <b>fieldgroups</b> query parameter is set to <code>VIDEO</code>.
    video_ads_preferences: Optional[VideoAdsPreferences] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Ad:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Ad
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Ad()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .ad_status_enum import AdStatusEnum
        from .alert import Alert
        from .inventory_reference_type_enum import InventoryReferenceTypeEnum
        from .video_ads_preferences import VideoAdsPreferences

        from .ad_status_enum import AdStatusEnum
        from .alert import Alert
        from .inventory_reference_type_enum import InventoryReferenceTypeEnum
        from .video_ads_preferences import VideoAdsPreferences

        fields: dict[str, Callable[[Any], None]] = {
            "adGroupId": lambda n : setattr(self, 'ad_group_id', n.get_str_value()),
            "adId": lambda n : setattr(self, 'ad_id', n.get_str_value()),
            "adStatus": lambda n : setattr(self, 'ad_status', n.get_enum_value(AdStatusEnum)),
            "alerts": lambda n : setattr(self, 'alerts', n.get_collection_of_object_values(Alert)),
            "bidPercentage": lambda n : setattr(self, 'bid_percentage', n.get_str_value()),
            "inventoryReferenceId": lambda n : setattr(self, 'inventory_reference_id', n.get_str_value()),
            "inventoryReferenceType": lambda n : setattr(self, 'inventory_reference_type', n.get_enum_value(InventoryReferenceTypeEnum)),
            "listingId": lambda n : setattr(self, 'listing_id', n.get_str_value()),
            "videoAdsPreferences": lambda n : setattr(self, 'video_ads_preferences', n.get_object_value(VideoAdsPreferences)),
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
        writer.write_str_value("adGroupId", self.ad_group_id)
        writer.write_str_value("adId", self.ad_id)
        writer.write_enum_value("adStatus", self.ad_status)
        writer.write_collection_of_object_values("alerts", self.alerts)
        writer.write_str_value("bidPercentage", self.bid_percentage)
        writer.write_str_value("inventoryReferenceId", self.inventory_reference_id)
        writer.write_enum_value("inventoryReferenceType", self.inventory_reference_type)
        writer.write_str_value("listingId", self.listing_id)
        writer.write_object_value("videoAdsPreferences", self.video_ads_preferences)
        writer.write_additional_data_value(self.additional_data)
    

