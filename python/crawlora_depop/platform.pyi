from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelDepopSuggestResponseDoc = TypedDict('ModelDepopSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDepopSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDepopSuggestResponse = TypedDict('ModelDepopSuggestResponse', {
    'extras': NotRequired[dict[str, Any]],
    'query': NotRequired[str],
    'suggestions': NotRequired[list[ModelDepopSuggestion]],
}, total=False)

ModelDepopSuggestion = TypedDict('ModelDepopSuggestion', {
    'extras': NotRequired[dict[str, Any]],
    'gender': NotRequired[str],
    'group': NotRequired[str],
    'suggested_filter_label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelDepopSizesResponseDoc = TypedDict('ModelDepopSizesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDepopSizesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDepopSizesResponse = TypedDict('ModelDepopSizesResponse', {
    'departments': NotRequired[list[ModelDepopSizeDepartment]],
    'extras': NotRequired[dict[str, Any]],
}, total=False)

ModelDepopSizeDepartment = TypedDict('ModelDepopSizeDepartment', {
    'categories': NotRequired[list[ModelDepopSizeCategory]],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelDepopSizeCategory = TypedDict('ModelDepopSizeCategory', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'regions': NotRequired[list[ModelDepopSizeRegion]],
}, total=False)

ModelDepopSizeRegion = TypedDict('ModelDepopSizeRegion', {
    'region': NotRequired[str],
    'sizes': NotRequired[list[ModelDepopSizeOption]],
}, total=False)

ModelDepopSizeOption = TypedDict('ModelDepopSizeOption', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelDepopShopResponseDoc = TypedDict('ModelDepopShopResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDepopShopResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDepopShopResponse = TypedDict('ModelDepopShopResponse', {
    'activity_status': NotRequired[str],
    'avatar_url': NotRequired[str],
    'bio': NotRequired[str],
    'display_name': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'followers_count': NotRequired[int],
    'following_count': NotRequired[int],
    'items': NotRequired[list[ModelDepopShopItem]],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'sold_count': NotRequired[int],
    'username': NotRequired[str],
    'verified': NotRequired[bool],
}, total=False)

ModelDepopShopItem = TypedDict('ModelDepopShopItem', {
    'currency': NotRequired[str],
    'id': NotRequired[str],
    'original_price_cents': NotRequired[int],
    'price_cents': NotRequired[int],
    'thumbnail_url': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelDepopSearchFacetsResponseDoc = TypedDict('ModelDepopSearchFacetsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDepopSearchFacetsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDepopSearchFacetsResponse = TypedDict('ModelDepopSearchFacetsResponse', {
    'departments': NotRequired[list[ModelDepopDepartmentFacets]],
    'extras': NotRequired[dict[str, Any]],
    'query': NotRequired[str],
}, total=False)

ModelDepopDepartmentFacets = TypedDict('ModelDepopDepartmentFacets', {
    'categories': NotRequired[list[ModelDepopFacetCount]],
    'count': NotRequired[int],
    'department': NotRequired[str],
    'subcategories': NotRequired[list[ModelDepopFacetCount]],
}, total=False)

ModelDepopFacetCount = TypedDict('ModelDepopFacetCount', {
    'count': NotRequired[int],
    'id': NotRequired[str],
}, total=False)

ModelDepopSearchSellersResponseDoc = TypedDict('ModelDepopSearchSellersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDepopSearchSellersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDepopSearchSellersResponse = TypedDict('ModelDepopSearchSellersResponse', {
    'query': NotRequired[str],
    'sellers': NotRequired[list[ModelDepopSellerSummary]],
}, total=False)

ModelDepopSellerSummary = TypedDict('ModelDepopSellerSummary', {
    'avatar_url': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'first_name': NotRequired[str],
    'id': NotRequired[int],
    'last_name': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelDepopSearchResponseDoc = TypedDict('ModelDepopSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDepopSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDepopSearchResponse = TypedDict('ModelDepopSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelDepopItemSummary]],
    'next_cursor': NotRequired[str],
    'query': NotRequired[str],
    'total_results': NotRequired[int],
}, total=False)

ModelDepopItemSummary = TypedDict('ModelDepopItemSummary', {
    'brand_name': NotRequired[str],
    'colours': NotRequired[list[str]],
    'condition': NotRequired[str],
    'currency': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'like_count': NotRequired[int],
    'location': NotRequired[str],
    'photos': NotRequired[list[str]],
    'price_cents': NotRequired[int],
    'shipping_cents': NotRequired[int],
    'sizes': NotRequired[list[str]],
    'thumbnail_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelDepopSimilarItemsResponseDoc = TypedDict('ModelDepopSimilarItemsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDepopSimilarItemsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDepopSimilarItemsResponse = TypedDict('ModelDepopSimilarItemsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'has_more': NotRequired[bool],
    'items': NotRequired[list[ModelDepopItemSummary]],
    'next_cursor': NotRequired[str],
}, total=False)

ModelDepopItemDetailResponse = TypedDict('ModelDepopItemDetailResponse', {
    'brand_name': NotRequired[str],
    'colours': NotRequired[list[str]],
    'condition': NotRequired[str],
    'currency': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'location': NotRequired[str],
    'original_price_cents': NotRequired[int],
    'photos': NotRequired[list[str]],
    'price_cents': NotRequired[int],
    'seller': NotRequired[ModelDepopSeller],
    'shipping_cents': NotRequired[int],
    'similar_items': NotRequired[list[ModelDepopItemSummary]],
    'sizes': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelDepopSeller = TypedDict('ModelDepopSeller', {
    'first_name': NotRequired[str],
    'id': NotRequired[int],
    'picture_url': NotRequired[str],
    'username': NotRequired[str],
    'verified': NotRequired[bool],
}, total=False)

ModelDepopCategoriesResponseDoc = TypedDict('ModelDepopCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDepopCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDepopCategoriesResponse = TypedDict('ModelDepopCategoriesResponse', {
    'departments': NotRequired[list[ModelDepopDepartment]],
}, total=False)

ModelDepopDepartment = TypedDict('ModelDepopDepartment', {
    'categories': NotRequired[list[ModelDepopCategory]],
    'gender': NotRequired[str],
    'id': NotRequired[str],
    'is_kids': NotRequired[bool],
    'name': NotRequired[str],
}, total=False)

ModelDepopCategory = TypedDict('ModelDepopCategory', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'subcategories': NotRequired[list[ModelDepopSubcategory]],
}, total=False)

ModelDepopSubcategory = TypedDict('ModelDepopSubcategory', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelDepopBrandsResponseDoc = TypedDict('ModelDepopBrandsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDepopBrandsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelDepopBrandsResponse = TypedDict('ModelDepopBrandsResponse', {
    'brands': NotRequired[list[ModelDepopBrand]],
    'extras': NotRequired[dict[str, Any]],
    'total': NotRequired[int],
}, total=False)

ModelDepopBrand = TypedDict('ModelDepopBrand', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

DepopBrandsResponse = ModelDepopBrandsResponseDoc
DepopBrandsParams = TypedDict('DepopBrandsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DepopCategoriesResponse = ModelDepopCategoriesResponseDoc
DepopCategoriesParams = TypedDict('DepopCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DepopItemResponse = ModelDepopItemDetailResponse
DepopItemParams = TypedDict('DepopItemParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

DepopItemSimilarResponse = ModelDepopSimilarItemsResponseDoc
DepopItemSimilarParams = TypedDict('DepopItemSimilarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

DepopSearchResponse = ModelDepopSearchResponseDoc
DepopSearchParams = TypedDict('DepopSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'condition': NotRequired[str],
    'colours': NotRequired[str],
    'on_sale': NotRequired[bool],
    'sort': NotRequired[str],
    'category': NotRequired[str],
    'subcategory': NotRequired[str],
    'gender': NotRequired[str],
    'is_kids': NotRequired[bool],
    'brand_ids': NotRequired[str],
    'sizes': NotRequired[str],
    'after': NotRequired[str],
}, total=False)

DepopSearchSellersResponse = ModelDepopSearchSellersResponseDoc
DepopSearchSellersParams = TypedDict('DepopSearchSellersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
}, total=False)

DepopSearchFacetsResponse = ModelDepopSearchFacetsResponseDoc
DepopSearchFacetsParams = TypedDict('DepopSearchFacetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
}, total=False)

DepopShopResponse = ModelDepopShopResponseDoc
DepopShopParams = TypedDict('DepopShopParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'condition': NotRequired[str],
    'colours': NotRequired[str],
    'on_sale': NotRequired[bool],
    'sort': NotRequired[str],
    'category': NotRequired[str],
    'subcategory': NotRequired[str],
    'gender': NotRequired[str],
    'sizes': NotRequired[str],
}, total=False)

DepopSizesResponse = ModelDepopSizesResponseDoc
DepopSizesParams = TypedDict('DepopSizesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DepopSuggestResponse = ModelDepopSuggestResponseDoc
DepopSuggestParams = TypedDict('DepopSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
}, total=False)

class DepopGroup:
    @overload
    def brands(self, **params: Unpack[DepopBrandsStreamParams]) -> BinaryIO: ...
    @overload
    def brands(self, **params: Unpack[DepopBrandsTextResponseParams]) -> str: ...
    @overload
    def brands(self, **params: Unpack[DepopBrandsDefaultParams]) -> DepopBrandsResponse: ...
    @overload
    def categories(self, **params: Unpack[DepopCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[DepopCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[DepopCategoriesDefaultParams]) -> DepopCategoriesResponse: ...
    @overload
    def item(self, **params: Unpack[DepopItemStreamParams]) -> BinaryIO: ...
    @overload
    def item(self, **params: Unpack[DepopItemTextResponseParams]) -> str: ...
    @overload
    def item(self, **params: Unpack[DepopItemDefaultParams]) -> DepopItemResponse: ...
    @overload
    def item_similar(self, **params: Unpack[DepopItemSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def item_similar(self, **params: Unpack[DepopItemSimilarTextResponseParams]) -> str: ...
    @overload
    def item_similar(self, **params: Unpack[DepopItemSimilarDefaultParams]) -> DepopItemSimilarResponse: ...
    @overload
    def search(self, **params: Unpack[DepopSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[DepopSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[DepopSearchDefaultParams]) -> DepopSearchResponse: ...
    @overload
    def search_sellers(self, **params: Unpack[DepopSearchSellersStreamParams]) -> BinaryIO: ...
    @overload
    def search_sellers(self, **params: Unpack[DepopSearchSellersTextResponseParams]) -> str: ...
    @overload
    def search_sellers(self, **params: Unpack[DepopSearchSellersDefaultParams]) -> DepopSearchSellersResponse: ...
    @overload
    def search_facets(self, **params: Unpack[DepopSearchFacetsStreamParams]) -> BinaryIO: ...
    @overload
    def search_facets(self, **params: Unpack[DepopSearchFacetsTextResponseParams]) -> str: ...
    @overload
    def search_facets(self, **params: Unpack[DepopSearchFacetsDefaultParams]) -> DepopSearchFacetsResponse: ...
    @overload
    def shop(self, **params: Unpack[DepopShopStreamParams]) -> BinaryIO: ...
    @overload
    def shop(self, **params: Unpack[DepopShopTextResponseParams]) -> str: ...
    @overload
    def shop(self, **params: Unpack[DepopShopDefaultParams]) -> DepopShopResponse: ...
    @overload
    def sizes(self, **params: Unpack[DepopSizesStreamParams]) -> BinaryIO: ...
    @overload
    def sizes(self, **params: Unpack[DepopSizesTextResponseParams]) -> str: ...
    @overload
    def sizes(self, **params: Unpack[DepopSizesDefaultParams]) -> DepopSizesResponse: ...
    @overload
    def suggest(self, **params: Unpack[DepopSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[DepopSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[DepopSuggestDefaultParams]) -> DepopSuggestResponse: ...

OperationId = Literal[
    'depop-brands',
    'depop-categories',
    'depop-item',
    'depop-item-similar',
    'depop-search',
    'depop-search-sellers',
    'depop-search-facets',
    'depop-shop',
    'depop-sizes',
    'depop-suggest',
]

class CrawloraClient:
    depop: DepopGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['depop-brands'],
        params: DepopBrandsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopBrandsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['depop-categories'],
        params: DepopCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['depop-item'],
        params: DepopItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopItemResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['depop-item-similar'],
        params: DepopItemSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopItemSimilarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['depop-search'],
        params: DepopSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['depop-search-sellers'],
        params: DepopSearchSellersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopSearchSellersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['depop-search-facets'],
        params: DepopSearchFacetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopSearchFacetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['depop-shop'],
        params: DepopShopParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopShopResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['depop-sizes'],
        params: DepopSizesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopSizesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['depop-suggest'],
        params: DepopSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['depop-brands'],
        params: DepopBrandsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopBrandsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['depop-categories'],
        params: DepopCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['depop-item'],
        params: DepopItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopItemResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['depop-item-similar'],
        params: DepopItemSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopItemSimilarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['depop-search'],
        params: DepopSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['depop-search-sellers'],
        params: DepopSearchSellersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopSearchSellersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['depop-search-facets'],
        params: DepopSearchFacetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopSearchFacetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['depop-shop'],
        params: DepopShopParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopShopResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['depop-sizes'],
        params: DepopSizesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopSizesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['depop-suggest'],
        params: DepopSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DepopSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class DepopClient(CrawloraClient):
    def __enter__(self) -> DepopClient: ...
    @overload
    def brands(self, **params: Unpack[DepopBrandsStreamParams]) -> BinaryIO: ...
    @overload
    def brands(self, **params: Unpack[DepopBrandsTextResponseParams]) -> str: ...
    @overload
    def brands(self, **params: Unpack[DepopBrandsDefaultParams]) -> DepopBrandsResponse: ...
    @overload
    def categories(self, **params: Unpack[DepopCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[DepopCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[DepopCategoriesDefaultParams]) -> DepopCategoriesResponse: ...
    @overload
    def item(self, **params: Unpack[DepopItemStreamParams]) -> BinaryIO: ...
    @overload
    def item(self, **params: Unpack[DepopItemTextResponseParams]) -> str: ...
    @overload
    def item(self, **params: Unpack[DepopItemDefaultParams]) -> DepopItemResponse: ...
    @overload
    def item_similar(self, **params: Unpack[DepopItemSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def item_similar(self, **params: Unpack[DepopItemSimilarTextResponseParams]) -> str: ...
    @overload
    def item_similar(self, **params: Unpack[DepopItemSimilarDefaultParams]) -> DepopItemSimilarResponse: ...
    @overload
    def search(self, **params: Unpack[DepopSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[DepopSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[DepopSearchDefaultParams]) -> DepopSearchResponse: ...
    @overload
    def search_sellers(self, **params: Unpack[DepopSearchSellersStreamParams]) -> BinaryIO: ...
    @overload
    def search_sellers(self, **params: Unpack[DepopSearchSellersTextResponseParams]) -> str: ...
    @overload
    def search_sellers(self, **params: Unpack[DepopSearchSellersDefaultParams]) -> DepopSearchSellersResponse: ...
    @overload
    def search_facets(self, **params: Unpack[DepopSearchFacetsStreamParams]) -> BinaryIO: ...
    @overload
    def search_facets(self, **params: Unpack[DepopSearchFacetsTextResponseParams]) -> str: ...
    @overload
    def search_facets(self, **params: Unpack[DepopSearchFacetsDefaultParams]) -> DepopSearchFacetsResponse: ...
    @overload
    def shop(self, **params: Unpack[DepopShopStreamParams]) -> BinaryIO: ...
    @overload
    def shop(self, **params: Unpack[DepopShopTextResponseParams]) -> str: ...
    @overload
    def shop(self, **params: Unpack[DepopShopDefaultParams]) -> DepopShopResponse: ...
    @overload
    def sizes(self, **params: Unpack[DepopSizesStreamParams]) -> BinaryIO: ...
    @overload
    def sizes(self, **params: Unpack[DepopSizesTextResponseParams]) -> str: ...
    @overload
    def sizes(self, **params: Unpack[DepopSizesDefaultParams]) -> DepopSizesResponse: ...
    @overload
    def suggest(self, **params: Unpack[DepopSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[DepopSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[DepopSuggestDefaultParams]) -> DepopSuggestResponse: ...

class AsyncDepopClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncDepopClient: ...
    depop: _AsyncDepopGroup
    @overload
    async def brands(self, **params: Unpack[DepopBrandsStreamParams]) -> BinaryIO: ...
    @overload
    async def brands(self, **params: Unpack[DepopBrandsTextResponseParams]) -> str: ...
    @overload
    async def brands(self, **params: Unpack[DepopBrandsDefaultParams]) -> DepopBrandsResponse: ...
    @overload
    async def categories(self, **params: Unpack[DepopCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[DepopCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[DepopCategoriesDefaultParams]) -> DepopCategoriesResponse: ...
    @overload
    async def item(self, **params: Unpack[DepopItemStreamParams]) -> BinaryIO: ...
    @overload
    async def item(self, **params: Unpack[DepopItemTextResponseParams]) -> str: ...
    @overload
    async def item(self, **params: Unpack[DepopItemDefaultParams]) -> DepopItemResponse: ...
    @overload
    async def item_similar(self, **params: Unpack[DepopItemSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def item_similar(self, **params: Unpack[DepopItemSimilarTextResponseParams]) -> str: ...
    @overload
    async def item_similar(self, **params: Unpack[DepopItemSimilarDefaultParams]) -> DepopItemSimilarResponse: ...
    @overload
    async def search(self, **params: Unpack[DepopSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[DepopSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[DepopSearchDefaultParams]) -> DepopSearchResponse: ...
    @overload
    async def search_sellers(self, **params: Unpack[DepopSearchSellersStreamParams]) -> BinaryIO: ...
    @overload
    async def search_sellers(self, **params: Unpack[DepopSearchSellersTextResponseParams]) -> str: ...
    @overload
    async def search_sellers(self, **params: Unpack[DepopSearchSellersDefaultParams]) -> DepopSearchSellersResponse: ...
    @overload
    async def search_facets(self, **params: Unpack[DepopSearchFacetsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_facets(self, **params: Unpack[DepopSearchFacetsTextResponseParams]) -> str: ...
    @overload
    async def search_facets(self, **params: Unpack[DepopSearchFacetsDefaultParams]) -> DepopSearchFacetsResponse: ...
    @overload
    async def shop(self, **params: Unpack[DepopShopStreamParams]) -> BinaryIO: ...
    @overload
    async def shop(self, **params: Unpack[DepopShopTextResponseParams]) -> str: ...
    @overload
    async def shop(self, **params: Unpack[DepopShopDefaultParams]) -> DepopShopResponse: ...
    @overload
    async def sizes(self, **params: Unpack[DepopSizesStreamParams]) -> BinaryIO: ...
    @overload
    async def sizes(self, **params: Unpack[DepopSizesTextResponseParams]) -> str: ...
    @overload
    async def sizes(self, **params: Unpack[DepopSizesDefaultParams]) -> DepopSizesResponse: ...
    @overload
    async def suggest(self, **params: Unpack[DepopSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[DepopSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[DepopSuggestDefaultParams]) -> DepopSuggestResponse: ...

class _AsyncDepopGroup:
    @overload
    async def brands(self, **params: Unpack[DepopBrandsStreamParams]) -> BinaryIO: ...
    @overload
    async def brands(self, **params: Unpack[DepopBrandsTextResponseParams]) -> str: ...
    @overload
    async def brands(self, **params: Unpack[DepopBrandsDefaultParams]) -> DepopBrandsResponse: ...
    @overload
    async def categories(self, **params: Unpack[DepopCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[DepopCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[DepopCategoriesDefaultParams]) -> DepopCategoriesResponse: ...
    @overload
    async def item(self, **params: Unpack[DepopItemStreamParams]) -> BinaryIO: ...
    @overload
    async def item(self, **params: Unpack[DepopItemTextResponseParams]) -> str: ...
    @overload
    async def item(self, **params: Unpack[DepopItemDefaultParams]) -> DepopItemResponse: ...
    @overload
    async def item_similar(self, **params: Unpack[DepopItemSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def item_similar(self, **params: Unpack[DepopItemSimilarTextResponseParams]) -> str: ...
    @overload
    async def item_similar(self, **params: Unpack[DepopItemSimilarDefaultParams]) -> DepopItemSimilarResponse: ...
    @overload
    async def search(self, **params: Unpack[DepopSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[DepopSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[DepopSearchDefaultParams]) -> DepopSearchResponse: ...
    @overload
    async def search_sellers(self, **params: Unpack[DepopSearchSellersStreamParams]) -> BinaryIO: ...
    @overload
    async def search_sellers(self, **params: Unpack[DepopSearchSellersTextResponseParams]) -> str: ...
    @overload
    async def search_sellers(self, **params: Unpack[DepopSearchSellersDefaultParams]) -> DepopSearchSellersResponse: ...
    @overload
    async def search_facets(self, **params: Unpack[DepopSearchFacetsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_facets(self, **params: Unpack[DepopSearchFacetsTextResponseParams]) -> str: ...
    @overload
    async def search_facets(self, **params: Unpack[DepopSearchFacetsDefaultParams]) -> DepopSearchFacetsResponse: ...
    @overload
    async def shop(self, **params: Unpack[DepopShopStreamParams]) -> BinaryIO: ...
    @overload
    async def shop(self, **params: Unpack[DepopShopTextResponseParams]) -> str: ...
    @overload
    async def shop(self, **params: Unpack[DepopShopDefaultParams]) -> DepopShopResponse: ...
    @overload
    async def sizes(self, **params: Unpack[DepopSizesStreamParams]) -> BinaryIO: ...
    @overload
    async def sizes(self, **params: Unpack[DepopSizesTextResponseParams]) -> str: ...
    @overload
    async def sizes(self, **params: Unpack[DepopSizesDefaultParams]) -> DepopSizesResponse: ...
    @overload
    async def suggest(self, **params: Unpack[DepopSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[DepopSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[DepopSuggestDefaultParams]) -> DepopSuggestResponse: ...

DepopBrandsDefaultParams = TypedDict('DepopBrandsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DepopBrandsTextResponseParams = TypedDict('DepopBrandsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DepopBrandsStreamParams = TypedDict('DepopBrandsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DepopCategoriesDefaultParams = TypedDict('DepopCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DepopCategoriesTextResponseParams = TypedDict('DepopCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DepopCategoriesStreamParams = TypedDict('DepopCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DepopItemDefaultParams = TypedDict('DepopItemDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

DepopItemTextResponseParams = TypedDict('DepopItemTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

DepopItemStreamParams = TypedDict('DepopItemStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

DepopItemSimilarDefaultParams = TypedDict('DepopItemSimilarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

DepopItemSimilarTextResponseParams = TypedDict('DepopItemSimilarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

DepopItemSimilarStreamParams = TypedDict('DepopItemSimilarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'limit': NotRequired[int],
    'after': NotRequired[str],
}, total=False)

DepopSearchDefaultParams = TypedDict('DepopSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'condition': NotRequired[str],
    'colours': NotRequired[str],
    'on_sale': NotRequired[bool],
    'sort': NotRequired[str],
    'category': NotRequired[str],
    'subcategory': NotRequired[str],
    'gender': NotRequired[str],
    'is_kids': NotRequired[bool],
    'brand_ids': NotRequired[str],
    'sizes': NotRequired[str],
    'after': NotRequired[str],
}, total=False)

DepopSearchTextResponseParams = TypedDict('DepopSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'condition': NotRequired[str],
    'colours': NotRequired[str],
    'on_sale': NotRequired[bool],
    'sort': NotRequired[str],
    'category': NotRequired[str],
    'subcategory': NotRequired[str],
    'gender': NotRequired[str],
    'is_kids': NotRequired[bool],
    'brand_ids': NotRequired[str],
    'sizes': NotRequired[str],
    'after': NotRequired[str],
}, total=False)

DepopSearchStreamParams = TypedDict('DepopSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'condition': NotRequired[str],
    'colours': NotRequired[str],
    'on_sale': NotRequired[bool],
    'sort': NotRequired[str],
    'category': NotRequired[str],
    'subcategory': NotRequired[str],
    'gender': NotRequired[str],
    'is_kids': NotRequired[bool],
    'brand_ids': NotRequired[str],
    'sizes': NotRequired[str],
    'after': NotRequired[str],
}, total=False)

DepopSearchSellersDefaultParams = TypedDict('DepopSearchSellersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
}, total=False)

DepopSearchSellersTextResponseParams = TypedDict('DepopSearchSellersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
}, total=False)

DepopSearchSellersStreamParams = TypedDict('DepopSearchSellersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
}, total=False)

DepopSearchFacetsDefaultParams = TypedDict('DepopSearchFacetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
}, total=False)

DepopSearchFacetsTextResponseParams = TypedDict('DepopSearchFacetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
}, total=False)

DepopSearchFacetsStreamParams = TypedDict('DepopSearchFacetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
}, total=False)

DepopShopDefaultParams = TypedDict('DepopShopDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'condition': NotRequired[str],
    'colours': NotRequired[str],
    'on_sale': NotRequired[bool],
    'sort': NotRequired[str],
    'category': NotRequired[str],
    'subcategory': NotRequired[str],
    'gender': NotRequired[str],
    'sizes': NotRequired[str],
}, total=False)

DepopShopTextResponseParams = TypedDict('DepopShopTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'condition': NotRequired[str],
    'colours': NotRequired[str],
    'on_sale': NotRequired[bool],
    'sort': NotRequired[str],
    'category': NotRequired[str],
    'subcategory': NotRequired[str],
    'gender': NotRequired[str],
    'sizes': NotRequired[str],
}, total=False)

DepopShopStreamParams = TypedDict('DepopShopStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'condition': NotRequired[str],
    'colours': NotRequired[str],
    'on_sale': NotRequired[bool],
    'sort': NotRequired[str],
    'category': NotRequired[str],
    'subcategory': NotRequired[str],
    'gender': NotRequired[str],
    'sizes': NotRequired[str],
}, total=False)

DepopSizesDefaultParams = TypedDict('DepopSizesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DepopSizesTextResponseParams = TypedDict('DepopSizesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DepopSizesStreamParams = TypedDict('DepopSizesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DepopSuggestDefaultParams = TypedDict('DepopSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
}, total=False)

DepopSuggestTextResponseParams = TypedDict('DepopSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
}, total=False)

DepopSuggestStreamParams = TypedDict('DepopSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
}, total=False)
