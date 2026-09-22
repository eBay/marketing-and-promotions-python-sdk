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

@dataclass
class DiscountBenefit(AdditionalDataHolder, Parsable):
    """
    This type defines the discount as either a monetary amount or a percentage of the sales price.  <p class="tablenote"><b>Important!:</b> You must populate one and only one of the fields in this container: <ul><li><b>amountOffItem</b></li> <li><b>amountOffOrder</b></li> <li><b>percentageOffItem</b></li> <li><b>percentageOffOrder</b></li></ul></p>  <p class="tablenote"><b>Tip:</b> Refer to <a href="/api-docs/sell/static/marketing/pm-specifying-discounts.html" target="_blank">Configuring discounts for threshold discounts</a> for information and examples on how to combine <b>discountBenefit</b> and <b>discountSpecification</b> values to create different types of discounts.</p>
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The monetary amount that is discounted off an item (or items) when the discount criteria is met.  <br><br>For <b>threshold discounts</b>, where the buyer triggers the discount, the valid values for this field are:  <br>&nbsp; <code>5</code>, <code>6</code>, <code>7</code>, <code>8</code>, <code>9</code>, <code>10</code>, <code>15</code>, <code>20</code>, <code>25</code>, <br> &nbsp; <code>30<c/ode>, <code>35</code>, <code>40</code>, <code>45</code>, <code>50</code>, <code>55</code>, <code>60</code>, <code>65</code>, <br> &nbsp; <code>70</code>, <code>75</code>, <code>80</code>, <code>85</code>, <code>90</code>, <code>95</code>, <code>100/<code>, <code>110</code>, <br> &nbsp; <code>120</code>, <code>125</code>, <code>150</code>, <code>200</code>, <code>250</code>  <br><br>For <b>markdown</b> discounts, the range is greater, as outlined below and detailed more precisely <a href="/api-docs/sell/static/marketing/pm-amountoffitems-values.html" target="_blank">here</a>: <ul><li>$1 increments from $5 to $100</li><li>$5 increments from $105 to $1,000</li><li>$100 increments from $1,100 to $15,000</li></ul>
    amount_off_item: Optional[Amount] = None
    # Used for threshold discounts, this is the monetary amount that is discounted off an order when the discount criteria is met. Because this field is valid only for orders, it's not a valid combination to use with markdown discounts.  <br><br><b>Valid values</b> for the associated <code>amountOffOrder.</code><b>value</b> field:  <br> &nbsp; <code>5</code>, <code>6</code>, <code>7</code>, <code>8</code>, <code>9</code>, <code>10</code>, <code>15</code>, <code>20</code>, <code>25</code>, <br> &nbsp; <code>30</code>, <code>35</code>, <code>40</code>, <code>45</code>, <code>50</code>, <code>55</code>, <code>60</code>, <code>65</code>, <br> &nbsp; <code>70</code>, <code>75</code>, <code>80</code>, <code>85</code>, <code>90</code>, <code>95</code>, <code>100</code>, <code>110</code>, <br> &nbsp; <code>120</code>, <code>125</code>, <code>150</code>, <code>200</code>, <code>250</code>
    amount_off_order: Optional[Amount] = None
    # The percentage applied to the sales price that is discounted off the discounted item (or items) when the discount criteria is met.  <br><br>Valid integer values for percentage off: &nbsp;&nbsp;<b>Min:</b> <code>5</code> &nbsp;&nbsp;<b>Max:</b> <code>80</code>
    percentage_off_item: Optional[str] = None
    # Used for threshold discounts, this is the percentage of the order price that is discounted off the order when the discount criteria is met. This field is not value for markdown discounts.  <br><br>Valid integer values for ORDER_DISCOUNT discounts: &nbsp;&nbsp;<b>Min:</b> <code>5</code> &nbsp;&nbsp;<b>Max:</b> <code>80</code>  <br><br>For VOLUME_DISCOUNT discounts: Must be set to <code>0</code> for the first discount rule.
    percentage_off_order: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DiscountBenefit:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DiscountBenefit
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DiscountBenefit()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "amountOffItem": lambda n : setattr(self, 'amount_off_item', n.get_object_value(Amount)),
            "amountOffOrder": lambda n : setattr(self, 'amount_off_order', n.get_object_value(Amount)),
            "percentageOffItem": lambda n : setattr(self, 'percentage_off_item', n.get_str_value()),
            "percentageOffOrder": lambda n : setattr(self, 'percentage_off_order', n.get_str_value()),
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
        writer.write_object_value("amountOffItem", self.amount_off_item)
        writer.write_object_value("amountOffOrder", self.amount_off_order)
        writer.write_str_value("percentageOffItem", self.percentage_off_item)
        writer.write_str_value("percentageOffOrder", self.percentage_off_order)
        writer.write_additional_data_value(self.additional_data)
    

