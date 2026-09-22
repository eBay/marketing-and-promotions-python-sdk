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
    from .dimension_metadata import DimensionMetadata
    from .metric_metadata import MetricMetadata
    from .report_type_enum import ReportTypeEnum

@dataclass
class ReportMetadata(AdditionalDataHolder, Parsable):
    """
    This type defines the fields included in the report.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field indicates whether a <code>COST_PER_CLICK</code> report type is related to an <code>ON_SITE</code> or <code>OFF_SITE</code> Promoted Listings campaign. This field is not returned for <code>COST_PER_SALE</code> report types since <code>COST_PER_SALE</code> campaigns are only available <code>ON_SITE</code>.
    channel: Optional[ChannelEnum] = None
    # A list containing the metadata for the dimension used in the report.
    dimension_metadata: Optional[list[DimensionMetadata]] = None
    # The maximum number of dimensions that can be requested for the specified report type.
    max_number_of_dimensions_to_request: Optional[int] = None
    # The maximum number of metrics that can be requested for the specified report type.
    max_number_of_metrics_to_request: Optional[int] = None
    # A list containing the metadata for the metrics in the report.
    metric_metadata: Optional[list[MetricMetadata]] = None
    # The <b>report_type</b>, as specified in the request to create the report task.<br/><br/><span class="tablenote"><b>Note:</b> INVENTORY_PERFORMANCE_REPORT is not currently available; availability date is pending.</span>
    report_type: Optional[ReportTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ReportMetadata:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ReportMetadata
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ReportMetadata()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .channel_enum import ChannelEnum
        from .dimension_metadata import DimensionMetadata
        from .metric_metadata import MetricMetadata
        from .report_type_enum import ReportTypeEnum

        from .channel_enum import ChannelEnum
        from .dimension_metadata import DimensionMetadata
        from .metric_metadata import MetricMetadata
        from .report_type_enum import ReportTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "channel": lambda n : setattr(self, 'channel', n.get_enum_value(ChannelEnum)),
            "dimensionMetadata": lambda n : setattr(self, 'dimension_metadata', n.get_collection_of_object_values(DimensionMetadata)),
            "maxNumberOfDimensionsToRequest": lambda n : setattr(self, 'max_number_of_dimensions_to_request', n.get_int_value()),
            "maxNumberOfMetricsToRequest": lambda n : setattr(self, 'max_number_of_metrics_to_request', n.get_int_value()),
            "metricMetadata": lambda n : setattr(self, 'metric_metadata', n.get_collection_of_object_values(MetricMetadata)),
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
        writer.write_enum_value("channel", self.channel)
        writer.write_collection_of_object_values("dimensionMetadata", self.dimension_metadata)
        writer.write_int_value("maxNumberOfDimensionsToRequest", self.max_number_of_dimensions_to_request)
        writer.write_int_value("maxNumberOfMetricsToRequest", self.max_number_of_metrics_to_request)
        writer.write_collection_of_object_values("metricMetadata", self.metric_metadata)
        writer.write_enum_value("reportType", self.report_type)
        writer.write_additional_data_value(self.additional_data)
    

