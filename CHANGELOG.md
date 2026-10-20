# ChangeLog

## 1.0.0 (10/20/2026)

**Breaking changes**
- The following operations changed signature on `MarketingClient`:
| Operation | Previous signature | New signature |
| --- | --- | --- |
| `get_campaigns` | `get_campaigns(Optional[str] campaign_name, Optional["GetCampaign_statusQueryParameterType"] campaign_status, Optional["GetCampaign_targeting_typesQueryParameterType"] campaign_targeting_types, Optional["GetChannelsQueryParameterType"] channels, Optional[str] end_date_range, Optional["GetFunding_strategyQueryParameterType"] funding_strategy, Optional[str] limit, Optional[str] offset, Optional[str] start_date_range, Optional[str] marketplace_id, Optional[str] access_token, Optional[RequestOptions] request_options)` | `get_campaigns(Optional[str] campaign_name, Optional["GetCampaign_statusQueryParameterType"] campaign_status, Optional["GetCampaign_targeting_typesQueryParameterType"] campaign_targeting_types, Optional["GetChannelsQueryParameterType"] channels, Optional[str] end_date_range, Optional["GetFunding_strategyQueryParameterType"] funding_strategy, Optional[str] limit, Optional[str] offset, Optional[str] start_date_range, Optional["MarketplaceIdEnum"] marketplace_id, Optional[str] access_token, Optional[RequestOptions] request_options)` |

- The following operations were added to `MarketingClient`:
  - `activate_promotion`
  - `get_seller_promotional_offers`
