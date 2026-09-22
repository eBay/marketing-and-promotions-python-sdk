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
    from .amount import Amount
    from .category_scope_enum import CategoryScopeEnum

@dataclass
class SelectionRule(AdditionalDataHolder, Parsable):
    """
    This type defines all rules/inclusion filters used to add listings to campaigns or discounts. Use of the specific fields is different for campaigns or discounts. See <a href= "/api-docs/sell/static/marketing/using-the-selectionrules-container.html " target="_blank">Using the selectionRules container</a>.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # An array of product brands. For more details, see <a href="/api-docs/sell/static/marketing/using-the-selectionrules-container.html " target="_blank">Using the selectionRules container</a>.
    brands: Optional[list[str]] = None
    # This field contains an array of the associated category ID(s).<br><br>For <a href= "/api-docs/sell/static/marketing/using-the-selectionrules-container.html#Promotio " target="_blank">Item discounts</a>, a single-item array containing the category ID associated with the discounts. Required when used in an Item discount and either specifying a <b>selectionRules</b> container or when <b>inventoryCriterionType</b> is set to <code>INVENTORY_BY_RULE</code>.<br><br>For <a href= "/api-docs/sell/static/marketing/using-the-selectionrules-container.html#Campaign " target="_blank">Promoted Listing campaigns</a>, an array of category ID(s) associated with the campaign. <br><br>For information on how to get category IDs, see <a href= "/api-docs/sell/static/marketing/using-the-selectionrules-container.html#eBay " target="_blank">eBay Marketplace category IDs</a> and <a href= "/api-docs/sell/static/marketing/using-the-selectionrules-container.html#Seller " target="_blank">Seller store category IDs</a>
    category_ids: Optional[list[str]] = None
    # This enumerated value indicates if the category ID for the item is an identifier for eBay categories or for a seller's eBay store categories. <br><br>For <a href= "/api-docs/sell/static/marketing/using-the-selectionrules-container.html#Campaign " target="_blank">Promoted Listing campaigns</a>, this field includes the type of the category ID for the item(s) to be included in the campaign.<br><br>For <a href= "/api-docs/sell/static/marketing/using-the-selectionrules-container.html#Promotio " target="_blank">Item discounts</a>, this field identifies the scope for the corresponding array as eBay categories or for a seller's eBay store categories. Required when used in an Item discount and <b>inventoryCriterionType</b> is set to <code>INVENTORY_BY_RULE</code>. 
    category_scope: Optional[CategoryScopeEnum] = None
    # A comma-separated list of unique identifiers for the conditions of listings to be included<br><br>For <a href= "/api-docs/sell/static/marketing/using-the-selectionrules-container.html#Campaign " target="_blank">Promoted Listing campaigns</a>, refer to <a href= "/api-docs/sell/static/marketing/pl-campaign-flow-pls.html#add-by-rule " target="_blank">Add items to the campaign</a>. Up to four IDs can be specified.<br><br>For <a href= "/api-docs/sell/static/marketing/using-the-selectionrules-container.html#Promotio " target="_blank">Item discounts</a>, refer to <a href= "/api-docs/sell/static/metadata/condition-id-values.html " target="_blank">Item condition ID and name values</a>.
    listing_condition_ids: Optional[list[str]] = None
    # This container sets the maximum price threshold. For more details, see <a href= "/api-docs/sell/marketing/resources/using-the-selectionrules-container.html " target="_blank">Using the selectionRules container</a>.
    max_price: Optional[Amount] = None
    # This container sets the minimum price threshold. For more details, see <a href= "/api-docs/sell/marketing/resources/using-the-selectionrules-container.html " target="_blank">Using the selectionRules container</a>.
    min_price: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SelectionRule:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SelectionRule
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SelectionRule()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .category_scope_enum import CategoryScopeEnum

        from .amount import Amount
        from .category_scope_enum import CategoryScopeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "brands": lambda n : setattr(self, 'brands', n.get_collection_of_primitive_values(str)),
            "categoryIds": lambda n : setattr(self, 'category_ids', n.get_collection_of_primitive_values(str)),
            "categoryScope": lambda n : setattr(self, 'category_scope', n.get_enum_value(CategoryScopeEnum)),
            "listingConditionIds": lambda n : setattr(self, 'listing_condition_ids', n.get_collection_of_primitive_values(str)),
            "maxPrice": lambda n : setattr(self, 'max_price', n.get_object_value(Amount)),
            "minPrice": lambda n : setattr(self, 'min_price', n.get_object_value(Amount)),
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
        writer.write_collection_of_primitive_values("brands", self.brands)
        writer.write_collection_of_primitive_values("categoryIds", self.category_ids)
        writer.write_enum_value("categoryScope", self.category_scope)
        writer.write_collection_of_primitive_values("listingConditionIds", self.listing_condition_ids)
        writer.write_object_value("maxPrice", self.max_price)
        writer.write_object_value("minPrice", self.min_price)
        writer.write_additional_data_value(self.additional_data)
    

