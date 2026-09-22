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
class AdResponse(AdditionalDataHolder, Parsable):
    """
    This type defines the fields returned in an ad response.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A unique eBay-assigned ID for an ad group in a priority strategy campaign that uses the Cost Per Click (CPC) funding model.<span class="tablenote"><b>Note:</b> This field will always be returned for  campaigns that use the CPC funding model. It will not be returned for campaigns that use the Cost Per Sale (CPS) funding model.</span>
    ad_group_id: Optional[str] = None
    # A unique eBay-assigned ID for an ad. This ID is generated when an ad is created.<span class="tablenote"><b>Note:</b>This field is only returned when an ad is successfully created for the corresponding listing.</span>
    ad_id: Optional[str] = None
    # An array of errors associated with the request.
    errors: Optional[list[ErrorDetailV3]] = None
    # The getAd URI that points to the ad.<span class="tablenote"><b>Note:</b>This field is only returned when an ad is successfully created for the corresponding listing.</span>
    href: Optional[str] = None
    # A unique eBay-assigned ID for a listing that is generated when the listing is created.
    listing_id: Optional[str] = None
    # An HTTP status code indicating if the corresponding ad was successfully created or not. <code>200 Successful</code> should be returned for successfully created ads.<span class="tablenote"><b>Note:</b>A status code is returned for each ad that the seller creates, or attempts to create.</span>
    status_code: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AdResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AdResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AdResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .error_detail_v3 import ErrorDetailV3

        from .error_detail_v3 import ErrorDetailV3

        fields: dict[str, Callable[[Any], None]] = {
            "adGroupId": lambda n : setattr(self, 'ad_group_id', n.get_str_value()),
            "adId": lambda n : setattr(self, 'ad_id', n.get_str_value()),
            "errors": lambda n : setattr(self, 'errors', n.get_collection_of_object_values(ErrorDetailV3)),
            "href": lambda n : setattr(self, 'href', n.get_str_value()),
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
        writer.write_str_value("adGroupId", self.ad_group_id)
        writer.write_str_value("adId", self.ad_id)
        writer.write_collection_of_object_values("errors", self.errors)
        writer.write_str_value("href", self.href)
        writer.write_str_value("listingId", self.listing_id)
        writer.write_int_value("statusCode", self.status_code)
        writer.write_additional_data_value(self.additional_data)
    

