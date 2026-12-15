# crawlora-depop — Depop API client for Python

Python client for Crawlora's hosted Depop API. It exposes 10 API endpoints covering fashion listing and seller search, product and seller details, categories, and facets. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-python-homepage); the package does not run a browser or scrape
Depop locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Depop or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-python-pricing)

## Install

```sh
python -m pip install crawlora-depop
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_depop import DepopClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with DepopClient(api_key=api_key) as client:
    result_1 = client.search(query='denim jacket')
    print(result_1)
    result_2 = client.categories()
    print(result_2)
```

The package also exports `Client` as an alias for `DepopClient`. Operation
methods are available directly in snake_case and through the `depop`
group. The async package client is `AsyncDepopClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-depop/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-depop/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_depop import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(query='denim jacket')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-depop/blob/main/examples/python.py) for a complete usage example.

## Supported Depop API endpoints

This package exposes every route below through direct snake_case methods and the `depop` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-depop/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/depop/brands` | `depop-brands` | Depop's full brand directory |
| `GET` | `/depop/categories` | `depop-categories` | Get Depop's category taxonomy |
| `GET` | `/depop/item/{slug}` | `depop-item` | Get Depop item detail |
| `GET` | `/depop/item/{slug}/similar` | `depop-item-similar` | Get Depop items similar to a listing |
| `GET` | `/depop/search` | `depop-search` | Search Depop listings |
| `GET` | `/depop/search-sellers` | `depop-search-sellers` | Search Depop sellers by name |
| `GET` | `/depop/search/facets` | `depop-search-facets` | Depop search result-count breakdowns |
| `GET` | `/depop/shop/{username}` | `depop-shop` | Get a Depop seller's shop |
| `GET` | `/depop/sizes` | `depop-sizes` | Get Depop's size taxonomy |
| `GET` | `/depop/suggest` | `depop-suggest` | Depop search-box autocomplete |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
