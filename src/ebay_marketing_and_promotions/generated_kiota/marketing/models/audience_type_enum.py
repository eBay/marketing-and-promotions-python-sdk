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

from enum import Enum

class AudienceTypeEnum(str, Enum):
    ALL_SUBSCRIBERS = "ALL_SUBSCRIBERS",
    NEW_SUBSCRIBERS = "NEW_SUBSCRIBERS",
    CUSTOM = "CUSTOM",
    BUYER_GROUP = "BUYER_GROUP",
    FIRST_TIME_BUYERS = "FIRST_TIME_BUYERS",
    RECENT_BUYERS = "RECENT_BUYERS",
    MOST_RECENT_BUYERS = "MOST_RECENT_BUYERS",
    FOLLOWERS = "FOLLOWERS",
    INTERESTED_BUYERS = "INTERESTED_BUYERS",
    NEW_FOLLOWERS = "NEW_FOLLOWERS",
    POST_CMPGN_NEW_BUYERS = "POST_CMPGN_NEW_BUYERS",

