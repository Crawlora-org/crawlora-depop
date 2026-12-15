# Depop API endpoint reference and client usage

This reference lists all 10 public Depop API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/depop`, `crawlora-depop`, and `crawlora-depop` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Depop locally; Crawlora is independent from and not endorsed by Depop or its owners.

The package tracks the public API contract revision `sha256:93a3142d73610759e1292dbef6671c9e460fa6d7859669733ed0a3609df9a3c4` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `depop`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `brands` | `brands` | `depop.brands` | `GET /depop/brands` | — | Depop's full brand directory |
| `categories` | `categories` | `depop.categories` | `GET /depop/categories` | — | Get Depop's category taxonomy |
| `item` | `item` | `depop.item` | `GET /depop/item/{slug}` | `slug` (path, required) | Get Depop item detail |
| `itemSimilar` | `item_similar` | `depop.item_similar` | `GET /depop/item/{slug}/similar` | `slug` (path, required), `limit` (query, optional), `after` (query, optional) | Get Depop items similar to a listing |
| `search` | `search` | `depop.search` | `GET /depop/search` | `query` (query, required), `price_min` (query, optional), `price_max` (query, optional), `condition` (query, optional), `colours` (query, optional), `on_sale` (query, optional), `sort` (query, optional), `category` (query, optional), `subcategory` (query, optional), `gender` (query, optional), `is_kids` (query, optional), `brand_ids` (query, optional), `sizes` (query, optional), `after` (query, optional) | Search Depop listings |
| `searchFacets` | `search_facets` | `depop.search_facets` | `GET /depop/search/facets` | `query` (query, required) | Depop search result-count breakdowns |
| `searchSellers` | `search_sellers` | `depop.search_sellers` | `GET /depop/search-sellers` | `query` (query, required) | Search Depop sellers by name |
| `shop` | `shop` | `depop.shop` | `GET /depop/shop/{username}` | `username` (path, required), `price_min` (query, optional), `price_max` (query, optional), `condition` (query, optional), `colours` (query, optional), `on_sale` (query, optional), `sort` (query, optional), `category` (query, optional), `subcategory` (query, optional), `gender` (query, optional), `sizes` (query, optional) | Get a Depop seller's shop |
| `sizes` | `sizes` | `depop.sizes` | `GET /depop/sizes` | — | Get Depop's size taxonomy |
| `suggest` | `suggest` | `depop.suggest` | `GET /depop/suggest` | `query` (query, required) | Depop search-box autocomplete |

## Client forms

- JavaScript: import `DepopClient` (also exported as `Client`) from `@crawlora-org/depop`; use `new DepopClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `DepopClient` (also exported as `Client`) from `crawlora_depop`; use `with DepopClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncDepopClient`, used with `async with` and `await`.
- Rust: add `crawlora-depop` with Cargo; import `Client` and the generated operation parameter struct, then call `client.depop.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-depop/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
