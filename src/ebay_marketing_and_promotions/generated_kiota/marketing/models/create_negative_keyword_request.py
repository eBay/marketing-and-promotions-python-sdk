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
    from .negative_keyword_match_type_enum import NegativeKeywordMatchTypeEnum

@dataclass
class CreateNegativeKeywordRequest(AdditionalDataHolder, Parsable):
    """
    A type that defines the fields for the <b>CreateNegativeKeyword</b> request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This adGroupId is created when an ad group is first created and associated with a campaign. This is the ad group to which the corresponding negative keyword will be added.<br /><br />Use the  <a href="/develop/api/sell/marketing_api#sell-marketing_api-ad_group-getadgroups">getAdGroups</a> method to retrieve the ad group IDs for a seller.</span><br /><br /><i>Required if</i> the negative keyword is being created at the ad group level.
    ad_group_id: Optional[str] = None
    # This path parameter specifies the unique eBay-assigned identifier of the ad campaign associated with the set of negative keywords being created. <br><br> Use the <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaigns">getCampaigns</a> method to retrieve campaign IDs.<br /><br /><i>Required if</i> the negative keyword is being created at the ad group level.
    campaign_id: Optional[str] = None
    # A field that defines the match type for the negative keyword.<br /><br /><span class="tablenote"><span style="color:#004680"><strong>Note:</strong></span> Broad matching of negative keywords is not currently supported.</span><br /><b>Valid Values:</b><ul><li><code>EXACT</code></li><li><code>PHRASE</code></li></ul>
    negative_keyword_match_type: Optional[NegativeKeywordMatchTypeEnum] = None
    # The negative keyword text.
    negative_keyword_text: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateNegativeKeywordRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateNegativeKeywordRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateNegativeKeywordRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .negative_keyword_match_type_enum import NegativeKeywordMatchTypeEnum

        from .negative_keyword_match_type_enum import NegativeKeywordMatchTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "adGroupId": lambda n : setattr(self, 'ad_group_id', n.get_str_value()),
            "campaignId": lambda n : setattr(self, 'campaign_id', n.get_str_value()),
            "negativeKeywordMatchType": lambda n : setattr(self, 'negative_keyword_match_type', n.get_enum_value(NegativeKeywordMatchTypeEnum)),
            "negativeKeywordText": lambda n : setattr(self, 'negative_keyword_text', n.get_str_value()),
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
        writer.write_enum_value("negativeKeywordMatchType", self.negative_keyword_match_type)
        writer.write_str_value("negativeKeywordText", self.negative_keyword_text)
        writer.write_additional_data_value(self.additional_data)
    

