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
class DiscountSpecification(AdditionalDataHolder, Parsable):
    """
    This type defines the criteria for when the discounts trigger, such as the minimum quantity the buyer must purchase before the discount kicks in. The discount is applied each time the criteria defined by this container is met.  <p><b>Note:</b> When configuring the rules that govern when the discounts are applied, populate just one of the following fields in the <b>discountSpecification</b> container:</p>  <ul><li><b>minAmount</b></li> <li><b>minQuantity</b></li> <li><b>forEachQuantity</b></li> <li><b>forEachAmount</b></li></ul> <p class="tablenote"><b>Tip:</b> Refer to <a href="/api-docs/sell/static/marketing/pm-specifying-discounts.html" target="_blank">Configuring threshold discounts</a> for information and examples on how to combine <b>discountBenefit</b> and <b>discountSpecification</b> to create different types of discounts.</p>
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The monetary amount that must be spent on discounted items before the discount is applied.  <br><br><b>Valid values</b> for the associated <code>forEachAmount</code> <b>value</b> field: <br><code>5</code>, <code>10</code>, <code>15</code>, <code>20</code>, <code>25</code>, <code>30</code>, <code>35</code>, <code>40</code>, <code>45</code>, <code>49</code>, <br> &nbsp; <code>50</code>, <code>55</code>, <code>59</code>, <code>60</code>, <code>65</code>, <code>69</code>, <code>70</code>, <code>75</code>, <code>79</code>, <code>80</code>, <br> &nbsp; <code>85</code>, <code>89</code>, <code>90</code>, <code>95</code>, <code>99</code>, <code>100</code>, <code>110</code>, <code>120</code>, <code>125</code>, <br> &nbsp; <code>149</code>, <code>150</code>, <code>175</code>, <code>199</code>, <code>200</code>, <code>249</code>, <code>250</code>, <code>299</code>, <br> &nbsp; <code>300</code>, <code>350</code>, <code>399</code>, <code>400</code>, <code>450</code>, <code>499</code>, <code>500</code>
    for_each_amount: Optional[Amount] = None
    # The number of items that must be purchased in order to qualify for the discount.  <br><br><b>Valid values:</b> <br>&nbsp; <code>1</code>, <code>2</code>, <code>3</code>, <code>4</code>, <code>5</code>, <code>6</code>, <code>7</code>, <code>8</code>, <code>9</code>, <code>10</code>, <code>11</code>, <br> &nbsp; <code>12</code>, <code>13</code>, <code>14</code>, <code>15</code>, <code>16</code>, <code>17</code>, <code>18</code>, <code>19</code> <br> &nbsp; <code>20</code>, <code>25</code>, <code>50</code>, <code>75</code>, <code>1001</code>, <code>2</code>, <code>3</code>, <code>4</code>, <code>5</code>, <code>6</code>, <code>7</code>, <code>8</code>, <code>9</code>, <code>10</code>, <code>11</code>, <br> &nbsp; <code>12</code>, <code>13</code>, <code>14</code>, <code>15</code>, <code>16</code>, <code>17</code>, <code>18</code>, <code>19</code> <br> &nbsp; <code>20</code>, <code>25</code>, <code>50</code>, <code>75</code>, <code>100</code>
    for_each_quantity: Optional[int] = None
    # Known as the "threshold amount", the minimum dollar amount that needs to be spent on discounted items in order to qualify for the discount.  <br><br><b>Valid values</b> for the associated <code>minAmount</code> <b>value</b> field: <br> &nbsp; <code>5</code>, <code>10</code>, <code>15</code>, <code>20</code>, <code>25</code>, <code>30</code>, <code>35</code>, <code>40</code>, <code>45</code>, <code>49</code>, <br> &nbsp; <code>50</code>, <code>55</code>, <code>59</code>, <code>60</code>, <code>65</code>, <code>69</code>, <code>70</code>, <code>75</code>, <code>79</code>, <code>80</code>, <br> &nbsp; <code>85</code>, <code>89</code>, <code>90</code>, <code>95</code>, <code>99</code>, <code>100</code>, <code>110</code>, <code>120</code>, <br> &nbsp; <code>125</code>, <code>149</code>, <code>150</code>, <code>175</code>, <code>199</code>, <code>200</code>, <code>249</code>, <code>250</code>, <code>299</code>, <br> &nbsp; <code>300</code>, <code>350</code>, <code>399</code>, <code>400</code>, <code>450</code>, <code>499</code>, <code>500</code>
    min_amount: Optional[Amount] = None
    # The minimum quantity of discounted items that needs to be bought in order to qualify for the discount.  <br><br><b>Valid values:</b> <br> &nbsp; <code>1</code>, <code>2</code>, <code>3</code>, <code>4</code>, <code>5</code>, <code>6</code>, <code>7</code>, <code>8</code>, <code>9</code>, <code>10</code>, <code>11</code>, <br> &nbsp; <code>12</code>, <code>13</code>, <code>14</code>, <code>15</code>, <code>16</code>, <code>17</code>, <code>18</code>, <code>19</code> <br> &nbsp; <code>20</code>, <code>25</code>, <code>50</code>, <code>75</code>, <code>100</code>
    min_quantity: Optional[int] = None
    # Use this field to configure "Buy One Get One" (or <b>BOGO</b>) discounts.  <br><br>You must couple this field with <b>forEachQuantity</b> and an <b>amountOffItem</b> or <b>percentOffItem</b> field to configure your BOGO discount. This field is not valid with order-based discounts. <br><br>The value of this field represents the number of items to be discounted when other discount criteria is met. For example, when the buyer adds the number of items identified by the <b>forEachQuantity</b> value to their cart, they are then eligible to receive the stated discount from an additional number of like items (the number of which is identified by this field) when they add those items to their cart. To receive the discount, the buyer must purchase the number of items indicated by  <b>forEachQuantity</b> <i>plus</i> the number indicated by this field.  <br><br><b>Valid values:</b> <br> &nbsp; <code>1</code>, <code>2</code>, <code>3</code>, <code>4</code>, <code>5</code>, <code>6</code>, <code>7</code>, <code>8</code>, <code>9</code>, <code>10</code>
    number_of_discounted_items: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DiscountSpecification:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DiscountSpecification
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DiscountSpecification()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "forEachAmount": lambda n : setattr(self, 'for_each_amount', n.get_object_value(Amount)),
            "forEachQuantity": lambda n : setattr(self, 'for_each_quantity', n.get_int_value()),
            "minAmount": lambda n : setattr(self, 'min_amount', n.get_object_value(Amount)),
            "minQuantity": lambda n : setattr(self, 'min_quantity', n.get_int_value()),
            "numberOfDiscountedItems": lambda n : setattr(self, 'number_of_discounted_items', n.get_int_value()),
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
        writer.write_object_value("forEachAmount", self.for_each_amount)
        writer.write_int_value("forEachQuantity", self.for_each_quantity)
        writer.write_object_value("minAmount", self.min_amount)
        writer.write_int_value("minQuantity", self.min_quantity)
        writer.write_int_value("numberOfDiscountedItems", self.number_of_discounted_items)
        writer.write_additional_data_value(self.additional_data)
    

