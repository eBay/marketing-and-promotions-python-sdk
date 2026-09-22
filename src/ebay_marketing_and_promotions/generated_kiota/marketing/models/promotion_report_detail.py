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
    from .promotion_type_enum import PromotionTypeEnum

@dataclass
class PromotionReportDetail(AdditionalDataHolder, Parsable):
    """
    <span class="tablenote"><b>Note:</b> As of July 8th 2024, <i>promotions</i> are now being referred to as <i>discounts</i> on Seller Hub and eBay help pages. Sell Marketing API documentation has been updated to reflect this product name change, but note that no API interface changes have been made.</span><br>This type defines the fields in a discount-level report.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The <i>average item discount</i> is the average discount that has been applied to each item being discounted. This value is calculated as follows:  <br><br><b>totalDiscount</b> / <b>itemsSoldQuantity</b> = <b>averageItemDiscount</b>
    average_item_discount: Optional[Amount] = None
    # The <i>average item revenue</i> is the average revenue that has been received for each item being discounted.. This value is calculated as follows:  <br><br><b>totalSales</b> / <b>itemsSoldQuantity</b> = <b>averageItemRevenue</b>
    average_item_revenue: Optional[Amount] = None
    # The <i>average order discount</i> is the average discount that has been applied to each order that has an active discount. This value is calculated as follows:  <br><br><b>totalDiscount</b> / <b>numberOfOrdersSold</b> = <b>averageOrderDiscount</b>
    average_order_discount: Optional[Amount] = None
    # The <i>average order revenue</i> is the average revenue that has been received for each order that has an active discount. This value is calculated as follows:  <br><br><b>totalSales</b> / <b>numberOfOrdersSold</b> = <b>averageOrderRevenue</b>
    average_order_revenue: Optional[Amount] = None
    # The <i>average order size</i> is the average number of items that each order contained that have an active discount. This value is calculated as follows:  <br><br><b>itemsSoldQuantity</b> / <b>numberOfOrdersSold</b> = <b>averageOrderSize</b> 
    average_order_size: Optional[str] = None
    # This is the monetary amount of items purchased that have been discounted where the threshold <i>wasn't met</i>, so the discount was not applied.  <br><br>For example, suppose you're running a "Buy 1, get 1 at 50%" discount on $5 socks. One buyer purchased only one pair of socks, so they pay the full price of $5. Here, your <b>baseSale</b> amount would be $5.
    base_sale: Optional[Amount] = None
    # This is the quantity of items purchased in a threshold discount where the threshold <i>has been met</i> and the discount was applied. <br><br>For example, suppose you're running a "Buy 1, get 1 at 50%" discount on $5 socks. One buyer purchases two pairs of socks, so they pay $7.50 for both pairs (rather than the full price of $10). Your number of items sold (<b>itemsSoldQuantity</b>) would be 2 and you number of orders sold (<b>numberOfOrdersSold</b>) would be 1.
    items_sold_quantity: Optional[int] = None
    # This is the number of orders sold in a threshold discount where the threshold <i>has been met</i> and the discount was applied. <br><br>For example, suppose you're running a "Buy 1, get 1 at 50%" discount on $5 socks. One buyer purchases two pairs of socks, so they pay $7.50 for both pairs (rather than the full price of $10). Your <b>numberOfOrdersSold</b> would be 1 and your <b>itemsSoldQuantity</b> would be 2.
    number_of_orders_sold: Optional[int] = None
    # The <i>percentage sales lift</i> is the total dollar amount gained due to discounts. This value is calculated as follows:  <br><br> <b>promotionSale</b> / <b>totalSale</b> =  <b>percentageSalesLift</b> 
    percentage_sales_lift: Optional[str] = None
    # The URI of the discount report.
    promotion_href: Optional[str] = None
    # A unique eBay-assigned ID for the discount that's generated when the discount is created.
    promotion_id: Optional[str] = None
    # The unique eBay-assigned ID of the discount report that is generated when the report is created.
    promotion_report_id: Optional[str] = None
    # This is the monetary amount of the items sold in a threshold discount where the threshold <i>has been met</i> and the discount was applied.  <br><br>For example, suppose you're running a "Buy 1, get 1 at 50%" discount on $5 socks. One buyer purchases two pairs of socks, so they pay $7.50 for both pairs (rather than the full price of $10). Your <b>promotionSale</b> amount would be $7.50.
    promotion_sale: Optional[Amount] = None
    # Indicates the type of the discount, either <code>CODED_COUPON</code>, <code>MARKDOWN_SALE</code>, <code>ORDER_DISCOUNT</code>, or <code>VOLUME_DISCOUNT</code>.
    promotion_type: Optional[PromotionTypeEnum] = None
    # This is the monetary discount amount applied to the sale of items in a threshold discount where the threshold <i>has been met</i> and the discount was applied.  <br><br>For example, suppose you're running a "Buy 1, get 1 at 50%" discount on $5 socks. One buyer purchases two pairs of socks, so they pay $7.50 for both pairs (rather than the full price of $10). Your <b>totalDiscount</b> amount would be $2.50.
    total_discount: Optional[Amount] = None
    # This is the total monetary sales amount of all items sold that were discounted. <br><br>For example, suppose you're running a "Buy 1, get 1 at 50%" discount on $5 socks. You make one sale where the buyer purchases only one pair of socks and they pay the full price of $5 (<b>baseSale</b>). You make a second sale where the buyer purchases two pairs of socks and they pay $7.50, for both pairs (<b>promotionSale</b>). Your <b>totalSale</b> would be $12.50. This value is calculated as follows:  <br><br><b>baseSale</b> + <b>promotionSale</b> = <b>totalSale</b>
    total_sale: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PromotionReportDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PromotionReportDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PromotionReportDetail()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .promotion_type_enum import PromotionTypeEnum

        from .amount import Amount
        from .promotion_type_enum import PromotionTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "averageItemDiscount": lambda n : setattr(self, 'average_item_discount', n.get_object_value(Amount)),
            "averageItemRevenue": lambda n : setattr(self, 'average_item_revenue', n.get_object_value(Amount)),
            "averageOrderDiscount": lambda n : setattr(self, 'average_order_discount', n.get_object_value(Amount)),
            "averageOrderRevenue": lambda n : setattr(self, 'average_order_revenue', n.get_object_value(Amount)),
            "averageOrderSize": lambda n : setattr(self, 'average_order_size', n.get_str_value()),
            "baseSale": lambda n : setattr(self, 'base_sale', n.get_object_value(Amount)),
            "itemsSoldQuantity": lambda n : setattr(self, 'items_sold_quantity', n.get_int_value()),
            "numberOfOrdersSold": lambda n : setattr(self, 'number_of_orders_sold', n.get_int_value()),
            "percentageSalesLift": lambda n : setattr(self, 'percentage_sales_lift', n.get_str_value()),
            "promotionHref": lambda n : setattr(self, 'promotion_href', n.get_str_value()),
            "promotionId": lambda n : setattr(self, 'promotion_id', n.get_str_value()),
            "promotionReportId": lambda n : setattr(self, 'promotion_report_id', n.get_str_value()),
            "promotionSale": lambda n : setattr(self, 'promotion_sale', n.get_object_value(Amount)),
            "promotionType": lambda n : setattr(self, 'promotion_type', n.get_enum_value(PromotionTypeEnum)),
            "totalDiscount": lambda n : setattr(self, 'total_discount', n.get_object_value(Amount)),
            "totalSale": lambda n : setattr(self, 'total_sale', n.get_object_value(Amount)),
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
        writer.write_object_value("averageItemDiscount", self.average_item_discount)
        writer.write_object_value("averageItemRevenue", self.average_item_revenue)
        writer.write_object_value("averageOrderDiscount", self.average_order_discount)
        writer.write_object_value("averageOrderRevenue", self.average_order_revenue)
        writer.write_str_value("averageOrderSize", self.average_order_size)
        writer.write_object_value("baseSale", self.base_sale)
        writer.write_int_value("itemsSoldQuantity", self.items_sold_quantity)
        writer.write_int_value("numberOfOrdersSold", self.number_of_orders_sold)
        writer.write_str_value("percentageSalesLift", self.percentage_sales_lift)
        writer.write_str_value("promotionHref", self.promotion_href)
        writer.write_str_value("promotionId", self.promotion_id)
        writer.write_str_value("promotionReportId", self.promotion_report_id)
        writer.write_object_value("promotionSale", self.promotion_sale)
        writer.write_enum_value("promotionType", self.promotion_type)
        writer.write_object_value("totalDiscount", self.total_discount)
        writer.write_object_value("totalSale", self.total_sale)
        writer.write_additional_data_value(self.additional_data)
    

