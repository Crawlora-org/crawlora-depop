# Crawlora Depop API client for Java

The official Java client for Crawlora's hosted Depop API. It exposes 10 endpoints covering fashion listing and seller search, product and seller details, categories, and facets. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-depop</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-java-console) to get an API key.

```java
import net.crawlora.depop.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("query", "denim jacket")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Depop API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-depop/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-depop)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-java-api-docs)
