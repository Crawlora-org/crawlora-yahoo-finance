# Yahoo Finance API endpoint reference and client usage

This reference lists all 39 public Yahoo Finance API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/yahoo-finance`, `crawlora-yahoo-finance`, and `crawlora-yahoo-finance` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Yahoo Finance locally; Crawlora is independent from and not endorsed by Yahoo Finance or its owners.

The package tracks the public API contract revision `sha256:15b94b9359a7632ce31b3ba0696470955b24473b6cc6365dda108fcbb1829d03` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `yahoo-finance`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `calendar` | `calendar` | `yahoo_finance.calendar` | `GET /yahoo-finance/calendars/{type}` | `type` (path, required; values: `earnings`, `ipo`, `economic-events`, `splits`), `start` (query, optional), `end` (query, optional), `limit` (query, optional), `offset` (query, optional), `market_cap` (query, optional), `filter_most_active` (query, optional) | Yahoo Finance calendar results |
| `calendars` | `calendars` | `yahoo_finance.calendars` | `GET /yahoo-finance/calendars` | — | Yahoo Finance calendar types |
| `download` | `download` | `yahoo_finance.download` | `POST /yahoo-finance/download` | `request` (body, required) | Yahoo Finance batch historical prices |
| `industries` | `industries` | `yahoo_finance.industries` | `GET /yahoo-finance/industries` | — | Yahoo Finance industries |
| `industry` | `industry` | `yahoo_finance.industry` | `GET /yahoo-finance/industries/{key}` | `key` (path, required) | Yahoo Finance industry detail |
| `lookup` | `lookup` | `yahoo_finance.lookup` | `GET /yahoo-finance/lookup` | `query` (query, required), `type` (query, optional; values: `all`, `equity`, `etf`, `mutualfund`, `index`, `future`, `currency`, `cryptocurrency`), `count` (query, optional), `start` (query, optional) | Yahoo Finance lookup |
| `marketStatus` | `market_status` | `yahoo_finance.market_status` | `GET /yahoo-finance/market/{market}/status` | `market` (path, required) | Yahoo Finance market status |
| `marketSummary` | `market_summary` | `yahoo_finance.market_summary` | `GET /yahoo-finance/market/{market}/summary` | `market` (path, required) | Yahoo Finance market summary |
| `screener` | `screener` | `yahoo_finance.screener` | `GET /yahoo-finance/screener/{id}` | `id` (path, required), `count` (query, optional), `offset` (query, optional), `sort_field` (query, optional), `sort_asc` (query, optional) | Yahoo Finance predefined screener results |
| `screenerCustom` | `screener_custom` | `yahoo_finance.screener_custom` | `POST /yahoo-finance/screener` | `request` (body, required) | Yahoo Finance custom screener |
| `screeners` | `screeners` | `yahoo_finance.screeners` | `GET /yahoo-finance/screeners` | — | Yahoo Finance predefined screeners |
| `search` | `search` | `yahoo_finance.search` | `GET /yahoo-finance/search` | `q` (query, required), `quotes_count` (query, optional), `news_count` (query, optional), `lists_count` (query, optional), `include_research` (query, optional), `enable_fuzzy_query` (query, optional) | Yahoo Finance search |
| `sector` | `sector` | `yahoo_finance.sector` | `GET /yahoo-finance/sectors/{key}` | `key` (path, required) | Yahoo Finance sector detail |
| `sectors` | `sectors` | `yahoo_finance.sectors` | `GET /yahoo-finance/sectors` | — | Yahoo Finance sectors |
| `tickerActions` | `ticker_actions` | `yahoo_finance.ticker_actions` | `GET /yahoo-finance/ticker/{symbol}/actions` | `symbol` (path, required) | Yahoo Finance corporate actions |
| `tickerAnalysts` | `ticker_analysts` | `yahoo_finance.ticker_analysts` | `GET /yahoo-finance/ticker/{symbol}/analysts` | `symbol` (path, required) | Yahoo Finance analyst data |
| `tickerCalendar` | `ticker_calendar` | `yahoo_finance.ticker_calendar` | `GET /yahoo-finance/ticker/{symbol}/calendar` | `symbol` (path, required) | Yahoo Finance calendar |
| `tickerCapitalGains` | `ticker_capital_gains` | `yahoo_finance.ticker_capital_gains` | `GET /yahoo-finance/ticker/{symbol}/capital-gains` | `symbol` (path, required) | Yahoo Finance capital gains |
| `tickerDividends` | `ticker_dividends` | `yahoo_finance.ticker_dividends` | `GET /yahoo-finance/ticker/{symbol}/dividends` | `symbol` (path, required) | Yahoo Finance dividends |
| `tickerEarnings` | `ticker_earnings` | `yahoo_finance.ticker_earnings` | `GET /yahoo-finance/ticker/{symbol}/earnings` | `symbol` (path, required) | Yahoo Finance earnings |
| `tickerEarningsDates` | `ticker_earnings_dates` | `yahoo_finance.ticker_earnings_dates` | `GET /yahoo-finance/ticker/{symbol}/earnings-dates` | `symbol` (path, required), `limit` (query, optional), `offset` (query, optional) | Yahoo Finance earnings dates |
| `tickerFinancials` | `ticker_financials` | `yahoo_finance.ticker_financials` | `GET /yahoo-finance/ticker/{symbol}/financials` | `symbol` (path, required), `statement` (query, optional; values: `income`, `income-statement`, `balance-sheet`, `balance`, `cash-flow`, `cashflow`), `period` (query, optional; values: `annual`, `quarterly`, `trailing`) | Yahoo Finance financial statements |
| `tickerFunds` | `ticker_funds` | `yahoo_finance.ticker_funds` | `GET /yahoo-finance/ticker/{symbol}/funds` | `symbol` (path, required) | Yahoo Finance fund data |
| `tickerHistory` | `ticker_history` | `yahoo_finance.ticker_history` | `GET /yahoo-finance/ticker/{symbol}/history` | `symbol` (path, required), `period` (query, optional), `start` (query, optional), `end` (query, optional), `interval` (query, optional), `include_prepost` (query, optional), `include_actions` (query, optional), `auto_adjust` (query, optional), `back_adjust` (query, optional), `keepna` (query, optional), `rounding` (query, optional) | Yahoo Finance historical prices |
| `tickerHistoryMetadata` | `ticker_history_metadata` | `yahoo_finance.ticker_history_metadata` | `GET /yahoo-finance/ticker/{symbol}/history-metadata` | `symbol` (path, required) | Yahoo Finance history metadata |
| `tickerHolders` | `ticker_holders` | `yahoo_finance.ticker_holders` | `GET /yahoo-finance/ticker/{symbol}/holders` | `symbol` (path, required) | Yahoo Finance holders |
| `tickerInfo` | `ticker_info` | `yahoo_finance.ticker_info` | `GET /yahoo-finance/ticker/{symbol}/info` | `symbol` (path, required) | Yahoo Finance ticker info |
| `tickerIsin` | `ticker_isin` | `yahoo_finance.ticker_isin` | `GET /yahoo-finance/ticker/{symbol}/isin` | `symbol` (path, required) | Yahoo Finance ticker ISIN |
| `tickerNews` | `ticker_news` | `yahoo_finance.ticker_news` | `GET /yahoo-finance/ticker/{symbol}/news` | `symbol` (path, required), `count` (query, optional), `tab` (query, optional) | Yahoo Finance ticker news |
| `tickerOptions` | `ticker_options` | `yahoo_finance.ticker_options` | `GET /yahoo-finance/ticker/{symbol}/options` | `symbol` (path, required) | Yahoo Finance options chain |
| `tickerOptionsExpiration` | `ticker_options_expiration` | `yahoo_finance.ticker_options_expiration` | `GET /yahoo-finance/ticker/{symbol}/options/{expiration}` | `symbol` (path, required), `expiration` (path, required) | Yahoo Finance options chain by expiration |
| `tickerQuote` | `ticker_quote` | `yahoo_finance.ticker_quote` | `GET /yahoo-finance/ticker/{symbol}/quote` | `symbol` (path, required) | Yahoo Finance ticker quote |
| `tickerSecFilings` | `ticker_sec_filings` | `yahoo_finance.ticker_sec_filings` | `GET /yahoo-finance/ticker/{symbol}/sec-filings` | `symbol` (path, required) | Yahoo Finance SEC filings |
| `tickerShares` | `ticker_shares` | `yahoo_finance.ticker_shares` | `GET /yahoo-finance/ticker/{symbol}/shares` | `symbol` (path, required) | Yahoo Finance share counts |
| `tickerSharesFull` | `ticker_shares_full` | `yahoo_finance.ticker_shares_full` | `GET /yahoo-finance/ticker/{symbol}/shares-full` | `symbol` (path, required), `start` (query, optional), `end` (query, optional) | Yahoo Finance historical share counts |
| `tickerSplits` | `ticker_splits` | `yahoo_finance.ticker_splits` | `GET /yahoo-finance/ticker/{symbol}/splits` | `symbol` (path, required) | Yahoo Finance splits |
| `tickerSustainability` | `ticker_sustainability` | `yahoo_finance.ticker_sustainability` | `GET /yahoo-finance/ticker/{symbol}/sustainability` | `symbol` (path, required) | Yahoo Finance sustainability |
| `tickerValuation` | `ticker_valuation` | `yahoo_finance.ticker_valuation` | `GET /yahoo-finance/ticker/{symbol}/valuation` | `symbol` (path, required) | Yahoo Finance valuation measures |
| `trending` | `trending` | `yahoo_finance.trending` | `GET /yahoo-finance/trending/{region}` | `region` (path, required), `count` (query, optional) | Yahoo Finance trending symbols |

## Client forms

- JavaScript: import `YahooFinanceClient` (also exported as `Client`) from `@crawlora-org/yahoo-finance`; use `new YahooFinanceClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `YahooFinanceClient` (also exported as `Client`) from `crawlora_yahoo_finance`; use `with YahooFinanceClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncYahooFinanceClient`, used with `async with` and `await`.
- Rust: add `crawlora-yahoo-finance` with Cargo; import `Client` and the generated operation parameter struct, then call `client.yahoo-finance.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-yahoo-finance/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
