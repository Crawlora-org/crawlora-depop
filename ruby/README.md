# Crawlora Depop API client for Ruby (`crawlora-depop`)

This Ruby gem calls Crawlora's hosted Depop API at `https://api.crawlora.net/api/v1`. It exposes 10 endpoints covering fashion listing and seller search, product and seller details, categories, and facets; it does not call or scrape Depop directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-ruby-pricing)

## Install

```ruby
gem "crawlora-depop"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/depop"

client = Crawlora::Depop::Client.new
result = client.request("depop-search", JSON.parse("{\"query\": \"denim jacket\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 10 API operations.

```ruby
client = Crawlora::Depop::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Depop API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-depop/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-depop) for account setup, the API operation reference, and release history.
