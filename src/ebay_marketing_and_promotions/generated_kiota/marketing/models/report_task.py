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
    from .channel_enum import ChannelEnum
    from .dimension import Dimension
    from .funding_model_enum import FundingModelEnum
    from .inventory_reference import InventoryReference
    from .marketplace_id_enum import MarketplaceIdEnum
    from .report_format_enum import ReportFormatEnum
    from .report_type_enum import ReportTypeEnum
    from .task_status_enum import TaskStatusEnum

@dataclass
class ReportTask(AdditionalDataHolder, Parsable):
    """
    This type defines the fields in a report task.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A list of IDs for the campaigns that are included in the report. A campaign ID is a unique eBay-assigned identifier of the campaign that's generated when the campaign is created.<br /><br />Call <b>getCampaigns</b> to return the current campaign IDs for a seller.
    campaign_ids: Optional[list[str]] = None
    # The channel for the advertising campaign that will be included in the report task. This value indicates whether the data included in the report task is for an Onsite or Offsite advertising campaign.
    channels: Optional[list[ChannelEnum]] = None
    # The date defining the start of the timespan covered by the report, formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html " title="https://www.iso.org " target="_blank">ISO 8601</a> timestamp.
    date_from: Optional[str] = None
    # The date defining the end of the timespan covered by the report, formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html " title="https://www.iso.org " target="_blank">ISO 8601</a> timestamp.
    date_to: Optional[str] = None
    # A list containing the dimension in the report.
    dimensions: Optional[list[Dimension]] = None
    # The funding model for the campaign that shall be included in the report.<br /><br /><span class="tablenote"><span style="color:#004680"><strong>Note:</strong></span> The default funding model for Promoted Listings reports is <code>COST_PER_SALE</code>.</span><br /><br /><b>Valid Values:</b><ul><li><code>COST_PER_SALE</code></li><li><code>COST_PER_CLICK</code></li></ul>
    funding_models: Optional[list[FundingModelEnum]] = None
    # If supplied in the request, this field returns a list of the seller's inventory reference IDs included in the report.  <p>Each item is referenced by a pair of <b>inventoryRefernceID</b> and <b>inventoryReferenceType</b> values, where an inventory reference ID can be either a seller-defined <b>SKU</b> value or an <b>inventoryItemGroupKey</b>. An <b>inventoryItemGroupKey</b> is seller-defined ID for an inventory item group (a multiple-variation listing), and is created and used by the <a href="/api-docs/sell/inventory/resources/methods" target="_blank">Inventory API</a>.</p>
    inventory_references: Optional[list[InventoryReference]] = None
    # If supplied in the request, this field returns a list of the listing IDs included in the report. A listing ID is an eBay-assigned ID that's generated when a listing is created.
    listing_ids: Optional[list[str]] = None
    # The ID of the eBay marketplace used by the report task.
    marketplace_id: Optional[MarketplaceIdEnum] = None
    # A list of metrics for the report task.
    metric_keys: Optional[list[str]] = None
    # The date after which the report is no longer be available. Reports are available for 30 days and you cannot download a report after it has expired.  <br><br><b>Format (UTC): </b> yyyy-MM-ddThh:mm:ss.sssZ
    report_expiration_date: Optional[str] = None
    # Indicates the format of the report. Currently, only <code>TSV_GZIP</code> is supported.
    report_format: Optional[ReportFormatEnum] = None
    # The URL of the generated report, which can be used to download the report once it has been generated.
    report_href: Optional[str] = None
    # A unique eBay-assigned ID for the report.
    report_id: Optional[str] = None
    # An eBay-assigned name for the report that's created by the <b>createReportTask</b> method. This name is unique for the seller.
    report_name: Optional[str] = None
    # The date the report task completed the report generation.  <br><br><b>Format (UTC): </b> yyyy-MM-ddThh:mm:ss.sssZ
    report_task_completion_date: Optional[str] = None
    # The date the report task was created.  <br><br><b>Format (UTC): </b> yyyy-MM-ddThh:mm:ss.sssZ
    report_task_creation_date: Optional[str] = None
    # The date the report task is expected to complete the report generation.  <br><br><b>Format (UTC): </b> yyyy-MM-ddThh:mm:ss.sssZ
    report_task_expected_completion_date: Optional[str] = None
    # The unique eBay-assigned ID of the report task. This value is generated when the report task is created with a call to <b>createReportTask</b>.
    report_task_id: Optional[str] = None
    # Indicates the current state of the report task.
    report_task_status: Optional[TaskStatusEnum] = None
    # A status message with additional information about the report task.
    report_task_status_message: Optional[str] = None
    # Indicates type of report associated with the report task.<br/><br/><span class="tablenote"><b>Note:</b> <code>INVENTORY_PERFORMANCE_REPORT</code> is not currently available; availability date is pending.</span>
    report_type: Optional[ReportTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ReportTask:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ReportTask
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ReportTask()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .channel_enum import ChannelEnum
        from .dimension import Dimension
        from .funding_model_enum import FundingModelEnum
        from .inventory_reference import InventoryReference
        from .marketplace_id_enum import MarketplaceIdEnum
        from .report_format_enum import ReportFormatEnum
        from .report_type_enum import ReportTypeEnum
        from .task_status_enum import TaskStatusEnum

        from .channel_enum import ChannelEnum
        from .dimension import Dimension
        from .funding_model_enum import FundingModelEnum
        from .inventory_reference import InventoryReference
        from .marketplace_id_enum import MarketplaceIdEnum
        from .report_format_enum import ReportFormatEnum
        from .report_type_enum import ReportTypeEnum
        from .task_status_enum import TaskStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "campaignIds": lambda n : setattr(self, 'campaign_ids', n.get_collection_of_primitive_values(str)),
            "channels": lambda n : setattr(self, 'channels', n.get_collection_of_enum_values(ChannelEnum)),
            "dateFrom": lambda n : setattr(self, 'date_from', n.get_str_value()),
            "dateTo": lambda n : setattr(self, 'date_to', n.get_str_value()),
            "dimensions": lambda n : setattr(self, 'dimensions', n.get_collection_of_object_values(Dimension)),
            "fundingModels": lambda n : setattr(self, 'funding_models', n.get_collection_of_enum_values(FundingModelEnum)),
            "inventoryReferences": lambda n : setattr(self, 'inventory_references', n.get_collection_of_object_values(InventoryReference)),
            "listingIds": lambda n : setattr(self, 'listing_ids', n.get_collection_of_primitive_values(str)),
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
            "metricKeys": lambda n : setattr(self, 'metric_keys', n.get_collection_of_primitive_values(str)),
            "reportExpirationDate": lambda n : setattr(self, 'report_expiration_date', n.get_str_value()),
            "reportFormat": lambda n : setattr(self, 'report_format', n.get_enum_value(ReportFormatEnum)),
            "reportHref": lambda n : setattr(self, 'report_href', n.get_str_value()),
            "reportId": lambda n : setattr(self, 'report_id', n.get_str_value()),
            "reportName": lambda n : setattr(self, 'report_name', n.get_str_value()),
            "reportTaskCompletionDate": lambda n : setattr(self, 'report_task_completion_date', n.get_str_value()),
            "reportTaskCreationDate": lambda n : setattr(self, 'report_task_creation_date', n.get_str_value()),
            "reportTaskExpectedCompletionDate": lambda n : setattr(self, 'report_task_expected_completion_date', n.get_str_value()),
            "reportTaskId": lambda n : setattr(self, 'report_task_id', n.get_str_value()),
            "reportTaskStatus": lambda n : setattr(self, 'report_task_status', n.get_enum_value(TaskStatusEnum)),
            "reportTaskStatusMessage": lambda n : setattr(self, 'report_task_status_message', n.get_str_value()),
            "reportType": lambda n : setattr(self, 'report_type', n.get_enum_value(ReportTypeEnum)),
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
        writer.write_collection_of_primitive_values("campaignIds", self.campaign_ids)
        writer.write_collection_of_enum_values("channels", self.channels)
        writer.write_str_value("dateFrom", self.date_from)
        writer.write_str_value("dateTo", self.date_to)
        writer.write_collection_of_object_values("dimensions", self.dimensions)
        writer.write_collection_of_enum_values("fundingModels", self.funding_models)
        writer.write_collection_of_object_values("inventoryReferences", self.inventory_references)
        writer.write_collection_of_primitive_values("listingIds", self.listing_ids)
        writer.write_enum_value("marketplaceId", self.marketplace_id)
        writer.write_collection_of_primitive_values("metricKeys", self.metric_keys)
        writer.write_str_value("reportExpirationDate", self.report_expiration_date)
        writer.write_enum_value("reportFormat", self.report_format)
        writer.write_str_value("reportHref", self.report_href)
        writer.write_str_value("reportId", self.report_id)
        writer.write_str_value("reportName", self.report_name)
        writer.write_str_value("reportTaskCompletionDate", self.report_task_completion_date)
        writer.write_str_value("reportTaskCreationDate", self.report_task_creation_date)
        writer.write_str_value("reportTaskExpectedCompletionDate", self.report_task_expected_completion_date)
        writer.write_str_value("reportTaskId", self.report_task_id)
        writer.write_enum_value("reportTaskStatus", self.report_task_status)
        writer.write_str_value("reportTaskStatusMessage", self.report_task_status_message)
        writer.write_enum_value("reportType", self.report_type)
        writer.write_additional_data_value(self.additional_data)
    

