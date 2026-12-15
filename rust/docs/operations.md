# Crawlora Depop Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `10`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| depop | `depop.brands` | `depop-brands` | `GET /depop/brands` | none | `ApiKeyAuth` | `DepopBrandsResponse` |  |
| depop | `depop.categories` | `depop-categories` | `GET /depop/categories` | none | `ApiKeyAuth` | `DepopCategoriesResponse` |  |
| depop | `depop.item` | `depop-item` | `GET /depop/item/{slug}` | `slug` (path String required) | `ApiKeyAuth` | `DepopItemResponse` |  |
| depop | `depop.item_similar` | `depop-item-similar` | `GET /depop/item/{slug}/similar` | `slug` (path String required)<br>`limit` (query i64)<br>`after` (query String) | `ApiKeyAuth` | `DepopItemSimilarResponse` |  |
| depop | `depop.search` | `depop-search` | `GET /depop/search` | `query` (query String required)<br>`price_min` (query f64)<br>`price_max` (query f64)<br>`condition` (query String)<br>`colours` (query String)<br>`on_sale` (query bool)<br>`sort` (query String)<br>`category` (query String)<br>`subcategory` (query String)<br>`gender` (query String)<br>`is_kids` (query bool)<br>`brand_ids` (query String)<br>`sizes` (query String)<br>`after` (query String) | `ApiKeyAuth` | `DepopSearchResponse` |  |
| depop | `depop.search_sellers` | `depop-search-sellers` | `GET /depop/search-sellers` | `query` (query String required) | `ApiKeyAuth` | `DepopSearchSellersResponse` |  |
| depop | `depop.search_facets` | `depop-search-facets` | `GET /depop/search/facets` | `query` (query String required) | `ApiKeyAuth` | `DepopSearchFacetsResponse` |  |
| depop | `depop.shop` | `depop-shop` | `GET /depop/shop/{username}` | `username` (path String required)<br>`price_min` (query f64)<br>`price_max` (query f64)<br>`condition` (query String)<br>`colours` (query String)<br>`on_sale` (query bool)<br>`sort` (query String)<br>`category` (query String)<br>`subcategory` (query String)<br>`gender` (query String)<br>`sizes` (query String) | `ApiKeyAuth` | `DepopShopResponse` |  |
| depop | `depop.sizes` | `depop-sizes` | `GET /depop/sizes` | none | `ApiKeyAuth` | `DepopSizesResponse` |  |
| depop | `depop.suggest` | `depop-suggest` | `GET /depop/suggest` | `query` (query String required) | `ApiKeyAuth` | `DepopSuggestResponse` |  |
