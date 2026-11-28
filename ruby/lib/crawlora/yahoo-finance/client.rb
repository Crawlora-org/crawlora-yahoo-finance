require "json"
require "net/http"
require "uri"

module Crawlora
  module YahooFinance
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"yahoo-finance-calendar": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-calendar", "method": "GET", "params": [{"description": "Calendar type: earnings, ipo, economic-events, or splits", "enum": ["earnings", "ipo", "economic-events", "splits"], "in": "path", "name": "type", "required": true, "type": "string", "x-example": "earnings"}, {"description": "Start date as YYYY-MM-DD, RFC3339, or Unix seconds", "in": "query", "name": "start", "type": "string"}, {"description": "End date as YYYY-MM-DD, RFC3339, or Unix seconds", "in": "query", "name": "end", "type": "string"}, {"description": "Result count, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Result offset", "in": "query", "name": "offset", "type": "integer"}, {"description": "Earnings-only market cap minimum", "in": "query", "name": "market_cap", "type": "number"}, {"description": "Earnings-only most-active filter, default true", "in": "query", "name": "filter_most_active", "type": "boolean"}], "path": "/yahoo-finance/calendars/{type}", "pathParams": ["type"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start", "type": "string"}, {"in": "query", "name": "end", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "market_cap", "type": "number"}, {"in": "query", "name": "filter_most_active", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-calendars": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-calendars", "method": "GET", "params": [], "path": "/yahoo-finance/calendars", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-download": {"bodyParam": "request", "bodyRequired": true, "id": "yahoo-finance-download", "method": "POST", "params": [{"description": "Batch download request", "in": "body", "name": "request", "required": true, "schema": {"$ref": "#/definitions/yahoofinance.DownloadRequest"}}], "path": "/yahoo-finance/download", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-industries": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-industries", "method": "GET", "params": [], "path": "/yahoo-finance/industries", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-industry": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-industry", "method": "GET", "params": [{"description": "Industry key such as semiconductors", "in": "path", "name": "key", "required": true, "type": "string", "x-example": "semiconductors"}], "path": "/yahoo-finance/industries/{key}", "pathParams": ["key"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-lookup": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-lookup", "method": "GET", "params": [{"description": "Ticker symbol or company name", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "apple"}, {"description": "Instrument type filter", "enum": ["all", "equity", "etf", "mutualfund", "index", "future", "currency", "cryptocurrency"], "in": "query", "name": "type", "type": "string"}, {"description": "Result count", "in": "query", "name": "count", "type": "integer"}, {"description": "Result offset", "in": "query", "name": "start", "type": "integer"}], "path": "/yahoo-finance/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"enum": ["all", "equity", "etf", "mutualfund", "index", "future", "currency", "cryptocurrency"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "start", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-market-status": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-market-status", "method": "GET", "params": [{"description": "Market such as US", "in": "path", "name": "market", "required": true, "type": "string", "x-example": "US"}], "path": "/yahoo-finance/market/{market}/status", "pathParams": ["market"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-market-summary": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-market-summary", "method": "GET", "params": [{"description": "Market such as US", "in": "path", "name": "market", "required": true, "type": "string", "x-example": "US"}], "path": "/yahoo-finance/market/{market}/summary", "pathParams": ["market"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-screener": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-screener", "method": "GET", "params": [{"description": "Predefined screener id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "day_gainers"}, {"description": "Result count", "in": "query", "name": "count", "type": "integer"}, {"description": "Result offset", "in": "query", "name": "offset", "type": "integer"}, {"description": "Sort field for offset/customized runs", "in": "query", "name": "sort_field", "type": "string"}, {"description": "Sort ascending", "in": "query", "name": "sort_asc", "type": "boolean"}], "path": "/yahoo-finance/screener/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "sort_field", "type": "string"}, {"in": "query", "name": "sort_asc", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-screener-custom": {"bodyParam": "request", "bodyRequired": true, "id": "yahoo-finance-screener-custom", "method": "POST", "params": [{"description": "JSON body for a custom screen. The query field is required; quote_type, count, offset, sort_field, and sort_asc are optional.", "in": "body", "name": "request", "required": true, "schema": {"$ref": "#/definitions/yahoofinance.ScreenerRequest"}}], "path": "/yahoo-finance/screener", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-screeners": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-screeners", "method": "GET", "params": [], "path": "/yahoo-finance/screeners", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-search": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-search", "method": "GET", "params": [{"description": "Ticker symbol or company name", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "apple"}, {"description": "Quote result count", "in": "query", "name": "quotes_count", "type": "integer"}, {"description": "News result count", "in": "query", "name": "news_count", "type": "integer"}, {"description": "List result count", "in": "query", "name": "lists_count", "type": "integer"}, {"description": "Include research reports when Yahoo returns them", "in": "query", "name": "include_research", "type": "boolean"}, {"description": "Enable fuzzy matching", "in": "query", "name": "enable_fuzzy_query", "type": "boolean"}], "path": "/yahoo-finance/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "quotes_count", "type": "integer"}, {"in": "query", "name": "news_count", "type": "integer"}, {"in": "query", "name": "lists_count", "type": "integer"}, {"in": "query", "name": "include_research", "type": "boolean"}, {"in": "query", "name": "enable_fuzzy_query", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-sector": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-sector", "method": "GET", "params": [{"description": "Sector key such as technology", "in": "path", "name": "key", "required": true, "type": "string", "x-example": "technology"}], "path": "/yahoo-finance/sectors/{key}", "pathParams": ["key"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-sectors": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-sectors", "method": "GET", "params": [], "path": "/yahoo-finance/sectors", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-actions": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-actions", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/actions", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-analysts": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-analysts", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/analysts", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-calendar": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-calendar", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/calendar", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-capital-gains": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-capital-gains", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as SPY", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "SPY"}], "path": "/yahoo-finance/ticker/{symbol}/capital-gains", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-dividends": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-dividends", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/dividends", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-earnings": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-earnings", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/earnings", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-earnings-dates": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-earnings-dates", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}, {"description": "Result count, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Result offset", "in": "query", "name": "offset", "type": "integer"}], "path": "/yahoo-finance/ticker/{symbol}/earnings-dates", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-financials": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-financials", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}, {"description": "Statement type. Allowed values: income (alias income-statement), balance-sheet (alias balance), cash-flow (alias cashflow)", "enum": ["income", "income-statement", "balance-sheet", "balance", "cash-flow", "cashflow"], "in": "query", "name": "statement", "type": "string"}, {"description": "annual, quarterly, or trailing", "enum": ["annual", "quarterly", "trailing"], "in": "query", "name": "period", "type": "string"}], "path": "/yahoo-finance/ticker/{symbol}/financials", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [{"enum": ["income", "income-statement", "balance-sheet", "balance", "cash-flow", "cashflow"], "in": "query", "name": "statement", "type": "string"}, {"enum": ["annual", "quarterly", "trailing"], "in": "query", "name": "period", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-funds": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-funds", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as SPY", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "SPY"}], "path": "/yahoo-finance/ticker/{symbol}/funds", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-history": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-history", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}, {"description": "Range such as 1d, 1mo, 1y, max", "in": "query", "name": "period", "type": "string"}, {"description": "Unix seconds, RFC3339, or YYYY-MM-DD", "in": "query", "name": "start", "type": "string"}, {"description": "Unix seconds, RFC3339, or YYYY-MM-DD", "in": "query", "name": "end", "type": "string"}, {"description": "Interval such as 1d, 1h, 5m", "in": "query", "name": "interval", "type": "string"}, {"description": "Include pre/post market data", "in": "query", "name": "include_prepost", "type": "boolean"}, {"description": "Include dividends, splits, and capital gains", "in": "query", "name": "include_actions", "type": "boolean"}, {"description": "Adjust OHLC prices with adjusted close", "in": "query", "name": "auto_adjust", "type": "boolean"}, {"description": "Back-adjust OHLC prices while keeping close", "in": "query", "name": "back_adjust", "type": "boolean"}, {"description": "Keep fully empty chart rows", "in": "query", "name": "keepna", "type": "boolean"}, {"description": "Round prices to two decimals", "in": "query", "name": "rounding", "type": "boolean"}], "path": "/yahoo-finance/ticker/{symbol}/history", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "start", "type": "string"}, {"in": "query", "name": "end", "type": "string"}, {"in": "query", "name": "interval", "type": "string"}, {"in": "query", "name": "include_prepost", "type": "boolean"}, {"in": "query", "name": "include_actions", "type": "boolean"}, {"in": "query", "name": "auto_adjust", "type": "boolean"}, {"in": "query", "name": "back_adjust", "type": "boolean"}, {"in": "query", "name": "keepna", "type": "boolean"}, {"in": "query", "name": "rounding", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-history-metadata": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-history-metadata", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/history-metadata", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-holders": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-holders", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/holders", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-info": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-info", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/info", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-isin": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-isin", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/isin", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-news": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-news", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}, {"description": "News result count", "in": "query", "name": "count", "type": "integer"}, {"description": "News tab: news, all, or press_releases", "in": "query", "name": "tab", "type": "string"}], "path": "/yahoo-finance/ticker/{symbol}/news", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "count", "type": "integer"}, {"in": "query", "name": "tab", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-options": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-options", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/options", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-options-expiration": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-options-expiration", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}, {"description": "Unix expiration timestamp", "in": "path", "name": "expiration", "required": true, "type": "string", "x-example": "1863475200"}], "path": "/yahoo-finance/ticker/{symbol}/options/{expiration}", "pathParams": ["symbol", "expiration"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-quote": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-quote", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/quote", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-sec-filings": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-sec-filings", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/sec-filings", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-shares": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-shares", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/shares", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-shares-full": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-shares-full", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}, {"description": "Start date as YYYY-MM-DD, RFC3339, or Unix seconds", "in": "query", "name": "start", "type": "string"}, {"description": "End date as YYYY-MM-DD, RFC3339, or Unix seconds", "in": "query", "name": "end", "type": "string"}], "path": "/yahoo-finance/ticker/{symbol}/shares-full", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start", "type": "string"}, {"in": "query", "name": "end", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-splits": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-splits", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/splits", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-sustainability": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-sustainability", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/sustainability", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-ticker-valuation": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-ticker-valuation", "method": "GET", "params": [{"description": "Yahoo Finance symbol such as AAPL", "in": "path", "name": "symbol", "required": true, "type": "string", "x-example": "AAPL"}], "path": "/yahoo-finance/ticker/{symbol}/valuation", "pathParams": ["symbol"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-finance-trending": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-finance-trending", "method": "GET", "params": [{"description": "Region such as US", "in": "path", "name": "region", "required": true, "type": "string", "x-example": "US"}, {"description": "Symbol count", "in": "query", "name": "count", "type": "integer"}], "path": "/yahoo-finance/trending/{region}", "pathParams": ["region"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "count", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["yahoo-finance-calendar", "yahoo-finance-calendars", "yahoo-finance-download", "yahoo-finance-industries", "yahoo-finance-industry", "yahoo-finance-lookup", "yahoo-finance-market-status", "yahoo-finance-market-summary", "yahoo-finance-screener", "yahoo-finance-screener-custom", "yahoo-finance-screeners", "yahoo-finance-search", "yahoo-finance-sector", "yahoo-finance-sectors", "yahoo-finance-ticker-actions", "yahoo-finance-ticker-analysts", "yahoo-finance-ticker-calendar", "yahoo-finance-ticker-capital-gains", "yahoo-finance-ticker-dividends", "yahoo-finance-ticker-earnings", "yahoo-finance-ticker-earnings-dates", "yahoo-finance-ticker-financials", "yahoo-finance-ticker-funds", "yahoo-finance-ticker-history", "yahoo-finance-ticker-history-metadata", "yahoo-finance-ticker-holders", "yahoo-finance-ticker-info", "yahoo-finance-ticker-isin", "yahoo-finance-ticker-news", "yahoo-finance-ticker-options", "yahoo-finance-ticker-options-expiration", "yahoo-finance-ticker-quote", "yahoo-finance-ticker-sec-filings", "yahoo-finance-ticker-shares", "yahoo-finance-ticker-shares-full", "yahoo-finance-ticker-splits", "yahoo-finance-ticker-sustainability", "yahoo-finance-ticker-valuation", "yahoo-finance-trending"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-yahoo-finance-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('calendars') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-calendars', params, response_type: response_type)
      end
      define_method('calendar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-calendar', params, response_type: response_type)
      end
      define_method('download') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-download', params, response_type: response_type)
      end
      define_method('industries') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-industries', params, response_type: response_type)
      end
      define_method('industry') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-industry', params, response_type: response_type)
      end
      define_method('lookup') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-lookup', params, response_type: response_type)
      end
      define_method('market_status') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-market-status', params, response_type: response_type)
      end
      define_method('market_summary') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-market-summary', params, response_type: response_type)
      end
      define_method('screener_custom') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-screener-custom', params, response_type: response_type)
      end
      define_method('screener') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-screener', params, response_type: response_type)
      end
      define_method('screeners') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-screeners', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-search', params, response_type: response_type)
      end
      define_method('sectors') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-sectors', params, response_type: response_type)
      end
      define_method('sector') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-sector', params, response_type: response_type)
      end
      define_method('ticker_actions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-actions', params, response_type: response_type)
      end
      define_method('ticker_analysts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-analysts', params, response_type: response_type)
      end
      define_method('ticker_calendar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-calendar', params, response_type: response_type)
      end
      define_method('ticker_capital_gains') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-capital-gains', params, response_type: response_type)
      end
      define_method('ticker_dividends') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-dividends', params, response_type: response_type)
      end
      define_method('ticker_earnings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-earnings', params, response_type: response_type)
      end
      define_method('ticker_earnings_dates') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-earnings-dates', params, response_type: response_type)
      end
      define_method('ticker_financials') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-financials', params, response_type: response_type)
      end
      define_method('ticker_funds') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-funds', params, response_type: response_type)
      end
      define_method('ticker_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-history', params, response_type: response_type)
      end
      define_method('ticker_history_metadata') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-history-metadata', params, response_type: response_type)
      end
      define_method('ticker_holders') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-holders', params, response_type: response_type)
      end
      define_method('ticker_info') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-info', params, response_type: response_type)
      end
      define_method('ticker_isin') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-isin', params, response_type: response_type)
      end
      define_method('ticker_news') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-news', params, response_type: response_type)
      end
      define_method('ticker_options') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-options', params, response_type: response_type)
      end
      define_method('ticker_options_expiration') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-options-expiration', params, response_type: response_type)
      end
      define_method('ticker_quote') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-quote', params, response_type: response_type)
      end
      define_method('ticker_sec_filings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-sec-filings', params, response_type: response_type)
      end
      define_method('ticker_shares') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-shares', params, response_type: response_type)
      end
      define_method('ticker_shares_full') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-shares-full', params, response_type: response_type)
      end
      define_method('ticker_splits') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-splits', params, response_type: response_type)
      end
      define_method('ticker_sustainability') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-sustainability', params, response_type: response_type)
      end
      define_method('ticker_valuation') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-ticker-valuation', params, response_type: response_type)
      end
      define_method('trending') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-finance-trending', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
