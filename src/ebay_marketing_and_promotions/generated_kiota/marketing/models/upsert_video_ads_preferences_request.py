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
    from .video_ads_preferences import VideoAdsPreferences

@dataclass
class UpsertVideoAdsPreferencesRequest(AdditionalDataHolder, Parsable):
    """
    This request type defines the video ads preference create or update settings for a single listing in a campaign that uses the CPC funding model. It is used both for each listing item in the <b>bulkUpsertVideoAdsPreferences</b> request and as the request body for <b>upsertVideoAdsPreferences</b>.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique eBay listing ID of the listing whose video ads preferences you want to create or update. This value is generated when a listing is created with the <b>Trading API</b> or the <b>Inventory API</b>.
    listing_id: Optional[str] = None
    # The video ads preference settings to apply to the specified listing in a campaign that uses the CPC funding model.
    video_ads_preferences: Optional[VideoAdsPreferences] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpsertVideoAdsPreferencesRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpsertVideoAdsPreferencesRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpsertVideoAdsPreferencesRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .video_ads_preferences import VideoAdsPreferences

        from .video_ads_preferences import VideoAdsPreferences

        fields: dict[str, Callable[[Any], None]] = {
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
        writer.write_str_value("listingId", self.listing_id)
        writer.write_object_value("videoAdsPreferences", self.video_ads_preferences)
        writer.write_additional_data_value(self.additional_data)
    

