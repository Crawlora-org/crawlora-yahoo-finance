# Crawlora Yahoo Finance API client for PHP (`crawlora/yahoo-finance`)

This PHP package calls Crawlora's hosted Yahoo Finance API at `https://api.crawlora.net/api/v1`. It exposes 39 endpoints covering quotes, market data, company information, financial statements, calendars, and chart history. It does not call or scrape Yahoo Finance directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-finance-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-finance-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-finance-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-finance-php-pricing)

## Install

```sh
composer require crawlora/yahoo-finance
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-finance-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-finance-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\YahooFinance\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("yahoo-finance-search", ['q' => 'sample']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 39 API operations.

## Supported Yahoo Finance API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-yahoo-finance/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/yahoo-finance/calendars` | `yahoo-finance-calendars` | Yahoo Finance calendar types |
| `GET` | `/yahoo-finance/calendars/{type}` | `yahoo-finance-calendar` | Yahoo Finance calendar results |
| `POST` | `/yahoo-finance/download` | `yahoo-finance-download` | Yahoo Finance batch historical prices |
| `GET` | `/yahoo-finance/industries` | `yahoo-finance-industries` | Yahoo Finance industries |
| `GET` | `/yahoo-finance/industries/{key}` | `yahoo-finance-industry` | Yahoo Finance industry detail |
| `GET` | `/yahoo-finance/lookup` | `yahoo-finance-lookup` | Yahoo Finance lookup |
| `GET` | `/yahoo-finance/market/{market}/status` | `yahoo-finance-market-status` | Yahoo Finance market status |
| `GET` | `/yahoo-finance/market/{market}/summary` | `yahoo-finance-market-summary` | Yahoo Finance market summary |
| `POST` | `/yahoo-finance/screener` | `yahoo-finance-screener-custom` | Yahoo Finance custom screener |
| `GET` | `/yahoo-finance/screener/{id}` | `yahoo-finance-screener` | Yahoo Finance predefined screener results |
| `GET` | `/yahoo-finance/screeners` | `yahoo-finance-screeners` | Yahoo Finance predefined screeners |
| `GET` | `/yahoo-finance/search` | `yahoo-finance-search` | Yahoo Finance search |
| `GET` | `/yahoo-finance/sectors` | `yahoo-finance-sectors` | Yahoo Finance sectors |
| `GET` | `/yahoo-finance/sectors/{key}` | `yahoo-finance-sector` | Yahoo Finance sector detail |
| `GET` | `/yahoo-finance/ticker/{symbol}/actions` | `yahoo-finance-ticker-actions` | Yahoo Finance corporate actions |
| `GET` | `/yahoo-finance/ticker/{symbol}/analysts` | `yahoo-finance-ticker-analysts` | Yahoo Finance analyst data |
| `GET` | `/yahoo-finance/ticker/{symbol}/calendar` | `yahoo-finance-ticker-calendar` | Yahoo Finance calendar |
| `GET` | `/yahoo-finance/ticker/{symbol}/capital-gains` | `yahoo-finance-ticker-capital-gains` | Yahoo Finance capital gains |
| `GET` | `/yahoo-finance/ticker/{symbol}/dividends` | `yahoo-finance-ticker-dividends` | Yahoo Finance dividends |
| `GET` | `/yahoo-finance/ticker/{symbol}/earnings` | `yahoo-finance-ticker-earnings` | Yahoo Finance earnings |
| `GET` | `/yahoo-finance/ticker/{symbol}/earnings-dates` | `yahoo-finance-ticker-earnings-dates` | Yahoo Finance earnings dates |
| `GET` | `/yahoo-finance/ticker/{symbol}/financials` | `yahoo-finance-ticker-financials` | Yahoo Finance financial statements |
| `GET` | `/yahoo-finance/ticker/{symbol}/funds` | `yahoo-finance-ticker-funds` | Yahoo Finance fund data |
| `GET` | `/yahoo-finance/ticker/{symbol}/history` | `yahoo-finance-ticker-history` | Yahoo Finance historical prices |
| `GET` | `/yahoo-finance/ticker/{symbol}/history-metadata` | `yahoo-finance-ticker-history-metadata` | Yahoo Finance history metadata |
| `GET` | `/yahoo-finance/ticker/{symbol}/holders` | `yahoo-finance-ticker-holders` | Yahoo Finance holders |
| `GET` | `/yahoo-finance/ticker/{symbol}/info` | `yahoo-finance-ticker-info` | Yahoo Finance ticker info |
| `GET` | `/yahoo-finance/ticker/{symbol}/isin` | `yahoo-finance-ticker-isin` | Yahoo Finance ticker ISIN |
| `GET` | `/yahoo-finance/ticker/{symbol}/news` | `yahoo-finance-ticker-news` | Yahoo Finance ticker news |
| `GET` | `/yahoo-finance/ticker/{symbol}/options` | `yahoo-finance-ticker-options` | Yahoo Finance options chain |
| `GET` | `/yahoo-finance/ticker/{symbol}/options/{expiration}` | `yahoo-finance-ticker-options-expiration` | Yahoo Finance options chain by expiration |
| `GET` | `/yahoo-finance/ticker/{symbol}/quote` | `yahoo-finance-ticker-quote` | Yahoo Finance ticker quote |
| `GET` | `/yahoo-finance/ticker/{symbol}/sec-filings` | `yahoo-finance-ticker-sec-filings` | Yahoo Finance SEC filings |
| `GET` | `/yahoo-finance/ticker/{symbol}/shares` | `yahoo-finance-ticker-shares` | Yahoo Finance share counts |
| `GET` | `/yahoo-finance/ticker/{symbol}/shares-full` | `yahoo-finance-ticker-shares-full` | Yahoo Finance historical share counts |
| `GET` | `/yahoo-finance/ticker/{symbol}/splits` | `yahoo-finance-ticker-splits` | Yahoo Finance splits |
| `GET` | `/yahoo-finance/ticker/{symbol}/sustainability` | `yahoo-finance-ticker-sustainability` | Yahoo Finance sustainability |
| `GET` | `/yahoo-finance/ticker/{symbol}/valuation` | `yahoo-finance-ticker-valuation` | Yahoo Finance valuation measures |
| `GET` | `/yahoo-finance/trending/{region}` | `yahoo-finance-trending` | Yahoo Finance trending symbols |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-finance-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-finance-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-yahoo-finance). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-yahoo-finance/blob/main/docs/usage.md).
