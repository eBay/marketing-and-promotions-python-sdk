# Marketing and Promotions Python SDK

Python client for eBay marketing campaigns and recommendations.

## Requirements

- Python 3.9 or later
- An eBay user access token for the APIs you call

## Installation

Install from [PyPI](https://pypi.org/project/ebay-marketing-and-promotions-python-sdk/):

```bash
pip install ebay-marketing-and-promotions-python-sdk
```

## Usage

```python
from ebay_marketing_and_promotions import MarketingAndPromotionsClient, MarketingAndPromotionsConfiguration

config = MarketingAndPromotionsConfiguration()
config.set_access_token("<user access token>")
client = MarketingAndPromotionsClient(config)
```

The facade exposes `client.marketing`, `client.recommendation`. Pass the token at runtime. Do not commit it.

## Support

Questions and defects can be reported through this repository's issue tracker.

## License

This project is licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
