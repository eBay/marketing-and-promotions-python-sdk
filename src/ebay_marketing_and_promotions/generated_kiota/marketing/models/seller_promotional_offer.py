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
    from .activation import Activation
    from .amount import Amount
    from .marketplace_id_enum import MarketplaceIdEnum
    from .offer_state_enum import OfferStateEnum
    from .offer_type_enum import OfferTypeEnum

@dataclass
class SellerPromotionalOffer(AdditionalDataHolder, Parsable):
    """
    This type returns the details of a promotional offer for which a seller is eligible.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container returns activation information for the promotion that contains one or more offers, including if activation is required and the <b>promotionHash</b> value needed for activation.<br><br>This field is only returned for RSVP promotions that require activation.
    activation: Optional[Activation] = None
    # This container shows the budget remaining in the promotional offer period.<br><br><span class="tablenote"><b>Note:</b> This container is only returned if the promotional offer is budget based.</span>
    budget_amount_remaining: Optional[Amount] = None
    # This container shows the budget that has been used so far during the promotional offer period.<br><br><span class="tablenote"><b>Note:</b> This container is only returned if the promotional offer is budget based.</span>
    budget_amount_used: Optional[Amount] = None
    # The description of the promotion.
    description: Optional[str] = None
    # The URL for the webpage that explains more details about the particular promotion, including the Terms and Conditions for the promotion.
    learn_more_url: Optional[str] = None
    # The eBay marketplace associated with the promotion.
    marketplace_id: Optional[MarketplaceIdEnum] = None
    # A timestamp that indicates the date and time when the promotional offer is no longer active for the seller. This value is returned in UTC format (<code>yyyy-MM-ddTHH:mm:ssZ</code>), which can be converted into the local time of the buyer.
    offer_end_date: Optional[str] = None
    # A timestamp that indicates the date and time when the promotional offer becomes active for the seller. This value is returned in UTC format (<code>yyyy-MM-ddTHH:mm:ssZ</code>), which can be converted into the local time of the buyer.
    offer_start_date: Optional[str] = None
    # The current state of the promotional offer.<br><br>If the offer state is returned as <code>REQUIRES_ACTIVATION</code>, use the <a href=/develop/api/sell/marketing_api#sell-marketing_api-seller_promotional_offers-activatepromotion">activatePromotion</a> method to activate the promotion for the seller.
    offer_state: Optional[OfferStateEnum] = None
    # The promotional offer type. This field specifies if a promotional offer is associated with an RSVP promotion that needs to be activated before use.<br><br><b>Valid values</b>:<ul><li><code>RSVP</code></li><li><code>NON_RSVP</code></li></ul>
    offer_type: Optional[OfferTypeEnum] = None
    # A timestamp that indicates the date and time when the seller promotion ends.<br><br>This value is returned in UTC format (<code>yyyy-MM-ddTHH:mm:ssZ</code>), which can be converted into the local time of the buyer.
    promotion_end_date: Optional[str] = None
    # The unique identifier of the promotion.
    promotion_id: Optional[str] = None
    # A timestamp indicating the date and time when the seller promotion began.<br><br>This value is returned in UTC format (<code>yyyy-MM-ddTHH:mm:ssZ</code>), which can be converted into the local time of the buyer.
    promotion_start_date: Optional[str] = None
    # The title of the promotion.
    title: Optional[str] = None
    # The number of transactions remaining in the promotional offer period.<br><br><span class="tablenote"><b>Note:</b> This field is only returned if the promotional offer is transaction based.</span>
    transactions_remaining: Optional[int] = None
    # The number of transactions that have been used so far during the promotional offer period.<br><br><span class="tablenote"><b>Note:</b> This field is only returned if the promotional offer is transaction based.</span>
    transactions_used: Optional[int] = None
    # This boolean field indicates whether the promotional offer has unlimited transactions or a limited cap on transactions.<br><br>If returned as <code>true</code>, the seller can receive benefits from the promotional offer for all eligible transactions or charges.
    unlimited_transactions: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SellerPromotionalOffer:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SellerPromotionalOffer
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SellerPromotionalOffer()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .activation import Activation
        from .amount import Amount
        from .marketplace_id_enum import MarketplaceIdEnum
        from .offer_state_enum import OfferStateEnum
        from .offer_type_enum import OfferTypeEnum

        from .activation import Activation
        from .amount import Amount
        from .marketplace_id_enum import MarketplaceIdEnum
        from .offer_state_enum import OfferStateEnum
        from .offer_type_enum import OfferTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "activation": lambda n : setattr(self, 'activation', n.get_object_value(Activation)),
            "budgetAmountRemaining": lambda n : setattr(self, 'budget_amount_remaining', n.get_object_value(Amount)),
            "budgetAmountUsed": lambda n : setattr(self, 'budget_amount_used', n.get_object_value(Amount)),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "learnMoreUrl": lambda n : setattr(self, 'learn_more_url', n.get_str_value()),
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
            "offerEndDate": lambda n : setattr(self, 'offer_end_date', n.get_str_value()),
            "offerStartDate": lambda n : setattr(self, 'offer_start_date', n.get_str_value()),
            "offerState": lambda n : setattr(self, 'offer_state', n.get_enum_value(OfferStateEnum)),
            "offerType": lambda n : setattr(self, 'offer_type', n.get_enum_value(OfferTypeEnum)),
            "promotionEndDate": lambda n : setattr(self, 'promotion_end_date', n.get_str_value()),
            "promotionId": lambda n : setattr(self, 'promotion_id', n.get_str_value()),
            "promotionStartDate": lambda n : setattr(self, 'promotion_start_date', n.get_str_value()),
            "title": lambda n : setattr(self, 'title', n.get_str_value()),
            "transactionsRemaining": lambda n : setattr(self, 'transactions_remaining', n.get_int_value()),
            "transactionsUsed": lambda n : setattr(self, 'transactions_used', n.get_int_value()),
            "unlimitedTransactions": lambda n : setattr(self, 'unlimited_transactions', n.get_bool_value()),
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
        writer.write_object_value("activation", self.activation)
        writer.write_object_value("budgetAmountRemaining", self.budget_amount_remaining)
        writer.write_object_value("budgetAmountUsed", self.budget_amount_used)
        writer.write_str_value("description", self.description)
        writer.write_str_value("learnMoreUrl", self.learn_more_url)
        writer.write_enum_value("marketplaceId", self.marketplace_id)
        writer.write_str_value("offerEndDate", self.offer_end_date)
        writer.write_str_value("offerStartDate", self.offer_start_date)
        writer.write_enum_value("offerState", self.offer_state)
        writer.write_enum_value("offerType", self.offer_type)
        writer.write_str_value("promotionEndDate", self.promotion_end_date)
        writer.write_str_value("promotionId", self.promotion_id)
        writer.write_str_value("promotionStartDate", self.promotion_start_date)
        writer.write_str_value("title", self.title)
        writer.write_int_value("transactionsRemaining", self.transactions_remaining)
        writer.write_int_value("transactionsUsed", self.transactions_used)
        writer.write_bool_value("unlimitedTransactions", self.unlimited_transactions)
        writer.write_additional_data_value(self.additional_data)
    

