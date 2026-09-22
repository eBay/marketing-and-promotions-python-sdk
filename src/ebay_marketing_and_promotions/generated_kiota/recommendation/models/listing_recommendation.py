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
    from .marketing_recommendation import MarketingRecommendation

@dataclass
class ListingRecommendation(AdditionalDataHolder, Parsable):
    """
    A complex type that contains the ID of an actively listed item and a set of related listing recommendations. The recommendations contain information the seller can use to optimize their listing configurations.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # An ID that identifies the active listing associated with the eBay recommendations.
    listing_id: Optional[str] = None
    # This return object provides the eBay recommendations and information related to the associated listing ID.  <br><br>The container currently returns the <code>AD</code> recommendation type, which contains information that sellers can use to configure Promoted Listings ad campaigns.  <br><br>This container is returned with each <b>ListingRecommendation</b> object, <i>except</i> when: <ul><li>The listing ID is not eligible for Promoted Listings</li> <li>The listing ID is currently in a Promoted Listings campaign</li> <li>The listing ID is invalid</li></ul>
    marketing: Optional[MarketingRecommendation] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ListingRecommendation:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ListingRecommendation
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ListingRecommendation()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .marketing_recommendation import MarketingRecommendation

        from .marketing_recommendation import MarketingRecommendation

        fields: dict[str, Callable[[Any], None]] = {
            "listingId": lambda n : setattr(self, 'listing_id', n.get_str_value()),
            "marketing": lambda n : setattr(self, 'marketing', n.get_object_value(MarketingRecommendation)),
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
        writer.write_object_value("marketing", self.marketing)
        writer.write_additional_data_value(self.additional_data)
    

