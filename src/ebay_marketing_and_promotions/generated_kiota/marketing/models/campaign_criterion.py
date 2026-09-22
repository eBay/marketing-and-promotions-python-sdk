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
    from .criterion_type_enum import CriterionTypeEnum
    from .selection_rule import SelectionRule

@dataclass
class CampaignCriterion(AdditionalDataHolder, Parsable):
    """
    This type defines the fields for specifying the criterion (selection rule) settings of an ad campaign. If you populate the campaignCriterion object in your <b>createCampaign</b> request, ads for the campaign are created by rule for the listings that meet the criteria you specify, and these ads are associated with the newly created campaign.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A field used to indicate whether listings shall be automatically added to, or removed from, a Promoted Listings campaign based on the rules that have been configured for the campaign.<br /><br />If set to <code>true</code>, eBay adds all listings matching the campaign criterion to the campaign, including any new listings created from the items in a seller's inventory.<br /><br /><b>Default:</b> <code>false</code>
    auto_select_future_inventory: Optional[bool] = None
    # This enum defines the criterion (selection rule) types. Currently, the only criterion type supported is <code>INVENTORY_PARTITION</code>, and you must specify this value if you manage your items with the Inventory API and you want to include items based on their inventory reference IDs.  <br><br>Do not include this field if you manage your listings with Trading API/legacy model.
    criterion_type: Optional[CriterionTypeEnum] = None
    # This container shows all of the rules/inclusion filters used to add listings to the campaign. For information on using the contained fields, see <a href= "/api-docs/sell/static/marketing/using-the-selectionrules-container.html#Campaign " target="_blank">Promoted Listing campaigns</a>.
    selection_rules: Optional[list[SelectionRule]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CampaignCriterion:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CampaignCriterion
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CampaignCriterion()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .criterion_type_enum import CriterionTypeEnum
        from .selection_rule import SelectionRule

        from .criterion_type_enum import CriterionTypeEnum
        from .selection_rule import SelectionRule

        fields: dict[str, Callable[[Any], None]] = {
            "autoSelectFutureInventory": lambda n : setattr(self, 'auto_select_future_inventory', n.get_bool_value()),
            "criterionType": lambda n : setattr(self, 'criterion_type', n.get_enum_value(CriterionTypeEnum)),
            "selectionRules": lambda n : setattr(self, 'selection_rules', n.get_collection_of_object_values(SelectionRule)),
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
        writer.write_bool_value("autoSelectFutureInventory", self.auto_select_future_inventory)
        writer.write_enum_value("criterionType", self.criterion_type)
        writer.write_collection_of_object_values("selectionRules", self.selection_rules)
        writer.write_additional_data_value(self.additional_data)
    

