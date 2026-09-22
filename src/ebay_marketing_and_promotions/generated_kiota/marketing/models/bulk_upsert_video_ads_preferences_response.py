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
    from .upsert_video_ads_preferences_response import UpsertVideoAdsPreferencesResponse

@dataclass
class BulkUpsertVideoAdsPreferencesResponse(AdditionalDataHolder, Parsable):
    """
    The base response container returned by the <b>bulkUpsertVideoAdsPreferences</b> operation. It contains the per-listing results for each attempted video ads preference update in the bulk request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # An array of per-listing results for the bulk request. Each element contains the outcome of the attempted video ads preference update for one listing.
    responses: Optional[list[UpsertVideoAdsPreferencesResponse]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BulkUpsertVideoAdsPreferencesResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BulkUpsertVideoAdsPreferencesResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BulkUpsertVideoAdsPreferencesResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .upsert_video_ads_preferences_response import UpsertVideoAdsPreferencesResponse

        from .upsert_video_ads_preferences_response import UpsertVideoAdsPreferencesResponse

        fields: dict[str, Callable[[Any], None]] = {
            "responses": lambda n : setattr(self, 'responses', n.get_collection_of_object_values(UpsertVideoAdsPreferencesResponse)),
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
        writer.write_collection_of_object_values("responses", self.responses)
        writer.write_additional_data_value(self.additional_data)
    

