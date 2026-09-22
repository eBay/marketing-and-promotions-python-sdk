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
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .item.with_report_item_request_builder import WithReport_ItemRequestBuilder

class Ad_reportRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /ad_report
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Ad_reportRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/ad_report", path_parameters)
    
    def by_report_id(self,report_id: str) -> WithReport_ItemRequestBuilder:
        """
        Gets an item from the ebay_marketing_and_promotions.generated_kiota.marketing.ad_report.item collection
        param report_id: This path parameter specifies the unique ID of the Promoted Listings report being retrieved.<br><br>Use the <a href="/develop/api/sell/marketing_api#sell-marketing_api-ad_report_task-getreporttasks">getReportTasks</a> method to retrieve report IDs.
        Returns: WithReport_ItemRequestBuilder
        """
        if report_id is None:
            raise TypeError("report_id cannot be null.")
        from .item.with_report_item_request_builder import WithReport_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["report_id"] = report_id
        return WithReport_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    

