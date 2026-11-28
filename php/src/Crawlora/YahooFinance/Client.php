<?php

declare(strict_types=1);

namespace Crawlora\YahooFinance;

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

    public const PLATFORM = 'yahoo-finance';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 39;
    public const OPERATION_IDS = ["yahoo-finance-calendar", "yahoo-finance-calendars", "yahoo-finance-download", "yahoo-finance-industries", "yahoo-finance-industry", "yahoo-finance-lookup", "yahoo-finance-market-status", "yahoo-finance-market-summary", "yahoo-finance-screener", "yahoo-finance-screener-custom", "yahoo-finance-screeners", "yahoo-finance-search", "yahoo-finance-sector", "yahoo-finance-sectors", "yahoo-finance-ticker-actions", "yahoo-finance-ticker-analysts", "yahoo-finance-ticker-calendar", "yahoo-finance-ticker-capital-gains", "yahoo-finance-ticker-dividends", "yahoo-finance-ticker-earnings", "yahoo-finance-ticker-earnings-dates", "yahoo-finance-ticker-financials", "yahoo-finance-ticker-funds", "yahoo-finance-ticker-history", "yahoo-finance-ticker-history-metadata", "yahoo-finance-ticker-holders", "yahoo-finance-ticker-info", "yahoo-finance-ticker-isin", "yahoo-finance-ticker-news", "yahoo-finance-ticker-options", "yahoo-finance-ticker-options-expiration", "yahoo-finance-ticker-quote", "yahoo-finance-ticker-sec-filings", "yahoo-finance-ticker-shares", "yahoo-finance-ticker-shares-full", "yahoo-finance-ticker-splits", "yahoo-finance-ticker-sustainability", "yahoo-finance-ticker-valuation", "yahoo-finance-trending"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"yahoo-finance-calendar": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-calendar", "method": "GET", "params": [{"description": "Calendar type: earnings, ipo, economic-events, or splits", "enum": ["earnings", "ipo", "economic-events", "splits"], "in": "path", "name": "type", "required": true, "type": "string", "x-example": "earnings"}, {"description": "Start date as YYYY-MM-DD, RFC3339, or Unix seconds", "in": "query", "name": "start", "type": "string"}, {"description": "End date as YYYY-MM-DD, RFC3339, or Unix seconds", "in": "query", "name": "end", "type": "string"}, {"description": "Result count, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Result offset", "in": "query", "name": "offset", "type": "integer"}, {"description": "Earnings-only market cap minimum", "in": "query", "name": "market_cap", "type": "number"}, {"description": "Earnings-only most-active filter, default true", "in": "query", "name": "filter_most_active", "type": "boolean"}], "path": "/yahoo-finance/calendars/{type}", "pathParams": ["type"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start", "type": "string"}, {"in": "query", "name": "end", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "market_cap", "type": "number"}, {"in": "query", "name": "filter_most_active", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-calendars": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-calendars", "method": "GET", "params": [], "path": "/yahoo-finance/calendars", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-download": {"bodyParam": "request", "bodyRequired": true, "id": "yahoo-finance-download", "method": "POST", "params": [{"description": "Batch download request", "in": "body", "name": "request", "required": true, "schema": {"$ref": "#/definitions/yahoofinance.DownloadRequest"}}], "path": "/yahoo-finance/download", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-industries": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-industries", "method": "GET", "params": [], "path": "/yahoo-finance/industries", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-industry": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-industry", "method": "GET", "params": [{"description": "Industry key such as semiconductors", "in": "path", "name": "key", "required": true, "type": "string", "x-example": "semiconductors"}], "path": "/yahoo-finance/industries/{key}", "pathParams": ["key"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-lookup": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-lookup", "method": "GET", "params": [{"description": "Ticker symbol or company name", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "apple"}, {"description": "Instrument type filter", "enum": ["all", "equity", "etf", "mutualfund", "index", "future", "currency", "cryptocurrency"], "in": "query", "name": "type", "type": "string"}, {"description": "Result count", "in": "query", "name": "count", "type": "integer"}, {"description": "Result offset", "in": "query", "name": "start", "type": "integer"}], "path": "/yahoo-finance/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"enum": ["all", "equity", "etf", "mutualfund", "index", "future", "currency", "cryptocurrency"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "start", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-market-status": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-market-status", "method": "GET", "params": [{"description": "Market such as US", "in": "path", "name": "market", "required": true, "type": "string", "x-example": "US"}], "path": "/yahoo-finance/market/{market}/status", "pathParams": ["market"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-market-summary": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-market-summary", "method": "GET", "params": [{"description": "Market such as US", "in": "path", "name": "market", "required": true, "type": "string", "x-example": "US"}], "path": "/yahoo-finance/market/{market}/summary", "pathParams": ["market"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-screener": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-screener", "method": "GET", "params": [{"description": "Predefined screener id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "day_gainers"}, {"description": "Result count", "in": "query", "name": "count", "type": "integer"}, {"description": "Result offset", "in": "query", "name": "offset", "type": "integer"}, {"description": "Sort field for offset/customized runs", "in": "query", "name": "sort_field", "type": "string"}, {"description": "Sort ascending", "in": "query", "name": "sort_asc", "type": "boolean"}], "path": "/yahoo-finance/screener/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "sort_field", "type": "string"}, {"in": "query", "name": "sort_asc", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-screener-custom": {"bodyParam": "request", "bodyRequired": true, "id": "yahoo-finance-screener-custom", "method": "POST", "params": [{"description": "JSON body for a custom screen. The query field is required; quote_type, count, offset, sort_field, and sort_asc are optional.", "in": "body", "name": "request", "required": true, "schema": {"$ref": "#/definitions/yahoofinance.ScreenerRequest"}}], "path": "/yahoo-finance/screener", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-screeners": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-screeners", "method": "GET", "params": [], "path": "/yahoo-finance/screeners", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-search": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-search", "method": "GET", "params": [{"description": "Ticker symbol or company name", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "apple"}, {"description": "Quote result count", "in": "query", "name": "quotes_count", "type": "integer"}, {"description": "News result count", "in": "query", "name": "news_count", "type": "integer"}, {"description": "List result count", "in": "query", "name": "lists_count", "type": "integer"}, {"description": "Include research reports when Yahoo returns them", "in": "query", "name": "include_research", "type": "boolean"}, {"description": "Enable fuzzy matching", "in": "query", "name": "enable_fuzzy_query", "type": "boolean"}], "path": "/yahoo-finance/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "quotes_count", "type": "integer"}, {"in": "query", "name": "news_count", "type": "integer"}, {"in": "query", "name": "lists_count", "type": "integer"}, {"in": "query", "name": "include_research", "type": "boolean"}, {"in": "query", "name": "enable_fuzzy_query", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-sector": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-sector", "method": "GET", "params": [{"description": "Sector key such as technology", "in": "path", "name": "key", "required": true, "type": "string", "x-example": "technology"}], "path": "/yahoo-finance/sectors/{key}", "pathParams": ["key"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-sectors": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-sectors", "method": "GET", "params": [], "path": "/yahoo-finance/sectors", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-actions": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-actions", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/actions", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-analysts": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-analysts", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/analysts", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-calendar": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-calendar", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/calendar", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-capital-gains": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-capital-gains", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as SPY", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "SPY"}], "path": "/yahoo-finance/ticker/{symbol}/capital-gains", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-dividends": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-dividends", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/dividends", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-earnings": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-earnings", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/earnings", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-earnings-dates": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-earnings-dates", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}, {"description": "Result count, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Result offset", "in": "query", "name": "offset", "type": "integer"}], "path": "/yahoo-finance/ticker/{symbol}/earnings-dates", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-financials": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-financials", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}, {"description": "Statement type. Allowed values: income (alias income-statement), balance-sheet (alias balance), cash-flow (alias cashflow)", "enum": ["income", "income-statement", "balance-sheet", "balance", "cash-flow", "cashflow"], "in": "query", "name": "statement", "type": "string"}, {"description": "annual, quarterly, or trailing", "enum": ["annual", "quarterly", "trailing"], "in": "query", "name": "period", "type": "string"}], "path": "/yahoo-finance/ticker/{symbol}/financials", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [{"enum": ["income", "income-statement", "balance-sheet", "balance", "cash-flow", "cashflow"], "in": "query", "name": "statement", "type": "string"}, {"enum": ["annual", "quarterly", "trailing"], "in": "query", "name": "period", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-funds": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-funds", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as SPY", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "SPY"}], "path": "/yahoo-finance/ticker/{symbol}/funds", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-history": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-history", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}, {"description": "Range such as 1d, 1mo, 1y, max", "in": "query", "name": "period", "type": "string"}, {"description": "Unix seconds, RFC3339, or YYYY-MM-DD", "in": "query", "name": "start", "type": "string"}, {"description": "Unix seconds, RFC3339, or YYYY-MM-DD", "in": "query", "name": "end", "type": "string"}, {"description": "Interval such as 1d, 1h, 5m", "in": "query", "name": "interval", "type": "string"}, {"description": "Include pre/post market data", "in": "query", "name": "include_prepost", "type": "boolean"}, {"description": "Include dividends, splits, and capital gains", "in": "query", "name": "include_actions", "type": "boolean"}, {"description": "Adjust OHLC prices with adjusted close", "in": "query", "name": "auto_adjust", "type": "boolean"}, {"description": "Back-adjust OHLC prices while keeping close", "in": "query", "name": "back_adjust", "type": "boolean"}, {"description": "Keep fully empty chart rows", "in": "query", "name": "keepna", "type": "boolean"}, {"description": "Round prices to two decimals", "in": "query", "name": "rounding", "type": "boolean"}], "path": "/yahoo-finance/ticker/{symbol}/history", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "start", "type": "string"}, {"in": "query", "name": "end", "type": "string"}, {"in": "query", "name": "interval", "type": "string"}, {"in": "query", "name": "include_prepost", "type": "boolean"}, {"in": "query", "name": "include_actions", "type": "boolean"}, {"in": "query", "name": "auto_adjust", "type": "boolean"}, {"in": "query", "name": "back_adjust", "type": "boolean"}, {"in": "query", "name": "keepna", "type": "boolean"}, {"in": "query", "name": "rounding", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-history-metadata": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-history-metadata", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/history-metadata", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-holders": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-holders", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/holders", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-info": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-info", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/info", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-isin": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-isin", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/isin", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-news": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-news", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}, {"description": "News result count", "in": "query", "name": "count", "type": "integer"}, {"description": "News tab: news, all, or press_releases", "in": "query", "name": "tab", "type": "string"}], "path": "/yahoo-finance/ticker/{symbol}/news", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "tab", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-options": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-options", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/options", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-options-expiration": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-options-expiration", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}, {"description": "Unix expiration timestamp", "in": "path", "name": "expiration", "required": true, "type": "string", "x-example": "1863475200"}], "path": "/yahoo-finance/ticker/{symbol}/options/{expiration}", "pathParams": ["symbol", "expiration"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-quote": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-quote", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/quote", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-sec-filings": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-sec-filings", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/sec-filings", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-shares": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-shares", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/shares", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-shares-full": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-shares-full", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}, {"description": "Start date as YYYY-MM-DD, RFC3339, or Unix seconds", "in": "query", "name": "start", "type": "string"}, {"description": "End date as YYYY-MM-DD, RFC3339, or Unix seconds", "in": "query", "name": "end", "type": "string"}], "path": "/yahoo-finance/ticker/{symbol}/shares-full", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start", "type": "string"}, {"in": "query", "name": "end", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-splits": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-splits", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/splits", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-sustainability": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-sustainability", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/sustainability", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-valuation": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-valuation", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/valuation", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-trending": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-trending", "method": "GET", "params": [{"description": "Region such as US", "in": "path", "name": "region", "required": true, "type": "string", "x-example": "US"}, {"description": "Symbol count", "in": "query", "name": "count", "type": "integer"}], "path": "/yahoo-finance/trending/{region}", "pathParams": ["region"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "count", "type": "integer"}], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-yahoo-finance-php/0.1.0',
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

    public function calendars(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-calendars", $params, $responseType);
    }
    public function calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-calendar", $params, $responseType);
    }
    public function download(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-download", $params, $responseType);
    }
    public function industries(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-industries", $params, $responseType);
    }
    public function industry(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-industry", $params, $responseType);
    }
    public function lookup(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-lookup", $params, $responseType);
    }
    public function market_status(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-market-status", $params, $responseType);
    }
    public function market_summary(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-market-summary", $params, $responseType);
    }
    public function screener_custom(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-screener-custom", $params, $responseType);
    }
    public function screener(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-screener", $params, $responseType);
    }
    public function screeners(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-screeners", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-search", $params, $responseType);
    }
    public function sectors(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-sectors", $params, $responseType);
    }
    public function sector(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-sector", $params, $responseType);
    }
    public function ticker_actions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-actions", $params, $responseType);
    }
    public function ticker_analysts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-analysts", $params, $responseType);
    }
    public function ticker_calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-calendar", $params, $responseType);
    }
    public function ticker_capital_gains(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-capital-gains", $params, $responseType);
    }
    public function ticker_dividends(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-dividends", $params, $responseType);
    }
    public function ticker_earnings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-earnings", $params, $responseType);
    }
    public function ticker_earnings_dates(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-earnings-dates", $params, $responseType);
    }
    public function ticker_financials(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-financials", $params, $responseType);
    }
    public function ticker_funds(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-funds", $params, $responseType);
    }
    public function ticker_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-history", $params, $responseType);
    }
    public function ticker_history_metadata(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-history-metadata", $params, $responseType);
    }
    public function ticker_holders(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-holders", $params, $responseType);
    }
    public function ticker_info(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-info", $params, $responseType);
    }
    public function ticker_isin(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-isin", $params, $responseType);
    }
    public function ticker_news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-news", $params, $responseType);
    }
    public function ticker_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-options", $params, $responseType);
    }
    public function ticker_options_expiration(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-options-expiration", $params, $responseType);
    }
    public function ticker_quote(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-quote", $params, $responseType);
    }
    public function ticker_sec_filings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-sec-filings", $params, $responseType);
    }
    public function ticker_shares(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-shares", $params, $responseType);
    }
    public function ticker_shares_full(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-shares-full", $params, $responseType);
    }
    public function ticker_splits(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-splits", $params, $responseType);
    }
    public function ticker_sustainability(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-sustainability", $params, $responseType);
    }
    public function ticker_valuation(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-ticker-valuation", $params, $responseType);
    }
    public function trending(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-finance-trending", $params, $responseType);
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
