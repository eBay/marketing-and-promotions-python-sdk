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
    from .coupon_type_enum import CouponTypeEnum

@dataclass
class CouponConfiguration(AdditionalDataHolder, Parsable):
    """
    This type defines a coded coupon discount. It is required if the discount type is <code>CODED_COUPON</code>.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A unique code that buyers can use during checkout to receive a discount. The code must be unique across eBay. <br><br>The code must be from 8-15 alphanumeric characters and can contain no more than two dashes ( - ).<br><br>This is required when the discount type is CODED_COUPON.
    coupon_code: Optional[str] = None
    # This indicates the type of Coded Coupon discount, and is required when the discount type is <b>CODED_COUPON</b>.<br><br>Supported types:<ul><li><b>PRIVATE_SINGLE_SELLER_COUPON:</b> Anyone can use and share the coupon code, but it isn't posted on eBay.</li><li><b>PUBLIC_SINGLE_SELLER_COUPON:</b> Anyone can find the coupon code on eBay and use it.</li></ul>
    coupon_type: Optional[CouponTypeEnum] = None
    # This sets the limit on the number of times a buyer can use this coupon. The range of values is 1-10. If no value is provided, a buyer can use the coupon an unlimited number of times.
    max_coupon_redemption_per_user: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CouponConfiguration:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CouponConfiguration
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CouponConfiguration()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .coupon_type_enum import CouponTypeEnum

        from .coupon_type_enum import CouponTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "couponCode": lambda n : setattr(self, 'coupon_code', n.get_str_value()),
            "couponType": lambda n : setattr(self, 'coupon_type', n.get_enum_value(CouponTypeEnum)),
            "maxCouponRedemptionPerUser": lambda n : setattr(self, 'max_coupon_redemption_per_user', n.get_int_value()),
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
        writer.write_str_value("couponCode", self.coupon_code)
        writer.write_enum_value("couponType", self.coupon_type)
        writer.write_int_value("maxCouponRedemptionPerUser", self.max_coupon_redemption_per_user)
        writer.write_additional_data_value(self.additional_data)
    

