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
    from .negative_keyword_match_type_enum import NegativeKeywordMatchTypeEnum

@dataclass
class NegativeKeywordResponse(AdditionalDataHolder, Parsable):
    """
    A type that defines the negative keyword response.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A unique identifier for an ad group that is generated when an ad group is first created and associated with a campaign.
    ad_group_id: Optional[str] = None
    # A unique eBay-assigned ID for a campaign. This ID is generated when a campaign is created.
    campaign_id: Optional[str] = None
    # This container will be returned if there is an issue creating the corresponding negative keyword.
    errors: Optional[list[ErrorDetailV3]] = None
    # The URI for the negative keyword, which is used to retrieve the negative keyword. This URI will be returned for each successfully created negative keyword.
    href: Optional[str] = None
    # A unique eBay-assigned ID for a negative keyword. This negative keyword ID will be generated for each successfully created negative keyword.
    negative_keyword_id: Optional[str] = None
    # The match type for the negative keyword.<br /><br /><span class="tablenote"><span style="color:#004680"><strong>Note:</strong></span> Broad matching of negative keywords is not currently supported.</span><br /><b>Valid Values:</b><ul><li><code>EXACT</code></li><li><code>PHRASE</code></li></ul>
    negative_keyword_match_type: Optional[NegativeKeywordMatchTypeEnum] = None
    # The text for the negative keyword.
    negative_keyword_text: Optional[str] = None
    # The status of the request to create a negative keyword. This field indicates whether the process was successful or not.
    status_code: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> NegativeKeywordResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: NegativeKeywordResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return NegativeKeywordResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .error_detail_v3 import ErrorDetailV3
        from .negative_keyword_match_type_enum import NegativeKeywordMatchTypeEnum

        from .error_detail_v3 import ErrorDetailV3
        from .negative_keyword_match_type_enum import NegativeKeywordMatchTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "adGroupId": lambda n : setattr(self, 'ad_group_id', n.get_str_value()),
            "campaignId": lambda n : setattr(self, 'campaign_id', n.get_str_value()),
            "errors": lambda n : setattr(self, 'errors', n.get_collection_of_object_values(ErrorDetailV3)),
            "href": lambda n : setattr(self, 'href', n.get_str_value()),
            "negativeKeywordId": lambda n : setattr(self, 'negative_keyword_id', n.get_str_value()),
            "negativeKeywordMatchType": lambda n : setattr(self, 'negative_keyword_match_type', n.get_enum_value(NegativeKeywordMatchTypeEnum)),
            "negativeKeywordText": lambda n : setattr(self, 'negative_keyword_text', n.get_str_value()),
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
        writer.write_str_value("campaignId", self.campaign_id)
        writer.write_collection_of_object_values("errors", self.errors)
        writer.write_str_value("href", self.href)
        writer.write_str_value("negativeKeywordId", self.negative_keyword_id)
        writer.write_enum_value("negativeKeywordMatchType", self.negative_keyword_match_type)
        writer.write_str_value("negativeKeywordText", self.negative_keyword_text)
        writer.write_int_value("statusCode", self.status_code)
        writer.write_additional_data_value(self.additional_data)
    

