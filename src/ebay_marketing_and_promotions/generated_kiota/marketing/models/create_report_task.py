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
    from .additional_record_enum import AdditionalRecordEnum
    from .channel_enum import ChannelEnum
    from .dimension import Dimension
    from .funding_model_enum import FundingModelEnum
    from .inventory_reference import InventoryReference
    from .marketplace_id_enum import MarketplaceIdEnum
    from .report_format_enum import ReportFormatEnum
    from .report_type_enum import ReportTypeEnum

@dataclass
class CreateReportTask(AdditionalDataHolder, Parsable):
    """
    This type defines the rules that govern the generation of a report task and the criteria that's used to create the report. The report-generation rules include the starting and ending dates for the report. Report-task criteria includes the report dimensions, metrics, listings covered in the report, and so on. For information on the required and optional fields for each report type, see <a href="/api-docs/sell/static/marketing/pl-reports.html" target="_blank">Promoted Listings reporting</a>.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A list of additional records that shall be included in the report, such as non-performing data.<br /><br /><span class="tablenote"><span style="color:#004680"><strong>Note:</strong></span> Additional records are only applicable to Promoted Listings priority strategy campaigns that use the Cost Per Click (CPC) funding model.</span><br /><b>Valid Value:</b> <code>NON_PERFORMING_DATA</code>
    additional_records: Optional[list[AdditionalRecordEnum]] = None
    # A list of campaign IDs to be included in the report task. Use the <a href="/develop/api/sell/marketing_api#sell-marketing_api-campaign-getcampaigns">getCampaigns</a> method to retrieve a list of the current campaign IDs for a seller.<br /><br />For general campaign strategy sellers, this field is required if the <b>reportType</b> is set to <code>CAMPAIGN_PERFORMANCE_REPORT</code> or <code>CAMPAIGN_PERFORMANCE_SUMMARY_REPORT</code>.<br /><br />For priority strategy campaign sellers, leave this request field blank to retrieve the details for all campaigns associated with your account, or specify the campaign IDs for which you would like to retrieve the campaign-specific details.<br /><br /><span class="tablenote"><span style="color:#004680"><strong>Note:</strong></span> There is a maximum data limit that cannot be exceeded when generating reports. If this threshold is exceeded, the report will fail. Refer to <a href="/api-docs/sell/static/marketing/pl-reports.html#creation" target="_blank">Promoted Listings reporting</a> in the Selling Integration Guide for details.</span><br /><br /><b>Maximum:</b> 1,000 IDs</li></ul>
    campaign_ids: Optional[list[str]] = None
    # The channel for the advertising campaign that will be included in the report task. This value indicates whether the data included in the report task is for an Onsite or Offsite advertising campaign.<br><br>If no value is entered, this field will default to <code>ON_SITE</code>. Multiple channels are not supported.<br><br><span class="tablenote"><b>Note:</b> Channels are only applicable for campaigns that use the Cost Per Click (CPC) funding model.</span><br><b>Valid Values</b>:<ul><li> <code>ON_SITE</code></li><li><code>OFF_SITE</code></li></ul>This field is required and must be set to <code>OFF_SITE</code> if the report is for a Offsite Ads campaign.
    channels: Optional[list[ChannelEnum]] = None
    # The date defining the start of the timespan covered by the report.<br /><br />Format the timestamp as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org" target="_blank">ISO 8601</a> string, which is based on the 24-hour Coordinated Universal Time (UTC) clock with local offset.<br /><br /><span class="tablenote"><span style="color:#004680"><strong>Note:</strong></span> The date specified cannot be a future date.</span><br /><br /><b>Format:</b> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code><br /><br /><b>Example:</b> <code>2021-03-15T13:00:00-07:00</code>
    date_from: Optional[str] = None
    # The date defining the end of the timespan covered by the report.<br /><br />As with the <b>dateFrom</b> field, format the timestamp as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html" title="https://www.iso.org" target="_blank">ISO 8601</a> string.<br /><br /><span class="tablenote"><span style="color:#004680"><strong>Note:</strong></span> The date specified cannot be a future date. Additionally, the time specified must be a later time than that specified in the <b>dateFrom</b> field.</span><br /><br /><b>Format:</b> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code><br /><br /><b>Example:</b> <code>2021-03-17T13:00:00-07:00</code>
    date_to: Optional[str] = None
    # The list of the dimensions applied to the report.  <p>A dimension is an attribute to which the report data applies. For example, if you set <b>dimensionKey</b> to <code>campaign_id</code> in a Campaign Performance Report, the data will apply to the entire ad campaign. For information on the dimensions and how to specify them, see <a href="/api-docs/sell/static/marketing/pl-reports.html" target="_blank">Promoted Listings reporting</a>.</p>
    dimensions: Optional[list[Dimension]] = None
    # The funding model for the campaign that shall be included in the report.<br /><br /><span class="tablenote"><span style="color:#004680"><strong>Note:</strong></span> The default funding model for Promoted Listings reports is <code>COST_PER_SALE</code>.</span><br /><br /><span class="tablenote"><span style="color:#004680"><strong>Note:</strong></span> Multiple value support for the <b>fundingModels</b> array has been deprecated. See <a href ="/develop/apis/api-deprecation-status " target="_blank">API&nbsp;Deprecation&nbsp;Status</a> for information.</span><br /><br /><b>Valid Values:</b><ul><li><code>COST_PER_SALE</code></li><li><code>COST_PER_CLICK</code></li></ul><i>Required if</i> the campaign funding model is Cost Per Click (CPC).
    funding_models: Optional[list[FundingModelEnum]] = None
    # You can use this field to supply an array of items to include in the report if you manage your inventory with the <a href="/api-docs/sell/inventory/resources/methods" target="_blank">Inventory API</a>.  <br><br>This field is mutually exclusive with the <b>listingIds</b> field; if you populate this field, <i>do not</i> populate the <b>listingIds</b> field.  <br><br>An inventory reference identifies an item in your inventory using a pair of values, where the <b>inventoryReferenceId</b> can be either a seller-defined <b>SKU</b> value or an <b>inventoryItemGroupKey</b>, where an <b>inventoryItemGroupKey</b> is seller-defined ID for an inventory item group (a multiple-variation listing). <br><br>Couple the <b>inventoryReferenceId</b> with an <b>inventoryReferenceType</b> identifier to fully identify an item in your inventory.  <br><br><b>Maximum: </b> 500 items <br><br><i>Required if </i> you do not supply an array of <b>listingId</b> values or if you set <b>reportType</b> to <code>INVENTORY_PERFORMANCE_REPORT</code>.
    inventory_references: Optional[list[InventoryReference]] = None
    # Use this field to supply an array of eBay listing IDs you want to include in the report.<br><br><span class="tablenote"><span style="color:#FF0000"><strong>Important:</strong></span> This field is mutually exclusive with the <b>inventoryReferences</b> field; if you populate this field, <i>do not</i> populate the <b>inventoryReferences</b> field.</span><br />For general campaign strategy sellers, this field is required if you do not supply an array of <b>inventoryReferences</b> values or if you set the <b>reportType</b> to <code>LISTING_PERFORMANCE_REPORT</code>.<br /><br />For priority strategy campaign sellers, leave this field blank to retrieve the details for all listings associated with the specified campaign IDs (or all campaigns associated with your account, if no campaign IDs are specified), or specify the listing IDs for which you would like to retrieve the listing-specific details.<br /><br /><span class="tablenote"><span style="color:#004680"><strong>Note:</strong></span> There is a maximum data limit that cannot be exceeded when generating reports. If this threshold is exceeded, the report will fail. Refer to <a href="/api-docs/sell/static/marketing/pl-reports.html#creation" target="_blank">Promoted Listings reporting</a> in the Selling Integration Guide for details.</span><br /><br /><b>Maximum:</b> 500 listings
    listing_ids: Optional[list[str]] = None
    # The unique identifier for the eBay marketplace on which the report is based.
    marketplace_id: Optional[MarketplaceIdEnum] = None
    # The list of metrics to be included in the report.  <p>Metrics are the quantitative measurements compiled into the report and the data returned is based on the specified dimension of the report. For example, if the dimension is <code>campaign</code>, the metrics for <b>number of sales</b> would be the number of sales in the campaign. However, if the dimension is <code>listing</code>, the <b>number of sales</b> represents the number of items sold in that listing.</p>  <p>For information on metric keys and how to set them, see <a href="/api-docs/sell/static/marketing/pl-reports.html" target="_blank">Promoted Listings reporting</a>.</p><b>Minimum: </b> 1
    metric_keys: Optional[list[str]] = None
    # The file format of the report. Currently, the only supported format is <code>TSV_GZIP</code>, which is a gzip file with tab separated values.
    report_format: Optional[ReportFormatEnum] = None
    # The type of report to be generated, such as <code>ACCOUNT_PERFORMANCE_REPORT</code> or <code>CAMPAIGN_PERFORMANCE_REPORT</code>.<br/><br/><span class="tablenote"><b>Note:</b> <code>INVENTORY_PERFORMANCE_REPORT</code> is not currently available; availability date is pending.</span><br /><br /><b>Maximum:</b> 1
    report_type: Optional[ReportTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateReportTask:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateReportTask
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateReportTask()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .additional_record_enum import AdditionalRecordEnum
        from .channel_enum import ChannelEnum
        from .dimension import Dimension
        from .funding_model_enum import FundingModelEnum
        from .inventory_reference import InventoryReference
        from .marketplace_id_enum import MarketplaceIdEnum
        from .report_format_enum import ReportFormatEnum
        from .report_type_enum import ReportTypeEnum

        from .additional_record_enum import AdditionalRecordEnum
        from .channel_enum import ChannelEnum
        from .dimension import Dimension
        from .funding_model_enum import FundingModelEnum
        from .inventory_reference import InventoryReference
        from .marketplace_id_enum import MarketplaceIdEnum
        from .report_format_enum import ReportFormatEnum
        from .report_type_enum import ReportTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "additionalRecords": lambda n : setattr(self, 'additional_records', n.get_collection_of_enum_values(AdditionalRecordEnum)),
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
            "reportFormat": lambda n : setattr(self, 'report_format', n.get_enum_value(ReportFormatEnum)),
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
        writer.write_collection_of_enum_values("additionalRecords", self.additional_records)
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
        writer.write_enum_value("reportFormat", self.report_format)
        writer.write_enum_value("reportType", self.report_type)
        writer.write_additional_data_value(self.additional_data)
    

