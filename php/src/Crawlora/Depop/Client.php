<?php

declare(strict_types=1);

namespace Crawlora\Depop;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'depop';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 10;
    public const OPERATION_IDS = ["depop-brands", "depop-categories", "depop-item", "depop-item-similar", "depop-search", "depop-search-facets", "depop-search-sellers", "depop-shop", "depop-sizes", "depop-suggest"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"depop-brands": {"bodyParam": null, "bodyRequired": false, "id": "depop-brands", "method": "GET", "params": [], "path": "/depop/brands", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "depop-categories": {"bodyParam": null, "bodyRequired": false, "id": "depop-categories", "method": "GET", "params": [], "path": "/depop/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "depop-item": {"bodyParam": null, "bodyRequired": false, "id": "depop-item", "method": "GET", "params": [{"description": "Depop item URL slug, e.g. from a search result's id field", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "ag_boutique-vintage-mid-rise-bootcut-levi-2476"}], "path": "/depop/item/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "depop-item-similar": {"bodyParam": null, "bodyRequired": false, "id": "depop-item-similar", "method": "GET", "params": [{"description": "Depop item URL slug, e.g. from a search result's id field", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "ag_boutique-vintage-mid-rise-bootcut-levi-2476"}, {"description": "Max results per page, 1-150", "in": "query", "name": "limit", "type": "integer", "x-example": 24}, {"description": "Opaque pagination cursor from a previous response's next_cursor field. Omit for the first page.", "in": "query", "name": "after", "type": "string"}], "path": "/depop/item/{slug}/similar", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "depop-search": {"bodyParam": null, "bodyRequired": false, "id": "depop-search", "method": "GET", "params": [{"description": "Free-text keyword search", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "nike jacket"}, {"description": "Minimum listing price in USD", "in": "query", "name": "price_min", "type": "number", "x-example": 15}, {"description": "Maximum listing price in USD", "in": "query", "name": "price_max", "type": "number", "x-example": 50}, {"description": "Comma-separated condition filter: brand_new, used_like_new, used_excellent, used_good, used_fair", "in": "query", "name": "condition", "type": "string", "x-example": "used_excellent,used_good"}, {"description": "Comma-separated colour filter: black, grey, white, brown, tan, cream, yellow, red, burgundy, orange, pink, purple, blue, navy, green, khaki, multi", "in": "query", "name": "colours", "type": "string", "x-example": "black,white"}, {"description": "Restrict results to discounted listings", "in": "query", "name": "on_sale", "type": "boolean"}, {"description": "Sort order: relevance, price_low_to_high, price_high_to_low", "in": "query", "name": "sort", "type": "string", "x-example": "price_low_to_high"}, {"description": "Depop category slug: tops, bottoms, dresses, coats-jackets, jumpsuit-and-playsuit, suits, footwear, accessories, nightwear, underwear, swim-beach-wear, fancy-dress, sleepsuits-and-bodysuits, bundles, beauty, face-masks, home, tech-accessories, film, art, books-and-magazine, music, party-supplies, sports-equipment-accesories, toys, umbrella. See GET /depop/categories for a machine-readable enumeration with names and subcategories.", "in": "query", "name": "category", "type": "string", "x-example": "tops"}, {"description": "Comma-separated Depop subcategory slug(s), scoped within category. See GET /depop/categories for the full list per category.", "in": "query", "name": "subcategory", "type": "string", "x-example": "tshirts,hoodies"}, {"description": "Department filter: female, male", "in": "query", "name": "gender", "type": "string", "x-example": "female"}, {"description": "Kids-department filter: true restricts results to kids items only, false excludes them, omitted returns both.", "in": "query", "name": "is_kids", "type": "boolean"}, {"description": "Comma-separated Depop internal numeric brand ids. Not documented by Depop -- find a brand's id by browsing its depop.com/brands/<slug>/ page.", "in": "query", "name": "brand_ids", "type": "string", "x-example": "219"}, {"description": "Comma-separated Depop size composite ids (format {size_set_id}.{id}, e.g. \\", "in": "query", "name": "sizes", "type": "string", "x-example": "4.17"}, {"description": "Opaque pagination cursor from a previous response's next_cursor field. Omit for the first page.", "in": "query", "name": "after", "type": "string"}], "path": "/depop/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "price_min", "type": "number"}, {"in": "query", "name": "price_max", "type": "number"}, {"in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "colours", "type": "string"}, {"in": "query", "name": "on_sale", "type": "boolean"}, {"in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "subcategory", "type": "string"}, {"in": "query", "name": "gender", "type": "string"}, {"in": "query", "name": "is_kids", "type": "boolean"}, {"in": "query", "name": "brand_ids", "type": "string"}, {"in": "query", "name": "sizes", "type": "string"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "depop-search-facets": {"bodyParam": null, "bodyRequired": false, "id": "depop-search-facets", "method": "GET", "params": [{"description": "Free-text keyword search", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "bandage dress"}], "path": "/depop/search/facets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "depop-search-sellers": {"bodyParam": null, "bodyRequired": false, "id": "depop-search-sellers", "method": "GET", "params": [{"description": "Seller name or username to search for", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "vintage nike"}], "path": "/depop/search-sellers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "depop-shop": {"bodyParam": null, "bodyRequired": false, "id": "depop-shop", "method": "GET", "params": [{"description": "Depop seller username, e.g. from a shop page URL segment", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "villafanashop"}, {"description": "Minimum listing price in USD", "in": "query", "name": "price_min", "type": "number", "x-example": 15}, {"description": "Maximum listing price in USD", "in": "query", "name": "price_max", "type": "number", "x-example": 50}, {"description": "Comma-separated condition filter: brand_new, used_like_new, used_excellent, used_good, used_fair", "in": "query", "name": "condition", "type": "string", "x-example": "used_excellent,used_good"}, {"description": "Comma-separated colour filter: black, grey, white, brown, tan, cream, yellow, red, burgundy, orange, pink, purple, blue, navy, green, khaki, multi", "in": "query", "name": "colours", "type": "string", "x-example": "black,white"}, {"description": "Restrict results to discounted listings", "in": "query", "name": "on_sale", "type": "boolean"}, {"description": "Sort order: relevance, price_low_to_high, price_high_to_low, recently_listed", "in": "query", "name": "sort", "type": "string", "x-example": "price_low_to_high"}, {"description": "Depop category slug: tops, bottoms, dresses, coats-jackets, jumpsuit-and-playsuit, suits, footwear, accessories, nightwear, underwear, swim-beach-wear, fancy-dress, sleepsuits-and-bodysuits, bundles, beauty, face-masks, home, tech-accessories, film, art, books-and-magazine, music, party-supplies, sports-equipment-accesories, toys, umbrella. See GET /depop/categories for a machine-readable enumeration with names and subcategories.", "in": "query", "name": "category", "type": "string", "x-example": "tops"}, {"description": "Comma-separated Depop subcategory slug(s), scoped within category. See GET /depop/categories for the full list per category.", "in": "query", "name": "subcategory", "type": "string", "x-example": "tshirts"}, {"description": "Department filter: female, male", "in": "query", "name": "gender", "type": "string", "x-example": "male"}, {"description": "Comma-separated Depop size composite ids (format {size_set_id}.{id}, e.g. \\", "in": "query", "name": "sizes", "type": "string", "x-example": "54.4"}], "path": "/depop/shop/{username}", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "price_min", "type": "number"}, {"in": "query", "name": "price_max", "type": "number"}, {"in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "colours", "type": "string"}, {"in": "query", "name": "on_sale", "type": "boolean"}, {"in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "subcategory", "type": "string"}, {"in": "query", "name": "gender", "type": "string"}, {"in": "query", "name": "sizes", "type": "string"}], "security": ["ApiKeyAuth"]}, "depop-sizes": {"bodyParam": null, "bodyRequired": false, "id": "depop-sizes", "method": "GET", "params": [], "path": "/depop/sizes", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "depop-suggest": {"bodyParam": null, "bodyRequired": false, "id": "depop-suggest", "method": "GET", "params": [{"description": "Partial search query to autocomplete", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "red corte"}], "path": "/depop/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-depop-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function brands(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("depop-brands", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("depop-categories", $params, $responseType);
    }
    public function item(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("depop-item", $params, $responseType);
    }
    public function item_similar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("depop-item-similar", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("depop-search", $params, $responseType);
    }
    public function search_sellers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("depop-search-sellers", $params, $responseType);
    }
    public function search_facets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("depop-search-facets", $params, $responseType);
    }
    public function shop(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("depop-shop", $params, $responseType);
    }
    public function sizes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("depop-sizes", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("depop-suggest", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
