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
    from .campaign_audience import CampaignAudience
    from .campaign_type_enum import CampaignTypeEnum
    from .email_campaign_status_enum import EmailCampaignStatusEnum
    from .schedule_date_type_enum import ScheduleDateTypeEnum

@dataclass
class CampaignDTO(AdditionalDataHolder, Parsable):
    """
     This type defines the email campaign instance body.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The audiences that the email campaign is being sent to. See <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.audiencetypeenum">AudienceTypeEnum</a> for a list of audience types.
    audiences: Optional[list[CampaignAudience]] = None
    # The date and time that the email campaign was created, given in UTC format.
    creation_date: Optional[str] = None
    # The unique eBay identifier for the email campaign assigned automatically when the email campaign is created.
    email_campaign_id: Optional[str] = None
    # The email campaign status. See <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.emailcampaignstatusenum">EmailCampaignStatusEnum</a> for information on statuses.
    email_campaign_status: Optional[EmailCampaignStatusEnum] = None
    # The email campaign type. See <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.campaigntypeenum">CampaignTypeEnum</a> for definitions of email campaign types.
    email_campaign_type: Optional[CampaignTypeEnum] = None
    # The eBay marketplace where the email campaign is active.
    marketplace_id: Optional[str] = None
    # The date and time the email campaign was last modified, given in UTC format.
    modification_date: Optional[str] = None
    # The date and time that the email campaign newsletter is scheduled to send, given in UTC format.
    schedule_date: Optional[str] = None
    # The schedule type used for sending the email campaign. See <a href="/develop/api/sell/marketing_api#sell-marketing_api-email_campaign-getemailcampaigns.scheduledatetypeenum">ScheduleDateTypeEnum</a> for available schedule types.
    schedule_date_type: Optional[ScheduleDateTypeEnum] = None
    # The date and time that the email campaign was last sent, given in UTC format.
    sent_date: Optional[str] = None
    # The email campaign subject line..
    subject: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CampaignDTO:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CampaignDTO
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CampaignDTO()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .campaign_audience import CampaignAudience
        from .campaign_type_enum import CampaignTypeEnum
        from .email_campaign_status_enum import EmailCampaignStatusEnum
        from .schedule_date_type_enum import ScheduleDateTypeEnum

        from .campaign_audience import CampaignAudience
        from .campaign_type_enum import CampaignTypeEnum
        from .email_campaign_status_enum import EmailCampaignStatusEnum
        from .schedule_date_type_enum import ScheduleDateTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "audiences": lambda n : setattr(self, 'audiences', n.get_collection_of_object_values(CampaignAudience)),
            "creationDate": lambda n : setattr(self, 'creation_date', n.get_str_value()),
            "emailCampaignId": lambda n : setattr(self, 'email_campaign_id', n.get_str_value()),
            "emailCampaignStatus": lambda n : setattr(self, 'email_campaign_status', n.get_enum_value(EmailCampaignStatusEnum)),
            "emailCampaignType": lambda n : setattr(self, 'email_campaign_type', n.get_enum_value(CampaignTypeEnum)),
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_str_value()),
            "modificationDate": lambda n : setattr(self, 'modification_date', n.get_str_value()),
            "scheduleDate": lambda n : setattr(self, 'schedule_date', n.get_str_value()),
            "scheduleDateType": lambda n : setattr(self, 'schedule_date_type', n.get_enum_value(ScheduleDateTypeEnum)),
            "sentDate": lambda n : setattr(self, 'sent_date', n.get_str_value()),
            "subject": lambda n : setattr(self, 'subject', n.get_str_value()),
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
        writer.write_collection_of_object_values("audiences", self.audiences)
        writer.write_str_value("creationDate", self.creation_date)
        writer.write_str_value("emailCampaignId", self.email_campaign_id)
        writer.write_enum_value("emailCampaignStatus", self.email_campaign_status)
        writer.write_enum_value("emailCampaignType", self.email_campaign_type)
        writer.write_str_value("marketplaceId", self.marketplace_id)
        writer.write_str_value("modificationDate", self.modification_date)
        writer.write_str_value("scheduleDate", self.schedule_date)
        writer.write_enum_value("scheduleDateType", self.schedule_date_type)
        writer.write_str_value("sentDate", self.sent_date)
        writer.write_str_value("subject", self.subject)
        writer.write_additional_data_value(self.additional_data)
    

