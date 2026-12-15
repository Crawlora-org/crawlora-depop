# Depop clients for Crawlora

Official Crawlora client packages for the hosted Depop API. Access 10 API endpoints covering fashion listing and seller search, product and seller details, categories, and facets from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Depop locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Depop or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/depop`](javascript/README.md)
- Python: [`crawlora-depop`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-depop`](go.mod)
- Ruby: [`crawlora-depop`](ruby/README.md)
- Java: [`net.crawlora:crawlora-depop:0.1.0`](java/README.md)
- PHP: [`crawlora/depop`](php/README.md)
- Rust: [`crawlora-depop`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 10 selected public Depop API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
