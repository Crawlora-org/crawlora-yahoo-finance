import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class YahooFinanceClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-yahoo-finance-js/0.1.0" });
    this["calendars"] = (...args) => this.request("yahoo-finance-calendars", ...args);
    this["calendar"] = (...args) => this.request("yahoo-finance-calendar", ...args);
    this["download"] = (...args) => this.request("yahoo-finance-download", ...args);
    this["industries"] = (...args) => this.request("yahoo-finance-industries", ...args);
    this["industry"] = (...args) => this.request("yahoo-finance-industry", ...args);
    this["lookup"] = (...args) => this.request("yahoo-finance-lookup", ...args);
    this["marketStatus"] = (...args) => this.request("yahoo-finance-market-status", ...args);
    this["marketSummary"] = (...args) => this.request("yahoo-finance-market-summary", ...args);
    this["screenerCustom"] = (...args) => this.request("yahoo-finance-screener-custom", ...args);
    this["screener"] = (...args) => this.request("yahoo-finance-screener", ...args);
    this["screeners"] = (...args) => this.request("yahoo-finance-screeners", ...args);
    this["search"] = (...args) => this.request("yahoo-finance-search", ...args);
    this["sectors"] = (...args) => this.request("yahoo-finance-sectors", ...args);
    this["sector"] = (...args) => this.request("yahoo-finance-sector", ...args);
    this["tickerActions"] = (...args) => this.request("yahoo-finance-ticker-actions", ...args);
    this["tickerAnalysts"] = (...args) => this.request("yahoo-finance-ticker-analysts", ...args);
    this["tickerCalendar"] = (...args) => this.request("yahoo-finance-ticker-calendar", ...args);
    this["tickerCapitalGains"] = (...args) => this.request("yahoo-finance-ticker-capital-gains", ...args);
    this["tickerDividends"] = (...args) => this.request("yahoo-finance-ticker-dividends", ...args);
    this["tickerEarnings"] = (...args) => this.request("yahoo-finance-ticker-earnings", ...args);
    this["tickerEarningsDates"] = (...args) => this.request("yahoo-finance-ticker-earnings-dates", ...args);
    this["tickerFinancials"] = (...args) => this.request("yahoo-finance-ticker-financials", ...args);
    this["tickerFunds"] = (...args) => this.request("yahoo-finance-ticker-funds", ...args);
    this["tickerHistory"] = (...args) => this.request("yahoo-finance-ticker-history", ...args);
    this["tickerHistoryMetadata"] = (...args) => this.request("yahoo-finance-ticker-history-metadata", ...args);
    this["tickerHolders"] = (...args) => this.request("yahoo-finance-ticker-holders", ...args);
    this["tickerInfo"] = (...args) => this.request("yahoo-finance-ticker-info", ...args);
    this["tickerIsin"] = (...args) => this.request("yahoo-finance-ticker-isin", ...args);
    this["tickerNews"] = (...args) => this.request("yahoo-finance-ticker-news", ...args);
    this["tickerOptions"] = (...args) => this.request("yahoo-finance-ticker-options", ...args);
    this["tickerOptionsExpiration"] = (...args) => this.request("yahoo-finance-ticker-options-expiration", ...args);
    this["tickerQuote"] = (...args) => this.request("yahoo-finance-ticker-quote", ...args);
    this["tickerSecFilings"] = (...args) => this.request("yahoo-finance-ticker-sec-filings", ...args);
    this["tickerShares"] = (...args) => this.request("yahoo-finance-ticker-shares", ...args);
    this["tickerSharesFull"] = (...args) => this.request("yahoo-finance-ticker-shares-full", ...args);
    this["tickerSplits"] = (...args) => this.request("yahoo-finance-ticker-splits", ...args);
    this["tickerSustainability"] = (...args) => this.request("yahoo-finance-ticker-sustainability", ...args);
    this["tickerValuation"] = (...args) => this.request("yahoo-finance-ticker-valuation", ...args);
    this["trending"] = (...args) => this.request("yahoo-finance-trending", ...args);
  }
}

export { YahooFinanceClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default YahooFinanceClient;
