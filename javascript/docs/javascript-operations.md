# Crawlora Depop JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| depop | `depop.brands` | `depop-brands` | `GET /depop/brands` | none | `ApiKeyAuth` | `DepopBrandsResponse` |  |
| depop | `depop.categories` | `depop-categories` | `GET /depop/categories` | none | `ApiKeyAuth` | `DepopCategoriesResponse` |  |
| depop | `depop.item` | `depop-item` | `GET /depop/item/{slug}` | `slug` (path string required) | `ApiKeyAuth` | `DepopItemResponse` |  |
| depop | `depop.itemSimilar` | `depop-item-similar` | `GET /depop/item/{slug}/similar` | `slug` (path string required)<br>`limit` (query number)<br>`after` (query string) | `ApiKeyAuth` | `DepopItemSimilarResponse` |  |
| depop | `depop.search` | `depop-search` | `GET /depop/search` | `query` (query string required)<br>`price_min` (query number)<br>`price_max` (query number)<br>`condition` (query string)<br>`colours` (query string)<br>`on_sale` (query boolean)<br>`sort` (query string)<br>`category` (query string)<br>`subcategory` (query string)<br>`gender` (query string)<br>`is_kids` (query boolean)<br>`brand_ids` (query string)<br>`sizes` (query string)<br>`after` (query string) | `ApiKeyAuth` | `DepopSearchResponse` |  |
| depop | `depop.searchSellers` | `depop-search-sellers` | `GET /depop/search-sellers` | `query` (query string required) | `ApiKeyAuth` | `DepopSearchSellersResponse` |  |
| depop | `depop.searchFacets` | `depop-search-facets` | `GET /depop/search/facets` | `query` (query string required) | `ApiKeyAuth` | `DepopSearchFacetsResponse` |  |
| depop | `depop.shop` | `depop-shop` | `GET /depop/shop/{username}` | `username` (path string required)<br>`price_min` (query number)<br>`price_max` (query number)<br>`condition` (query string)<br>`colours` (query string)<br>`on_sale` (query boolean)<br>`sort` (query string)<br>`category` (query string)<br>`subcategory` (query string)<br>`gender` (query string)<br>`sizes` (query string) | `ApiKeyAuth` | `DepopShopResponse` |  |
| depop | `depop.sizes` | `depop-sizes` | `GET /depop/sizes` | none | `ApiKeyAuth` | `DepopSizesResponse` |  |
| depop | `depop.suggest` | `depop-suggest` | `GET /depop/suggest` | `query` (query string required) | `ApiKeyAuth` | `DepopSuggestResponse` |  |
