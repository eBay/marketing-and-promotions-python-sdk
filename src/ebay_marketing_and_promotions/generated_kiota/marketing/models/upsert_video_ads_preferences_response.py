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
    from .error_detail_v3 import ErrorDetailV3

@dataclass
class UpsertVideoAdsPreferencesResponse(AdditionalDataHolder, Parsable):
    """
    This response type contains the result of a video ads preference create or update operation for a single listing. It is returned as the response body for <b>upsertVideoAdsPreferences</b> and as the per-listing result type in <b>bulkUpsertVideoAdsPreferences</b>. It contains the outcome of the attempted video ads preference create or update operation for a single listing, including the listing ID, status code, and any errors associated with that listing.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A list of errors associated with the specified listing ID for the attempted video ads preference update. In a bulk response, this value applies to the individual listing result item.
    errors: Optional[list[ErrorDetailV3]] = None
    # The unique eBay listing ID for the listing that was updated or attempted (this ID was generated when the listing was created).
    listing_id: Optional[str] = None
    # The HTTP status code returned for each listing that the seller attempted to update, whether for a single listing or for an individual listing within a bulk response.
    status_code: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpsertVideoAdsPreferencesResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpsertVideoAdsPreferencesResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpsertVideoAdsPreferencesResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .error_detail_v3 import ErrorDetailV3

        from .error_detail_v3 import ErrorDetailV3

        fields: dict[str, Callable[[Any], None]] = {
            "errors": lambda n : setattr(self, 'errors', n.get_collection_of_object_values(ErrorDetailV3)),
            "listingId": lambda n : setattr(self, 'listing_id', n.get_str_value()),
            "statusCode": lambda n : setattr(self, 'status_code', n.get_int_value()),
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
        writer.write_collection_of_object_values("errors", self.errors)
        writer.write_str_value("listingId", self.listing_id)
        writer.write_int_value("statusCode", self.status_code)
        writer.write_additional_data_value(self.additional_data)
    

