import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class YahooFinanceClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  calendars(params?: OperationParamsMap["yahoo-finance-calendars"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  calendar(params: OperationParamsMap["yahoo-finance-calendar"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  download(params: OperationParamsMap["yahoo-finance-download"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  industries(params?: OperationParamsMap["yahoo-finance-industries"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  industry(params: OperationParamsMap["yahoo-finance-industry"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  lookup(params: OperationParamsMap["yahoo-finance-lookup"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketStatus(params: OperationParamsMap["yahoo-finance-market-status"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketSummary(params: OperationParamsMap["yahoo-finance-market-summary"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  screenerCustom(params: OperationParamsMap["yahoo-finance-screener-custom"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  screener(params: OperationParamsMap["yahoo-finance-screener"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  screeners(params?: OperationParamsMap["yahoo-finance-screeners"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["yahoo-finance-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sectors(params?: OperationParamsMap["yahoo-finance-sectors"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sector(params: OperationParamsMap["yahoo-finance-sector"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerActions(params: OperationParamsMap["yahoo-finance-ticker-actions"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerAnalysts(params: OperationParamsMap["yahoo-finance-ticker-analysts"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerCalendar(params: OperationParamsMap["yahoo-finance-ticker-calendar"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerCapitalGains(params: OperationParamsMap["yahoo-finance-ticker-capital-gains"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerDividends(params: OperationParamsMap["yahoo-finance-ticker-dividends"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerEarnings(params: OperationParamsMap["yahoo-finance-ticker-earnings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerEarningsDates(params: OperationParamsMap["yahoo-finance-ticker-earnings-dates"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerFinancials(params: OperationParamsMap["yahoo-finance-ticker-financials"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerFunds(params: OperationParamsMap["yahoo-finance-ticker-funds"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerHistory(params: OperationParamsMap["yahoo-finance-ticker-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerHistoryMetadata(params: OperationParamsMap["yahoo-finance-ticker-history-metadata"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerHolders(params: OperationParamsMap["yahoo-finance-ticker-holders"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerInfo(params: OperationParamsMap["yahoo-finance-ticker-info"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerIsin(params: OperationParamsMap["yahoo-finance-ticker-isin"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerNews(params: OperationParamsMap["yahoo-finance-ticker-news"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerOptions(params: OperationParamsMap["yahoo-finance-ticker-options"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerOptionsExpiration(params: OperationParamsMap["yahoo-finance-ticker-options-expiration"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerQuote(params: OperationParamsMap["yahoo-finance-ticker-quote"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerSecFilings(params: OperationParamsMap["yahoo-finance-ticker-sec-filings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerShares(params: OperationParamsMap["yahoo-finance-ticker-shares"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerSharesFull(params: OperationParamsMap["yahoo-finance-ticker-shares-full"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerSplits(params: OperationParamsMap["yahoo-finance-ticker-splits"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerSustainability(params: OperationParamsMap["yahoo-finance-ticker-sustainability"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tickerValuation(params: OperationParamsMap["yahoo-finance-ticker-valuation"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  trending(params: OperationParamsMap["yahoo-finance-trending"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  calendars(params?: OperationParamsMap["yahoo-finance-calendars"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  calendar(params: OperationParamsMap["yahoo-finance-calendar"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  download(params: OperationParamsMap["yahoo-finance-download"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  industries(params?: OperationParamsMap["yahoo-finance-industries"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  industry(params: OperationParamsMap["yahoo-finance-industry"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  lookup(params: OperationParamsMap["yahoo-finance-lookup"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketStatus(params: OperationParamsMap["yahoo-finance-market-status"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketSummary(params: OperationParamsMap["yahoo-finance-market-summary"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  screenerCustom(params: OperationParamsMap["yahoo-finance-screener-custom"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  screener(params: OperationParamsMap["yahoo-finance-screener"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  screeners(params?: OperationParamsMap["yahoo-finance-screeners"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["yahoo-finance-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sectors(params?: OperationParamsMap["yahoo-finance-sectors"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sector(params: OperationParamsMap["yahoo-finance-sector"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerActions(params: OperationParamsMap["yahoo-finance-ticker-actions"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerAnalysts(params: OperationParamsMap["yahoo-finance-ticker-analysts"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerCalendar(params: OperationParamsMap["yahoo-finance-ticker-calendar"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerCapitalGains(params: OperationParamsMap["yahoo-finance-ticker-capital-gains"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerDividends(params: OperationParamsMap["yahoo-finance-ticker-dividends"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerEarnings(params: OperationParamsMap["yahoo-finance-ticker-earnings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerEarningsDates(params: OperationParamsMap["yahoo-finance-ticker-earnings-dates"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerFinancials(params: OperationParamsMap["yahoo-finance-ticker-financials"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerFunds(params: OperationParamsMap["yahoo-finance-ticker-funds"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerHistory(params: OperationParamsMap["yahoo-finance-ticker-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerHistoryMetadata(params: OperationParamsMap["yahoo-finance-ticker-history-metadata"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerHolders(params: OperationParamsMap["yahoo-finance-ticker-holders"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerInfo(params: OperationParamsMap["yahoo-finance-ticker-info"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerIsin(params: OperationParamsMap["yahoo-finance-ticker-isin"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerNews(params: OperationParamsMap["yahoo-finance-ticker-news"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerOptions(params: OperationParamsMap["yahoo-finance-ticker-options"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerOptionsExpiration(params: OperationParamsMap["yahoo-finance-ticker-options-expiration"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerQuote(params: OperationParamsMap["yahoo-finance-ticker-quote"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerSecFilings(params: OperationParamsMap["yahoo-finance-ticker-sec-filings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerShares(params: OperationParamsMap["yahoo-finance-ticker-shares"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerSharesFull(params: OperationParamsMap["yahoo-finance-ticker-shares-full"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerSplits(params: OperationParamsMap["yahoo-finance-ticker-splits"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerSustainability(params: OperationParamsMap["yahoo-finance-ticker-sustainability"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tickerValuation(params: OperationParamsMap["yahoo-finance-ticker-valuation"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  trending(params: OperationParamsMap["yahoo-finance-trending"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  calendars(...args: OperationRequestArgs<"yahoo-finance-calendars">): Promise<OperationResponseMap["yahoo-finance-calendars"]>;
  calendar(...args: OperationRequestArgs<"yahoo-finance-calendar">): Promise<OperationResponseMap["yahoo-finance-calendar"]>;
  download(...args: OperationRequestArgs<"yahoo-finance-download">): Promise<OperationResponseMap["yahoo-finance-download"]>;
  industries(...args: OperationRequestArgs<"yahoo-finance-industries">): Promise<OperationResponseMap["yahoo-finance-industries"]>;
  industry(...args: OperationRequestArgs<"yahoo-finance-industry">): Promise<OperationResponseMap["yahoo-finance-industry"]>;
  lookup(...args: OperationRequestArgs<"yahoo-finance-lookup">): Promise<OperationResponseMap["yahoo-finance-lookup"]>;
  marketStatus(...args: OperationRequestArgs<"yahoo-finance-market-status">): Promise<OperationResponseMap["yahoo-finance-market-status"]>;
  marketSummary(...args: OperationRequestArgs<"yahoo-finance-market-summary">): Promise<OperationResponseMap["yahoo-finance-market-summary"]>;
  screenerCustom(...args: OperationRequestArgs<"yahoo-finance-screener-custom">): Promise<OperationResponseMap["yahoo-finance-screener-custom"]>;
  screener(...args: OperationRequestArgs<"yahoo-finance-screener">): Promise<OperationResponseMap["yahoo-finance-screener"]>;
  screeners(...args: OperationRequestArgs<"yahoo-finance-screeners">): Promise<OperationResponseMap["yahoo-finance-screeners"]>;
  search(...args: OperationRequestArgs<"yahoo-finance-search">): Promise<OperationResponseMap["yahoo-finance-search"]>;
  sectors(...args: OperationRequestArgs<"yahoo-finance-sectors">): Promise<OperationResponseMap["yahoo-finance-sectors"]>;
  sector(...args: OperationRequestArgs<"yahoo-finance-sector">): Promise<OperationResponseMap["yahoo-finance-sector"]>;
  tickerActions(...args: OperationRequestArgs<"yahoo-finance-ticker-actions">): Promise<OperationResponseMap["yahoo-finance-ticker-actions"]>;
  tickerAnalysts(...args: OperationRequestArgs<"yahoo-finance-ticker-analysts">): Promise<OperationResponseMap["yahoo-finance-ticker-analysts"]>;
  tickerCalendar(...args: OperationRequestArgs<"yahoo-finance-ticker-calendar">): Promise<OperationResponseMap["yahoo-finance-ticker-calendar"]>;
  tickerCapitalGains(...args: OperationRequestArgs<"yahoo-finance-ticker-capital-gains">): Promise<OperationResponseMap["yahoo-finance-ticker-capital-gains"]>;
  tickerDividends(...args: OperationRequestArgs<"yahoo-finance-ticker-dividends">): Promise<OperationResponseMap["yahoo-finance-ticker-dividends"]>;
  tickerEarnings(...args: OperationRequestArgs<"yahoo-finance-ticker-earnings">): Promise<OperationResponseMap["yahoo-finance-ticker-earnings"]>;
  tickerEarningsDates(...args: OperationRequestArgs<"yahoo-finance-ticker-earnings-dates">): Promise<OperationResponseMap["yahoo-finance-ticker-earnings-dates"]>;
  tickerFinancials(...args: OperationRequestArgs<"yahoo-finance-ticker-financials">): Promise<OperationResponseMap["yahoo-finance-ticker-financials"]>;
  tickerFunds(...args: OperationRequestArgs<"yahoo-finance-ticker-funds">): Promise<OperationResponseMap["yahoo-finance-ticker-funds"]>;
  tickerHistory(...args: OperationRequestArgs<"yahoo-finance-ticker-history">): Promise<OperationResponseMap["yahoo-finance-ticker-history"]>;
  tickerHistoryMetadata(...args: OperationRequestArgs<"yahoo-finance-ticker-history-metadata">): Promise<OperationResponseMap["yahoo-finance-ticker-history-metadata"]>;
  tickerHolders(...args: OperationRequestArgs<"yahoo-finance-ticker-holders">): Promise<OperationResponseMap["yahoo-finance-ticker-holders"]>;
  tickerInfo(...args: OperationRequestArgs<"yahoo-finance-ticker-info">): Promise<OperationResponseMap["yahoo-finance-ticker-info"]>;
  tickerIsin(...args: OperationRequestArgs<"yahoo-finance-ticker-isin">): Promise<OperationResponseMap["yahoo-finance-ticker-isin"]>;
  tickerNews(...args: OperationRequestArgs<"yahoo-finance-ticker-news">): Promise<OperationResponseMap["yahoo-finance-ticker-news"]>;
  tickerOptions(...args: OperationRequestArgs<"yahoo-finance-ticker-options">): Promise<OperationResponseMap["yahoo-finance-ticker-options"]>;
  tickerOptionsExpiration(...args: OperationRequestArgs<"yahoo-finance-ticker-options-expiration">): Promise<OperationResponseMap["yahoo-finance-ticker-options-expiration"]>;
  tickerQuote(...args: OperationRequestArgs<"yahoo-finance-ticker-quote">): Promise<OperationResponseMap["yahoo-finance-ticker-quote"]>;
  tickerSecFilings(...args: OperationRequestArgs<"yahoo-finance-ticker-sec-filings">): Promise<OperationResponseMap["yahoo-finance-ticker-sec-filings"]>;
  tickerShares(...args: OperationRequestArgs<"yahoo-finance-ticker-shares">): Promise<OperationResponseMap["yahoo-finance-ticker-shares"]>;
  tickerSharesFull(...args: OperationRequestArgs<"yahoo-finance-ticker-shares-full">): Promise<OperationResponseMap["yahoo-finance-ticker-shares-full"]>;
  tickerSplits(...args: OperationRequestArgs<"yahoo-finance-ticker-splits">): Promise<OperationResponseMap["yahoo-finance-ticker-splits"]>;
  tickerSustainability(...args: OperationRequestArgs<"yahoo-finance-ticker-sustainability">): Promise<OperationResponseMap["yahoo-finance-ticker-sustainability"]>;
  tickerValuation(...args: OperationRequestArgs<"yahoo-finance-ticker-valuation">): Promise<OperationResponseMap["yahoo-finance-ticker-valuation"]>;
  trending(...args: OperationRequestArgs<"yahoo-finance-trending">): Promise<OperationResponseMap["yahoo-finance-trending"]>;
}
export { YahooFinanceClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default YahooFinanceClient;
