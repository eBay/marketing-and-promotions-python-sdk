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
class SummaryReportResponse(AdditionalDataHolder, Parsable):
    """
    This type defines the fields in an Discounts Manager Summary report. Reports are formatted in JSON. For more details, see <a href="/api-docs/sell/static/marketing/pm-summary-reports.html" target="_blank">Reading item discount Summary reports</a>.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The total revenue from all the purchased items that were part of a discount but <i>did not trigger</i> a discount during the discount period.
    base_sale: Optional[Amount] = None
    # The date the report was generated.
    last_updated: Optional[str] = None
    # The percentage of the total dollar amount gained due to discounts. This value is calculated as follows:  <br><br><b>precentageSalesLift</b> = <b>promotionSale</b> / (<b>baseSale</b> + <b>promotionSale</b>)
    percentage_sales_lift: Optional[str] = None
    # The total revenue from all the purchased items that were part of a discount and their purchase <i>did trigger</i> a discount during the discount period.
    promotion_sale: Optional[Amount] = None
    # Total dollar sales amount of all the seller's listings, current to the date the report was generated.
    total_sale: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SummaryReportResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SummaryReportResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SummaryReportResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "baseSale": lambda n : setattr(self, 'base_sale', n.get_object_value(Amount)),
            "lastUpdated": lambda n : setattr(self, 'last_updated', n.get_str_value()),
            "percentageSalesLift": lambda n : setattr(self, 'percentage_sales_lift', n.get_str_value()),
            "promotionSale": lambda n : setattr(self, 'promotion_sale', n.get_object_value(Amount)),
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
        writer.write_object_value("baseSale", self.base_sale)
        writer.write_str_value("lastUpdated", self.last_updated)
        writer.write_str_value("percentageSalesLift", self.percentage_sales_lift)
        writer.write_object_value("promotionSale", self.promotion_sale)
        writer.write_object_value("totalSale", self.total_sale)
        writer.write_additional_data_value(self.additional_data)
    

