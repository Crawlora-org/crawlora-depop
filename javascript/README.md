# @crawlora-org/depop — Depop API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Depop API.
It exposes 10 API endpoints for fashion listing and seller search, product and seller details, categories, and facets through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-javascript-homepage). It does not run a browser or scrape Depop locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Depop or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-javascript-pricing)

## Install

```sh
npm install @crawlora-org/depop
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { DepopClient } from "@crawlora-org/depop";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new DepopClient({ apiKey });
const result1 = await client.search({ query: "denim jacket" });
console.log(result1);
const result2 = await client.categories({});
console.log(result2);
```

The client also exports `Client` as an alias for `DepopClient`. Operation
methods are available directly in camelCase and through the `depop`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-depop/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-depop/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Depop API endpoints

This package exposes each route below as a direct method and through the `depop` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-depop/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
