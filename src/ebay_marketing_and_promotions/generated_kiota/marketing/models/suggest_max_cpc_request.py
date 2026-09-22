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
    from .marketplace_id_enum import MarketplaceIdEnum

@dataclass
class SuggestMaxCpcRequest(AdditionalDataHolder, Parsable):
    """
    This type defines the fields used in the <b>suggestMaxCpc</b> request. To retrieve the suggested <b>maxCpc</b> value for a smart targeting campaign, a seller must specify the listings associated with the campaign, as well as the marketplace on which the campaign is hosted.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A comma delimited array of listing Ids the seller plans to associate with the smart targeting campaign for which the <b>maxCpc</b> will be suggested.
    listing_ids: Optional[list[str]] = None
    # The unique identifier of the marketplace where the listings are hosted. See <a href="/develop/api/sell/request_headers#marketplace-id-values" target="_blank">Marketplace ID values</a> for supported values.
    marketplace_id: Optional[MarketplaceIdEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SuggestMaxCpcRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SuggestMaxCpcRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SuggestMaxCpcRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .marketplace_id_enum import MarketplaceIdEnum

        from .marketplace_id_enum import MarketplaceIdEnum

        fields: dict[str, Callable[[Any], None]] = {
            "listingIds": lambda n : setattr(self, 'listing_ids', n.get_collection_of_primitive_values(str)),
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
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
        writer.write_collection_of_primitive_values("listingIds", self.listing_ids)
        writer.write_enum_value("marketplaceId", self.marketplace_id)
        writer.write_additional_data_value(self.additional_data)
    

