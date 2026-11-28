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

ModelYahoofinanceTrendingResponseDoc = TypedDict('ModelYahoofinanceTrendingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceTrendingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceTrendingResponse = TypedDict('ModelYahoofinanceTrendingResponse', {
    'count': NotRequired[int],
    'job_timestamp': NotRequired[int],
    'region': NotRequired[str],
    'start_interval': NotRequired[int],
    'symbols': NotRequired[list[str]],
}, total=False)

ModelYahoofinanceValuationResponseDoc = TypedDict('ModelYahoofinanceValuationResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceValuationResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceValuationResponse = TypedDict('ModelYahoofinanceValuationResponse', {
    'headers': NotRequired[list[str]],
    'rows': NotRequired[list[dict[str, Any]]],
    'symbol': NotRequired[str],
}, total=False)

ModelYahoofinanceModuleResponseDoc = TypedDict('ModelYahoofinanceModuleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceModuleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceModuleResponse = TypedDict('ModelYahoofinanceModuleResponse', {
    'modules': NotRequired[dict[str, Any]],
    'symbol': NotRequired[str],
}, total=False)

ModelYahoofinanceActionsResponseDoc = TypedDict('ModelYahoofinanceActionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceActionEvents],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceActionEvents = TypedDict('ModelYahoofinanceActionEvents', {
    'capital_gains': NotRequired[list[dict[str, Any]]],
    'dividends': NotRequired[list[dict[str, Any]]],
    'splits': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelYahoofinanceSharesFullResponseDoc = TypedDict('ModelYahoofinanceSharesFullResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceSharesFullResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceSharesFullResponse = TypedDict('ModelYahoofinanceSharesFullResponse', {
    'end': NotRequired[str],
    'points': NotRequired[list[dict[str, Any]]],
    'start': NotRequired[str],
    'symbol': NotRequired[str],
}, total=False)

ModelYahoofinanceSharesResponseDoc = TypedDict('ModelYahoofinanceSharesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceSharesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceSharesResponse = TypedDict('ModelYahoofinanceSharesResponse', {
    'shares': NotRequired[dict[str, Any]],
    'symbol': NotRequired[str],
}, total=False)

ModelYahoofinanceQuoteResponseDoc = TypedDict('ModelYahoofinanceQuoteResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceQuoteResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceQuoteResponse = TypedDict('ModelYahoofinanceQuoteResponse', {
    'quotes': NotRequired[list[dict[str, Any]]],
    'symbols': NotRequired[list[str]],
}, total=False)

ModelYahoofinanceOptionsResponseDoc = TypedDict('ModelYahoofinanceOptionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceOptionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceOptionsResponse = TypedDict('ModelYahoofinanceOptionsResponse', {
    'expiration_dates': NotRequired[list[int]],
    'options': NotRequired[list[ModelYahoofinanceOptionExpiration]],
    'symbol': NotRequired[str],
    'underlying': NotRequired[dict[str, Any]],
}, total=False)

ModelYahoofinanceOptionExpiration = TypedDict('ModelYahoofinanceOptionExpiration', {
    'calls': NotRequired[list[dict[str, Any]]],
    'expiration_date': NotRequired[int],
    'puts': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelYahoofinanceSearchResponseDoc = TypedDict('ModelYahoofinanceSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceSearchResponse = TypedDict('ModelYahoofinanceSearchResponse', {
    'lists': NotRequired[list[dict[str, Any]]],
    'news': NotRequired[list[dict[str, Any]]],
    'query': NotRequired[str],
    'quotes': NotRequired[list[dict[str, Any]]],
    'research': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelYahoofinanceIsinResponseDoc = TypedDict('ModelYahoofinanceIsinResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceIsinresponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceIsinresponse = TypedDict('ModelYahoofinanceIsinresponse', {
    'isin': NotRequired[str],
    'symbol': NotRequired[str],
}, total=False)

ModelYahoofinanceInfoResponseDoc = TypedDict('ModelYahoofinanceInfoResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceInfoResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceInfoResponse = TypedDict('ModelYahoofinanceInfoResponse', {
    'modules': NotRequired[dict[str, Any]],
    'symbol': NotRequired[str],
}, total=False)

ModelYahoofinanceHistoryMetadataResponseDoc = TypedDict('ModelYahoofinanceHistoryMetadataResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceHistoryMetadataResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceHistoryMetadataResponse = TypedDict('ModelYahoofinanceHistoryMetadataResponse', {
    'meta': NotRequired[dict[str, Any]],
    'symbol': NotRequired[str],
}, total=False)

ModelYahoofinanceHistoryResponseDoc = TypedDict('ModelYahoofinanceHistoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceHistoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceHistoryResponse = TypedDict('ModelYahoofinanceHistoryResponse', {
    'events': NotRequired[ModelYahoofinanceActionEvents],
    'meta': NotRequired[dict[str, Any]],
    'points': NotRequired[list[ModelYahoofinancePricePoint]],
    'symbol': NotRequired[str],
}, total=False)

ModelYahoofinancePricePoint = TypedDict('ModelYahoofinancePricePoint', {
    'adj_close': NotRequired[float],
    'close': NotRequired[float],
    'datetime': NotRequired[str],
    'high': NotRequired[float],
    'low': NotRequired[float],
    'open': NotRequired[float],
    'timestamp': NotRequired[int],
    'volume': NotRequired[int],
}, total=False)

ModelYahoofinanceFinancialsResponseDoc = TypedDict('ModelYahoofinanceFinancialsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceFinancialsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceFinancialsResponse = TypedDict('ModelYahoofinanceFinancialsResponse', {
    'modules': NotRequired[dict[str, Any]],
    'period': NotRequired[str],
    'statement': NotRequired[str],
    'symbol': NotRequired[str],
}, total=False)

ModelYahoofinanceEarningsDatesResponseDoc = TypedDict('ModelYahoofinanceEarningsDatesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceEarningsDatesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceEarningsDatesResponse = TypedDict('ModelYahoofinanceEarningsDatesResponse', {
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'symbol': NotRequired[str],
}, total=False)

ModelYahoofinanceSectorResponseDoc = TypedDict('ModelYahoofinanceSectorResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceSectorResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceSectorResponse = TypedDict('ModelYahoofinanceSectorResponse', {
    'industries': NotRequired[list[dict[str, Any]]],
    'key': NotRequired[str],
    'name': NotRequired[str],
    'overview': NotRequired[dict[str, Any]],
    'research_reports': NotRequired[list[dict[str, Any]]],
    'symbol': NotRequired[str],
    'top_companies': NotRequired[list[dict[str, Any]]],
    'top_etfs': NotRequired[dict[str, str]],
    'top_mutual_funds': NotRequired[dict[str, str]],
}, total=False)

ModelYahoofinanceDomainListResponseDoc = TypedDict('ModelYahoofinanceDomainListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceDomainListResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceDomainListResponse = TypedDict('ModelYahoofinanceDomainListResponse', {
    'items': NotRequired[list[ModelYahoofinanceDomainRef]],
}, total=False)

ModelYahoofinanceDomainRef = TypedDict('ModelYahoofinanceDomainRef', {
    'key': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelYahoofinanceScreenersResponseDoc = TypedDict('ModelYahoofinanceScreenersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceScreenersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceScreenersResponse = TypedDict('ModelYahoofinanceScreenersResponse', {
    'screeners': NotRequired[list[str]],
}, total=False)

ModelYahoofinanceScreenerResponseDoc = TypedDict('ModelYahoofinanceScreenerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceScreenerResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceScreenerResponse = TypedDict('ModelYahoofinanceScreenerResponse', {
    'description': NotRequired[str],
    'id': NotRequired[str],
    'meta': NotRequired[dict[str, Any]],
    'quotes': NotRequired[list[dict[str, Any]]],
    'title': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelYahoofinanceScreenerRequest = TypedDict('ModelYahoofinanceScreenerRequest', {
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'query': Required[dict[str, Any]],
    'quote_type': NotRequired[str],
    'sort_asc': NotRequired[bool],
    'sort_field': NotRequired[str],
}, total=False)

ModelYahoofinanceMarketSummaryResponseDoc = TypedDict('ModelYahoofinanceMarketSummaryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceMarketSummaryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceMarketSummaryResponse = TypedDict('ModelYahoofinanceMarketSummaryResponse', {
    'market': NotRequired[str],
    'summary': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelYahoofinanceMarketStatusResponseDoc = TypedDict('ModelYahoofinanceMarketStatusResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceMarketStatusResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceMarketStatusResponse = TypedDict('ModelYahoofinanceMarketStatusResponse', {
    'market': NotRequired[str],
    'status': NotRequired[dict[str, Any]],
}, total=False)

ModelYahoofinanceLookupResponseDoc = TypedDict('ModelYahoofinanceLookupResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceLookupResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceLookupResponse = TypedDict('ModelYahoofinanceLookupResponse', {
    'count': NotRequired[int],
    'documents': NotRequired[list[dict[str, Any]]],
    'query': NotRequired[str],
    'start': NotRequired[int],
    'total': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelYahoofinanceIndustryResponseDoc = TypedDict('ModelYahoofinanceIndustryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceIndustryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceIndustryResponse = TypedDict('ModelYahoofinanceIndustryResponse', {
    'key': NotRequired[str],
    'name': NotRequired[str],
    'overview': NotRequired[dict[str, Any]],
    'research_reports': NotRequired[list[dict[str, Any]]],
    'sector_key': NotRequired[str],
    'sector_name': NotRequired[str],
    'symbol': NotRequired[str],
    'top_companies': NotRequired[list[dict[str, Any]]],
    'top_growth_companies': NotRequired[list[dict[str, Any]]],
    'top_performing_companies': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelYahoofinanceDownloadResponseDoc = TypedDict('ModelYahoofinanceDownloadResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceDownloadResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceDownloadResponse = TypedDict('ModelYahoofinanceDownloadResponse', {
    'results': NotRequired[list[ModelYahoofinanceDownloadResult]],
}, total=False)

ModelYahoofinanceDownloadResult = TypedDict('ModelYahoofinanceDownloadResult', {
    'error': NotRequired[str],
    'history': NotRequired[ModelYahoofinanceHistoryResponse],
    'symbol': NotRequired[str],
}, total=False)

ModelYahoofinanceDownloadRequest = TypedDict('ModelYahoofinanceDownloadRequest', {
    'auto_adjust': NotRequired[bool],
    'back_adjust': NotRequired[bool],
    'end': NotRequired[str],
    'include_actions': NotRequired[bool],
    'include_prepost': NotRequired[bool],
    'interval': NotRequired[str],
    'keepna': NotRequired[bool],
    'period': NotRequired[str],
    'rounding': NotRequired[bool],
    'start': NotRequired[str],
    'symbols': Required[list[str]],
}, total=False)

ModelYahoofinanceCalendarResponseDoc = TypedDict('ModelYahoofinanceCalendarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceCalendarResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceCalendarResponse = TypedDict('ModelYahoofinanceCalendarResponse', {
    'end': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'rows': NotRequired[list[dict[str, Any]]],
    'start': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelYahoofinanceCalendarsResponseDoc = TypedDict('ModelYahoofinanceCalendarsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoofinanceCalendarsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoofinanceCalendarsResponse = TypedDict('ModelYahoofinanceCalendarsResponse', {
    'calendars': NotRequired[list[str]],
}, total=False)

YahooFinanceCalendarsResponse = ModelYahoofinanceCalendarsResponseDoc
YahooFinanceCalendarsParams = TypedDict('YahooFinanceCalendarsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooFinanceCalendarResponse = ModelYahoofinanceCalendarResponseDoc
YahooFinanceCalendarParams = TypedDict('YahooFinanceCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['earnings', 'ipo', 'economic-events', 'splits']],
    'start': NotRequired[str],
    'end': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'market_cap': NotRequired[float],
    'filter_most_active': NotRequired[bool],
}, total=False)

YahooFinanceDownloadBody = ModelYahoofinanceDownloadRequest
YahooFinanceDownloadResponse = ModelYahoofinanceDownloadResponseDoc
YahooFinanceDownloadParams = TypedDict('YahooFinanceDownloadParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'request': Required[YahooFinanceDownloadBody],
}, total=False)

YahooFinanceIndustriesResponse = ModelYahoofinanceDomainListResponseDoc
YahooFinanceIndustriesParams = TypedDict('YahooFinanceIndustriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooFinanceIndustryResponse = ModelYahoofinanceIndustryResponseDoc
YahooFinanceIndustryParams = TypedDict('YahooFinanceIndustryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'key': Required[str],
}, total=False)

YahooFinanceLookupResponse = ModelYahoofinanceLookupResponseDoc
YahooFinanceLookupParams = TypedDict('YahooFinanceLookupParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'type': NotRequired[Literal['all', 'equity', 'etf', 'mutualfund', 'index', 'future', 'currency', 'cryptocurrency']],
    'count': NotRequired[int],
    'start': NotRequired[int],
}, total=False)

YahooFinanceMarketStatusResponse = ModelYahoofinanceMarketStatusResponseDoc
YahooFinanceMarketStatusParams = TypedDict('YahooFinanceMarketStatusParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'market': Required[str],
}, total=False)

YahooFinanceMarketSummaryResponse = ModelYahoofinanceMarketSummaryResponseDoc
YahooFinanceMarketSummaryParams = TypedDict('YahooFinanceMarketSummaryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'market': Required[str],
}, total=False)

YahooFinanceScreenerCustomBody = ModelYahoofinanceScreenerRequest
YahooFinanceScreenerCustomResponse = ModelYahoofinanceScreenerResponseDoc
YahooFinanceScreenerCustomParams = TypedDict('YahooFinanceScreenerCustomParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'request': Required[YahooFinanceScreenerCustomBody],
}, total=False)

YahooFinanceScreenerResponse = ModelYahoofinanceScreenerResponseDoc
YahooFinanceScreenerParams = TypedDict('YahooFinanceScreenerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'sort_field': NotRequired[str],
    'sort_asc': NotRequired[bool],
}, total=False)

YahooFinanceScreenersResponse = ModelYahoofinanceScreenersResponseDoc
YahooFinanceScreenersParams = TypedDict('YahooFinanceScreenersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooFinanceSearchResponse = ModelYahoofinanceSearchResponseDoc
YahooFinanceSearchParams = TypedDict('YahooFinanceSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'quotes_count': NotRequired[int],
    'news_count': NotRequired[int],
    'lists_count': NotRequired[int],
    'include_research': NotRequired[bool],
    'enable_fuzzy_query': NotRequired[bool],
}, total=False)

YahooFinanceSectorsResponse = ModelYahoofinanceDomainListResponseDoc
YahooFinanceSectorsParams = TypedDict('YahooFinanceSectorsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooFinanceSectorResponse = ModelYahoofinanceSectorResponseDoc
YahooFinanceSectorParams = TypedDict('YahooFinanceSectorParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'key': Required[str],
}, total=False)

YahooFinanceTickerActionsResponse = ModelYahoofinanceActionsResponseDoc
YahooFinanceTickerActionsParams = TypedDict('YahooFinanceTickerActionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerAnalystsResponse = ModelYahoofinanceModuleResponseDoc
YahooFinanceTickerAnalystsParams = TypedDict('YahooFinanceTickerAnalystsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerCalendarResponse = ModelYahoofinanceModuleResponseDoc
YahooFinanceTickerCalendarParams = TypedDict('YahooFinanceTickerCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerCapitalGainsResponse = ModelYahoofinanceActionsResponseDoc
YahooFinanceTickerCapitalGainsParams = TypedDict('YahooFinanceTickerCapitalGainsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerDividendsResponse = ModelYahoofinanceActionsResponseDoc
YahooFinanceTickerDividendsParams = TypedDict('YahooFinanceTickerDividendsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerEarningsResponse = ModelYahoofinanceModuleResponseDoc
YahooFinanceTickerEarningsParams = TypedDict('YahooFinanceTickerEarningsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerEarningsDatesResponse = ModelYahoofinanceEarningsDatesResponseDoc
YahooFinanceTickerEarningsDatesParams = TypedDict('YahooFinanceTickerEarningsDatesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

YahooFinanceTickerFinancialsResponse = ModelYahoofinanceFinancialsResponseDoc
YahooFinanceTickerFinancialsParams = TypedDict('YahooFinanceTickerFinancialsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
    'statement': NotRequired[Literal['income', 'income-statement', 'balance-sheet', 'balance', 'cash-flow', 'cashflow']],
    'period': NotRequired[Literal['annual', 'quarterly', 'trailing']],
}, total=False)

YahooFinanceTickerFundsResponse = ModelYahoofinanceModuleResponseDoc
YahooFinanceTickerFundsParams = TypedDict('YahooFinanceTickerFundsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerHistoryResponse = ModelYahoofinanceHistoryResponseDoc
YahooFinanceTickerHistoryParams = TypedDict('YahooFinanceTickerHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
    'period': NotRequired[str],
    'start': NotRequired[str],
    'end': NotRequired[str],
    'interval': NotRequired[str],
    'include_prepost': NotRequired[bool],
    'include_actions': NotRequired[bool],
    'auto_adjust': NotRequired[bool],
    'back_adjust': NotRequired[bool],
    'keepna': NotRequired[bool],
    'rounding': NotRequired[bool],
}, total=False)

YahooFinanceTickerHistoryMetadataResponse = ModelYahoofinanceHistoryMetadataResponseDoc
YahooFinanceTickerHistoryMetadataParams = TypedDict('YahooFinanceTickerHistoryMetadataParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerHoldersResponse = ModelYahoofinanceModuleResponseDoc
YahooFinanceTickerHoldersParams = TypedDict('YahooFinanceTickerHoldersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerInfoResponse = ModelYahoofinanceInfoResponseDoc
YahooFinanceTickerInfoParams = TypedDict('YahooFinanceTickerInfoParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerIsinResponse = ModelYahoofinanceIsinResponseDoc
YahooFinanceTickerIsinParams = TypedDict('YahooFinanceTickerIsinParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerNewsResponse = ModelYahoofinanceSearchResponseDoc
YahooFinanceTickerNewsParams = TypedDict('YahooFinanceTickerNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
    'count': NotRequired[int],
    'tab': NotRequired[str],
}, total=False)

YahooFinanceTickerOptionsResponse = ModelYahoofinanceOptionsResponseDoc
YahooFinanceTickerOptionsParams = TypedDict('YahooFinanceTickerOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerOptionsExpirationResponse = ModelYahoofinanceOptionsResponseDoc
YahooFinanceTickerOptionsExpirationParams = TypedDict('YahooFinanceTickerOptionsExpirationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
    'expiration': Required[str],
}, total=False)

YahooFinanceTickerQuoteResponse = ModelYahoofinanceQuoteResponseDoc
YahooFinanceTickerQuoteParams = TypedDict('YahooFinanceTickerQuoteParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSecFilingsResponse = ModelYahoofinanceModuleResponseDoc
YahooFinanceTickerSecFilingsParams = TypedDict('YahooFinanceTickerSecFilingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSharesResponse = ModelYahoofinanceSharesResponseDoc
YahooFinanceTickerSharesParams = TypedDict('YahooFinanceTickerSharesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSharesFullResponse = ModelYahoofinanceSharesFullResponseDoc
YahooFinanceTickerSharesFullParams = TypedDict('YahooFinanceTickerSharesFullParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
    'start': NotRequired[str],
    'end': NotRequired[str],
}, total=False)

YahooFinanceTickerSplitsResponse = ModelYahoofinanceActionsResponseDoc
YahooFinanceTickerSplitsParams = TypedDict('YahooFinanceTickerSplitsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSustainabilityResponse = ModelYahoofinanceModuleResponseDoc
YahooFinanceTickerSustainabilityParams = TypedDict('YahooFinanceTickerSustainabilityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerValuationResponse = ModelYahoofinanceValuationResponseDoc
YahooFinanceTickerValuationParams = TypedDict('YahooFinanceTickerValuationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTrendingResponse = ModelYahoofinanceTrendingResponseDoc
YahooFinanceTrendingParams = TypedDict('YahooFinanceTrendingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'region': Required[str],
    'count': NotRequired[int],
}, total=False)

class YahooFinanceGroup:
    @overload
    def calendars(self, **params: Unpack[YahooFinanceCalendarsStreamParams]) -> BinaryIO: ...
    @overload
    def calendars(self, **params: Unpack[YahooFinanceCalendarsTextResponseParams]) -> str: ...
    @overload
    def calendars(self, **params: Unpack[YahooFinanceCalendarsDefaultParams]) -> YahooFinanceCalendarsResponse: ...
    @overload
    def calendar(self, **params: Unpack[YahooFinanceCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def calendar(self, **params: Unpack[YahooFinanceCalendarTextResponseParams]) -> str: ...
    @overload
    def calendar(self, **params: Unpack[YahooFinanceCalendarDefaultParams]) -> YahooFinanceCalendarResponse: ...
    @overload
    def download(self, **params: Unpack[YahooFinanceDownloadStreamParams]) -> BinaryIO: ...
    @overload
    def download(self, **params: Unpack[YahooFinanceDownloadTextResponseParams]) -> str: ...
    @overload
    def download(self, **params: Unpack[YahooFinanceDownloadDefaultParams]) -> YahooFinanceDownloadResponse: ...
    @overload
    def industries(self, **params: Unpack[YahooFinanceIndustriesStreamParams]) -> BinaryIO: ...
    @overload
    def industries(self, **params: Unpack[YahooFinanceIndustriesTextResponseParams]) -> str: ...
    @overload
    def industries(self, **params: Unpack[YahooFinanceIndustriesDefaultParams]) -> YahooFinanceIndustriesResponse: ...
    @overload
    def industry(self, **params: Unpack[YahooFinanceIndustryStreamParams]) -> BinaryIO: ...
    @overload
    def industry(self, **params: Unpack[YahooFinanceIndustryTextResponseParams]) -> str: ...
    @overload
    def industry(self, **params: Unpack[YahooFinanceIndustryDefaultParams]) -> YahooFinanceIndustryResponse: ...
    @overload
    def lookup(self, **params: Unpack[YahooFinanceLookupStreamParams]) -> BinaryIO: ...
    @overload
    def lookup(self, **params: Unpack[YahooFinanceLookupTextResponseParams]) -> str: ...
    @overload
    def lookup(self, **params: Unpack[YahooFinanceLookupDefaultParams]) -> YahooFinanceLookupResponse: ...
    @overload
    def market_status(self, **params: Unpack[YahooFinanceMarketStatusStreamParams]) -> BinaryIO: ...
    @overload
    def market_status(self, **params: Unpack[YahooFinanceMarketStatusTextResponseParams]) -> str: ...
    @overload
    def market_status(self, **params: Unpack[YahooFinanceMarketStatusDefaultParams]) -> YahooFinanceMarketStatusResponse: ...
    @overload
    def market_summary(self, **params: Unpack[YahooFinanceMarketSummaryStreamParams]) -> BinaryIO: ...
    @overload
    def market_summary(self, **params: Unpack[YahooFinanceMarketSummaryTextResponseParams]) -> str: ...
    @overload
    def market_summary(self, **params: Unpack[YahooFinanceMarketSummaryDefaultParams]) -> YahooFinanceMarketSummaryResponse: ...
    @overload
    def screener_custom(self, **params: Unpack[YahooFinanceScreenerCustomStreamParams]) -> BinaryIO: ...
    @overload
    def screener_custom(self, **params: Unpack[YahooFinanceScreenerCustomTextResponseParams]) -> str: ...
    @overload
    def screener_custom(self, **params: Unpack[YahooFinanceScreenerCustomDefaultParams]) -> YahooFinanceScreenerCustomResponse: ...
    @overload
    def screener(self, **params: Unpack[YahooFinanceScreenerStreamParams]) -> BinaryIO: ...
    @overload
    def screener(self, **params: Unpack[YahooFinanceScreenerTextResponseParams]) -> str: ...
    @overload
    def screener(self, **params: Unpack[YahooFinanceScreenerDefaultParams]) -> YahooFinanceScreenerResponse: ...
    @overload
    def screeners(self, **params: Unpack[YahooFinanceScreenersStreamParams]) -> BinaryIO: ...
    @overload
    def screeners(self, **params: Unpack[YahooFinanceScreenersTextResponseParams]) -> str: ...
    @overload
    def screeners(self, **params: Unpack[YahooFinanceScreenersDefaultParams]) -> YahooFinanceScreenersResponse: ...
    @overload
    def search(self, **params: Unpack[YahooFinanceSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[YahooFinanceSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[YahooFinanceSearchDefaultParams]) -> YahooFinanceSearchResponse: ...
    @overload
    def sectors(self, **params: Unpack[YahooFinanceSectorsStreamParams]) -> BinaryIO: ...
    @overload
    def sectors(self, **params: Unpack[YahooFinanceSectorsTextResponseParams]) -> str: ...
    @overload
    def sectors(self, **params: Unpack[YahooFinanceSectorsDefaultParams]) -> YahooFinanceSectorsResponse: ...
    @overload
    def sector(self, **params: Unpack[YahooFinanceSectorStreamParams]) -> BinaryIO: ...
    @overload
    def sector(self, **params: Unpack[YahooFinanceSectorTextResponseParams]) -> str: ...
    @overload
    def sector(self, **params: Unpack[YahooFinanceSectorDefaultParams]) -> YahooFinanceSectorResponse: ...
    @overload
    def ticker_actions(self, **params: Unpack[YahooFinanceTickerActionsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_actions(self, **params: Unpack[YahooFinanceTickerActionsTextResponseParams]) -> str: ...
    @overload
    def ticker_actions(self, **params: Unpack[YahooFinanceTickerActionsDefaultParams]) -> YahooFinanceTickerActionsResponse: ...
    @overload
    def ticker_analysts(self, **params: Unpack[YahooFinanceTickerAnalystsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_analysts(self, **params: Unpack[YahooFinanceTickerAnalystsTextResponseParams]) -> str: ...
    @overload
    def ticker_analysts(self, **params: Unpack[YahooFinanceTickerAnalystsDefaultParams]) -> YahooFinanceTickerAnalystsResponse: ...
    @overload
    def ticker_calendar(self, **params: Unpack[YahooFinanceTickerCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_calendar(self, **params: Unpack[YahooFinanceTickerCalendarTextResponseParams]) -> str: ...
    @overload
    def ticker_calendar(self, **params: Unpack[YahooFinanceTickerCalendarDefaultParams]) -> YahooFinanceTickerCalendarResponse: ...
    @overload
    def ticker_capital_gains(self, **params: Unpack[YahooFinanceTickerCapitalGainsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_capital_gains(self, **params: Unpack[YahooFinanceTickerCapitalGainsTextResponseParams]) -> str: ...
    @overload
    def ticker_capital_gains(self, **params: Unpack[YahooFinanceTickerCapitalGainsDefaultParams]) -> YahooFinanceTickerCapitalGainsResponse: ...
    @overload
    def ticker_dividends(self, **params: Unpack[YahooFinanceTickerDividendsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_dividends(self, **params: Unpack[YahooFinanceTickerDividendsTextResponseParams]) -> str: ...
    @overload
    def ticker_dividends(self, **params: Unpack[YahooFinanceTickerDividendsDefaultParams]) -> YahooFinanceTickerDividendsResponse: ...
    @overload
    def ticker_earnings(self, **params: Unpack[YahooFinanceTickerEarningsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_earnings(self, **params: Unpack[YahooFinanceTickerEarningsTextResponseParams]) -> str: ...
    @overload
    def ticker_earnings(self, **params: Unpack[YahooFinanceTickerEarningsDefaultParams]) -> YahooFinanceTickerEarningsResponse: ...
    @overload
    def ticker_earnings_dates(self, **params: Unpack[YahooFinanceTickerEarningsDatesStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_earnings_dates(self, **params: Unpack[YahooFinanceTickerEarningsDatesTextResponseParams]) -> str: ...
    @overload
    def ticker_earnings_dates(self, **params: Unpack[YahooFinanceTickerEarningsDatesDefaultParams]) -> YahooFinanceTickerEarningsDatesResponse: ...
    @overload
    def ticker_financials(self, **params: Unpack[YahooFinanceTickerFinancialsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_financials(self, **params: Unpack[YahooFinanceTickerFinancialsTextResponseParams]) -> str: ...
    @overload
    def ticker_financials(self, **params: Unpack[YahooFinanceTickerFinancialsDefaultParams]) -> YahooFinanceTickerFinancialsResponse: ...
    @overload
    def ticker_funds(self, **params: Unpack[YahooFinanceTickerFundsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_funds(self, **params: Unpack[YahooFinanceTickerFundsTextResponseParams]) -> str: ...
    @overload
    def ticker_funds(self, **params: Unpack[YahooFinanceTickerFundsDefaultParams]) -> YahooFinanceTickerFundsResponse: ...
    @overload
    def ticker_history(self, **params: Unpack[YahooFinanceTickerHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_history(self, **params: Unpack[YahooFinanceTickerHistoryTextResponseParams]) -> str: ...
    @overload
    def ticker_history(self, **params: Unpack[YahooFinanceTickerHistoryDefaultParams]) -> YahooFinanceTickerHistoryResponse: ...
    @overload
    def ticker_history_metadata(self, **params: Unpack[YahooFinanceTickerHistoryMetadataStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_history_metadata(self, **params: Unpack[YahooFinanceTickerHistoryMetadataTextResponseParams]) -> str: ...
    @overload
    def ticker_history_metadata(self, **params: Unpack[YahooFinanceTickerHistoryMetadataDefaultParams]) -> YahooFinanceTickerHistoryMetadataResponse: ...
    @overload
    def ticker_holders(self, **params: Unpack[YahooFinanceTickerHoldersStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_holders(self, **params: Unpack[YahooFinanceTickerHoldersTextResponseParams]) -> str: ...
    @overload
    def ticker_holders(self, **params: Unpack[YahooFinanceTickerHoldersDefaultParams]) -> YahooFinanceTickerHoldersResponse: ...
    @overload
    def ticker_info(self, **params: Unpack[YahooFinanceTickerInfoStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_info(self, **params: Unpack[YahooFinanceTickerInfoTextResponseParams]) -> str: ...
    @overload
    def ticker_info(self, **params: Unpack[YahooFinanceTickerInfoDefaultParams]) -> YahooFinanceTickerInfoResponse: ...
    @overload
    def ticker_isin(self, **params: Unpack[YahooFinanceTickerIsinStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_isin(self, **params: Unpack[YahooFinanceTickerIsinTextResponseParams]) -> str: ...
    @overload
    def ticker_isin(self, **params: Unpack[YahooFinanceTickerIsinDefaultParams]) -> YahooFinanceTickerIsinResponse: ...
    @overload
    def ticker_news(self, **params: Unpack[YahooFinanceTickerNewsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_news(self, **params: Unpack[YahooFinanceTickerNewsTextResponseParams]) -> str: ...
    @overload
    def ticker_news(self, **params: Unpack[YahooFinanceTickerNewsDefaultParams]) -> YahooFinanceTickerNewsResponse: ...
    @overload
    def ticker_options(self, **params: Unpack[YahooFinanceTickerOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_options(self, **params: Unpack[YahooFinanceTickerOptionsTextResponseParams]) -> str: ...
    @overload
    def ticker_options(self, **params: Unpack[YahooFinanceTickerOptionsDefaultParams]) -> YahooFinanceTickerOptionsResponse: ...
    @overload
    def ticker_options_expiration(self, **params: Unpack[YahooFinanceTickerOptionsExpirationStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_options_expiration(self, **params: Unpack[YahooFinanceTickerOptionsExpirationTextResponseParams]) -> str: ...
    @overload
    def ticker_options_expiration(self, **params: Unpack[YahooFinanceTickerOptionsExpirationDefaultParams]) -> YahooFinanceTickerOptionsExpirationResponse: ...
    @overload
    def ticker_quote(self, **params: Unpack[YahooFinanceTickerQuoteStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_quote(self, **params: Unpack[YahooFinanceTickerQuoteTextResponseParams]) -> str: ...
    @overload
    def ticker_quote(self, **params: Unpack[YahooFinanceTickerQuoteDefaultParams]) -> YahooFinanceTickerQuoteResponse: ...
    @overload
    def ticker_sec_filings(self, **params: Unpack[YahooFinanceTickerSecFilingsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_sec_filings(self, **params: Unpack[YahooFinanceTickerSecFilingsTextResponseParams]) -> str: ...
    @overload
    def ticker_sec_filings(self, **params: Unpack[YahooFinanceTickerSecFilingsDefaultParams]) -> YahooFinanceTickerSecFilingsResponse: ...
    @overload
    def ticker_shares(self, **params: Unpack[YahooFinanceTickerSharesStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_shares(self, **params: Unpack[YahooFinanceTickerSharesTextResponseParams]) -> str: ...
    @overload
    def ticker_shares(self, **params: Unpack[YahooFinanceTickerSharesDefaultParams]) -> YahooFinanceTickerSharesResponse: ...
    @overload
    def ticker_shares_full(self, **params: Unpack[YahooFinanceTickerSharesFullStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_shares_full(self, **params: Unpack[YahooFinanceTickerSharesFullTextResponseParams]) -> str: ...
    @overload
    def ticker_shares_full(self, **params: Unpack[YahooFinanceTickerSharesFullDefaultParams]) -> YahooFinanceTickerSharesFullResponse: ...
    @overload
    def ticker_splits(self, **params: Unpack[YahooFinanceTickerSplitsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_splits(self, **params: Unpack[YahooFinanceTickerSplitsTextResponseParams]) -> str: ...
    @overload
    def ticker_splits(self, **params: Unpack[YahooFinanceTickerSplitsDefaultParams]) -> YahooFinanceTickerSplitsResponse: ...
    @overload
    def ticker_sustainability(self, **params: Unpack[YahooFinanceTickerSustainabilityStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_sustainability(self, **params: Unpack[YahooFinanceTickerSustainabilityTextResponseParams]) -> str: ...
    @overload
    def ticker_sustainability(self, **params: Unpack[YahooFinanceTickerSustainabilityDefaultParams]) -> YahooFinanceTickerSustainabilityResponse: ...
    @overload
    def ticker_valuation(self, **params: Unpack[YahooFinanceTickerValuationStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_valuation(self, **params: Unpack[YahooFinanceTickerValuationTextResponseParams]) -> str: ...
    @overload
    def ticker_valuation(self, **params: Unpack[YahooFinanceTickerValuationDefaultParams]) -> YahooFinanceTickerValuationResponse: ...
    @overload
    def trending(self, **params: Unpack[YahooFinanceTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def trending(self, **params: Unpack[YahooFinanceTrendingTextResponseParams]) -> str: ...
    @overload
    def trending(self, **params: Unpack[YahooFinanceTrendingDefaultParams]) -> YahooFinanceTrendingResponse: ...

OperationId = Literal[
    'yahoo-finance-calendars',
    'yahoo-finance-calendar',
    'yahoo-finance-download',
    'yahoo-finance-industries',
    'yahoo-finance-industry',
    'yahoo-finance-lookup',
    'yahoo-finance-market-status',
    'yahoo-finance-market-summary',
    'yahoo-finance-screener-custom',
    'yahoo-finance-screener',
    'yahoo-finance-screeners',
    'yahoo-finance-search',
    'yahoo-finance-sectors',
    'yahoo-finance-sector',
    'yahoo-finance-ticker-actions',
    'yahoo-finance-ticker-analysts',
    'yahoo-finance-ticker-calendar',
    'yahoo-finance-ticker-capital-gains',
    'yahoo-finance-ticker-dividends',
    'yahoo-finance-ticker-earnings',
    'yahoo-finance-ticker-earnings-dates',
    'yahoo-finance-ticker-financials',
    'yahoo-finance-ticker-funds',
    'yahoo-finance-ticker-history',
    'yahoo-finance-ticker-history-metadata',
    'yahoo-finance-ticker-holders',
    'yahoo-finance-ticker-info',
    'yahoo-finance-ticker-isin',
    'yahoo-finance-ticker-news',
    'yahoo-finance-ticker-options',
    'yahoo-finance-ticker-options-expiration',
    'yahoo-finance-ticker-quote',
    'yahoo-finance-ticker-sec-filings',
    'yahoo-finance-ticker-shares',
    'yahoo-finance-ticker-shares-full',
    'yahoo-finance-ticker-splits',
    'yahoo-finance-ticker-sustainability',
    'yahoo-finance-ticker-valuation',
    'yahoo-finance-trending',
]

class CrawloraClient:
    yahoo_finance: YahooFinanceGroup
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
        operation_id: Literal['yahoo-finance-calendars'],
        params: YahooFinanceCalendarsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceCalendarsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-calendar'],
        params: YahooFinanceCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-download'],
        params: YahooFinanceDownloadParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceDownloadResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-industries'],
        params: YahooFinanceIndustriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceIndustriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-industry'],
        params: YahooFinanceIndustryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceIndustryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-lookup'],
        params: YahooFinanceLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceLookupResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-market-status'],
        params: YahooFinanceMarketStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceMarketStatusResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-market-summary'],
        params: YahooFinanceMarketSummaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceMarketSummaryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-screener-custom'],
        params: YahooFinanceScreenerCustomParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceScreenerCustomResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-screener'],
        params: YahooFinanceScreenerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceScreenerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-screeners'],
        params: YahooFinanceScreenersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceScreenersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-search'],
        params: YahooFinanceSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-sectors'],
        params: YahooFinanceSectorsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceSectorsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-sector'],
        params: YahooFinanceSectorParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceSectorResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-actions'],
        params: YahooFinanceTickerActionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerActionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-analysts'],
        params: YahooFinanceTickerAnalystsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerAnalystsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-calendar'],
        params: YahooFinanceTickerCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-capital-gains'],
        params: YahooFinanceTickerCapitalGainsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerCapitalGainsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-dividends'],
        params: YahooFinanceTickerDividendsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerDividendsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-earnings'],
        params: YahooFinanceTickerEarningsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerEarningsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-earnings-dates'],
        params: YahooFinanceTickerEarningsDatesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerEarningsDatesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-financials'],
        params: YahooFinanceTickerFinancialsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerFinancialsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-funds'],
        params: YahooFinanceTickerFundsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerFundsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-history'],
        params: YahooFinanceTickerHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-history-metadata'],
        params: YahooFinanceTickerHistoryMetadataParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerHistoryMetadataResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-holders'],
        params: YahooFinanceTickerHoldersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerHoldersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-info'],
        params: YahooFinanceTickerInfoParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerInfoResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-isin'],
        params: YahooFinanceTickerIsinParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerIsinResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-news'],
        params: YahooFinanceTickerNewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-options'],
        params: YahooFinanceTickerOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-options-expiration'],
        params: YahooFinanceTickerOptionsExpirationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerOptionsExpirationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-quote'],
        params: YahooFinanceTickerQuoteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerQuoteResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-sec-filings'],
        params: YahooFinanceTickerSecFilingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerSecFilingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-shares'],
        params: YahooFinanceTickerSharesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerSharesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-shares-full'],
        params: YahooFinanceTickerSharesFullParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerSharesFullResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-splits'],
        params: YahooFinanceTickerSplitsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerSplitsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-sustainability'],
        params: YahooFinanceTickerSustainabilityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerSustainabilityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-ticker-valuation'],
        params: YahooFinanceTickerValuationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerValuationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-finance-trending'],
        params: YahooFinanceTrendingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTrendingResponse: ...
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
        operation_id: Literal['yahoo-finance-calendars'],
        params: YahooFinanceCalendarsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceCalendarsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-calendar'],
        params: YahooFinanceCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-download'],
        params: YahooFinanceDownloadParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceDownloadResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-industries'],
        params: YahooFinanceIndustriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceIndustriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-industry'],
        params: YahooFinanceIndustryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceIndustryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-lookup'],
        params: YahooFinanceLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceLookupResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-market-status'],
        params: YahooFinanceMarketStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceMarketStatusResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-market-summary'],
        params: YahooFinanceMarketSummaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceMarketSummaryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-screener-custom'],
        params: YahooFinanceScreenerCustomParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceScreenerCustomResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-screener'],
        params: YahooFinanceScreenerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceScreenerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-screeners'],
        params: YahooFinanceScreenersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceScreenersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-search'],
        params: YahooFinanceSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-sectors'],
        params: YahooFinanceSectorsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceSectorsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-sector'],
        params: YahooFinanceSectorParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceSectorResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-actions'],
        params: YahooFinanceTickerActionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerActionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-analysts'],
        params: YahooFinanceTickerAnalystsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerAnalystsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-calendar'],
        params: YahooFinanceTickerCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-capital-gains'],
        params: YahooFinanceTickerCapitalGainsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerCapitalGainsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-dividends'],
        params: YahooFinanceTickerDividendsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerDividendsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-earnings'],
        params: YahooFinanceTickerEarningsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerEarningsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-earnings-dates'],
        params: YahooFinanceTickerEarningsDatesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerEarningsDatesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-financials'],
        params: YahooFinanceTickerFinancialsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerFinancialsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-funds'],
        params: YahooFinanceTickerFundsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerFundsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-history'],
        params: YahooFinanceTickerHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-history-metadata'],
        params: YahooFinanceTickerHistoryMetadataParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerHistoryMetadataResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-holders'],
        params: YahooFinanceTickerHoldersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerHoldersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-info'],
        params: YahooFinanceTickerInfoParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerInfoResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-isin'],
        params: YahooFinanceTickerIsinParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerIsinResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-news'],
        params: YahooFinanceTickerNewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-options'],
        params: YahooFinanceTickerOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-options-expiration'],
        params: YahooFinanceTickerOptionsExpirationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerOptionsExpirationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-quote'],
        params: YahooFinanceTickerQuoteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerQuoteResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-sec-filings'],
        params: YahooFinanceTickerSecFilingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerSecFilingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-shares'],
        params: YahooFinanceTickerSharesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerSharesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-shares-full'],
        params: YahooFinanceTickerSharesFullParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerSharesFullResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-splits'],
        params: YahooFinanceTickerSplitsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerSplitsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-sustainability'],
        params: YahooFinanceTickerSustainabilityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerSustainabilityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-ticker-valuation'],
        params: YahooFinanceTickerValuationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTickerValuationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-finance-trending'],
        params: YahooFinanceTrendingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooFinanceTrendingResponse: ...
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

class YahooFinanceClient(CrawloraClient):
    def __enter__(self) -> YahooFinanceClient: ...
    @overload
    def calendars(self, **params: Unpack[YahooFinanceCalendarsStreamParams]) -> BinaryIO: ...
    @overload
    def calendars(self, **params: Unpack[YahooFinanceCalendarsTextResponseParams]) -> str: ...
    @overload
    def calendars(self, **params: Unpack[YahooFinanceCalendarsDefaultParams]) -> YahooFinanceCalendarsResponse: ...
    @overload
    def calendar(self, **params: Unpack[YahooFinanceCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def calendar(self, **params: Unpack[YahooFinanceCalendarTextResponseParams]) -> str: ...
    @overload
    def calendar(self, **params: Unpack[YahooFinanceCalendarDefaultParams]) -> YahooFinanceCalendarResponse: ...
    @overload
    def download(self, **params: Unpack[YahooFinanceDownloadStreamParams]) -> BinaryIO: ...
    @overload
    def download(self, **params: Unpack[YahooFinanceDownloadTextResponseParams]) -> str: ...
    @overload
    def download(self, **params: Unpack[YahooFinanceDownloadDefaultParams]) -> YahooFinanceDownloadResponse: ...
    @overload
    def industries(self, **params: Unpack[YahooFinanceIndustriesStreamParams]) -> BinaryIO: ...
    @overload
    def industries(self, **params: Unpack[YahooFinanceIndustriesTextResponseParams]) -> str: ...
    @overload
    def industries(self, **params: Unpack[YahooFinanceIndustriesDefaultParams]) -> YahooFinanceIndustriesResponse: ...
    @overload
    def industry(self, **params: Unpack[YahooFinanceIndustryStreamParams]) -> BinaryIO: ...
    @overload
    def industry(self, **params: Unpack[YahooFinanceIndustryTextResponseParams]) -> str: ...
    @overload
    def industry(self, **params: Unpack[YahooFinanceIndustryDefaultParams]) -> YahooFinanceIndustryResponse: ...
    @overload
    def lookup(self, **params: Unpack[YahooFinanceLookupStreamParams]) -> BinaryIO: ...
    @overload
    def lookup(self, **params: Unpack[YahooFinanceLookupTextResponseParams]) -> str: ...
    @overload
    def lookup(self, **params: Unpack[YahooFinanceLookupDefaultParams]) -> YahooFinanceLookupResponse: ...
    @overload
    def market_status(self, **params: Unpack[YahooFinanceMarketStatusStreamParams]) -> BinaryIO: ...
    @overload
    def market_status(self, **params: Unpack[YahooFinanceMarketStatusTextResponseParams]) -> str: ...
    @overload
    def market_status(self, **params: Unpack[YahooFinanceMarketStatusDefaultParams]) -> YahooFinanceMarketStatusResponse: ...
    @overload
    def market_summary(self, **params: Unpack[YahooFinanceMarketSummaryStreamParams]) -> BinaryIO: ...
    @overload
    def market_summary(self, **params: Unpack[YahooFinanceMarketSummaryTextResponseParams]) -> str: ...
    @overload
    def market_summary(self, **params: Unpack[YahooFinanceMarketSummaryDefaultParams]) -> YahooFinanceMarketSummaryResponse: ...
    @overload
    def screener_custom(self, **params: Unpack[YahooFinanceScreenerCustomStreamParams]) -> BinaryIO: ...
    @overload
    def screener_custom(self, **params: Unpack[YahooFinanceScreenerCustomTextResponseParams]) -> str: ...
    @overload
    def screener_custom(self, **params: Unpack[YahooFinanceScreenerCustomDefaultParams]) -> YahooFinanceScreenerCustomResponse: ...
    @overload
    def screener(self, **params: Unpack[YahooFinanceScreenerStreamParams]) -> BinaryIO: ...
    @overload
    def screener(self, **params: Unpack[YahooFinanceScreenerTextResponseParams]) -> str: ...
    @overload
    def screener(self, **params: Unpack[YahooFinanceScreenerDefaultParams]) -> YahooFinanceScreenerResponse: ...
    @overload
    def screeners(self, **params: Unpack[YahooFinanceScreenersStreamParams]) -> BinaryIO: ...
    @overload
    def screeners(self, **params: Unpack[YahooFinanceScreenersTextResponseParams]) -> str: ...
    @overload
    def screeners(self, **params: Unpack[YahooFinanceScreenersDefaultParams]) -> YahooFinanceScreenersResponse: ...
    @overload
    def search(self, **params: Unpack[YahooFinanceSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[YahooFinanceSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[YahooFinanceSearchDefaultParams]) -> YahooFinanceSearchResponse: ...
    @overload
    def sectors(self, **params: Unpack[YahooFinanceSectorsStreamParams]) -> BinaryIO: ...
    @overload
    def sectors(self, **params: Unpack[YahooFinanceSectorsTextResponseParams]) -> str: ...
    @overload
    def sectors(self, **params: Unpack[YahooFinanceSectorsDefaultParams]) -> YahooFinanceSectorsResponse: ...
    @overload
    def sector(self, **params: Unpack[YahooFinanceSectorStreamParams]) -> BinaryIO: ...
    @overload
    def sector(self, **params: Unpack[YahooFinanceSectorTextResponseParams]) -> str: ...
    @overload
    def sector(self, **params: Unpack[YahooFinanceSectorDefaultParams]) -> YahooFinanceSectorResponse: ...
    @overload
    def ticker_actions(self, **params: Unpack[YahooFinanceTickerActionsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_actions(self, **params: Unpack[YahooFinanceTickerActionsTextResponseParams]) -> str: ...
    @overload
    def ticker_actions(self, **params: Unpack[YahooFinanceTickerActionsDefaultParams]) -> YahooFinanceTickerActionsResponse: ...
    @overload
    def ticker_analysts(self, **params: Unpack[YahooFinanceTickerAnalystsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_analysts(self, **params: Unpack[YahooFinanceTickerAnalystsTextResponseParams]) -> str: ...
    @overload
    def ticker_analysts(self, **params: Unpack[YahooFinanceTickerAnalystsDefaultParams]) -> YahooFinanceTickerAnalystsResponse: ...
    @overload
    def ticker_calendar(self, **params: Unpack[YahooFinanceTickerCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_calendar(self, **params: Unpack[YahooFinanceTickerCalendarTextResponseParams]) -> str: ...
    @overload
    def ticker_calendar(self, **params: Unpack[YahooFinanceTickerCalendarDefaultParams]) -> YahooFinanceTickerCalendarResponse: ...
    @overload
    def ticker_capital_gains(self, **params: Unpack[YahooFinanceTickerCapitalGainsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_capital_gains(self, **params: Unpack[YahooFinanceTickerCapitalGainsTextResponseParams]) -> str: ...
    @overload
    def ticker_capital_gains(self, **params: Unpack[YahooFinanceTickerCapitalGainsDefaultParams]) -> YahooFinanceTickerCapitalGainsResponse: ...
    @overload
    def ticker_dividends(self, **params: Unpack[YahooFinanceTickerDividendsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_dividends(self, **params: Unpack[YahooFinanceTickerDividendsTextResponseParams]) -> str: ...
    @overload
    def ticker_dividends(self, **params: Unpack[YahooFinanceTickerDividendsDefaultParams]) -> YahooFinanceTickerDividendsResponse: ...
    @overload
    def ticker_earnings(self, **params: Unpack[YahooFinanceTickerEarningsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_earnings(self, **params: Unpack[YahooFinanceTickerEarningsTextResponseParams]) -> str: ...
    @overload
    def ticker_earnings(self, **params: Unpack[YahooFinanceTickerEarningsDefaultParams]) -> YahooFinanceTickerEarningsResponse: ...
    @overload
    def ticker_earnings_dates(self, **params: Unpack[YahooFinanceTickerEarningsDatesStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_earnings_dates(self, **params: Unpack[YahooFinanceTickerEarningsDatesTextResponseParams]) -> str: ...
    @overload
    def ticker_earnings_dates(self, **params: Unpack[YahooFinanceTickerEarningsDatesDefaultParams]) -> YahooFinanceTickerEarningsDatesResponse: ...
    @overload
    def ticker_financials(self, **params: Unpack[YahooFinanceTickerFinancialsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_financials(self, **params: Unpack[YahooFinanceTickerFinancialsTextResponseParams]) -> str: ...
    @overload
    def ticker_financials(self, **params: Unpack[YahooFinanceTickerFinancialsDefaultParams]) -> YahooFinanceTickerFinancialsResponse: ...
    @overload
    def ticker_funds(self, **params: Unpack[YahooFinanceTickerFundsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_funds(self, **params: Unpack[YahooFinanceTickerFundsTextResponseParams]) -> str: ...
    @overload
    def ticker_funds(self, **params: Unpack[YahooFinanceTickerFundsDefaultParams]) -> YahooFinanceTickerFundsResponse: ...
    @overload
    def ticker_history(self, **params: Unpack[YahooFinanceTickerHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_history(self, **params: Unpack[YahooFinanceTickerHistoryTextResponseParams]) -> str: ...
    @overload
    def ticker_history(self, **params: Unpack[YahooFinanceTickerHistoryDefaultParams]) -> YahooFinanceTickerHistoryResponse: ...
    @overload
    def ticker_history_metadata(self, **params: Unpack[YahooFinanceTickerHistoryMetadataStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_history_metadata(self, **params: Unpack[YahooFinanceTickerHistoryMetadataTextResponseParams]) -> str: ...
    @overload
    def ticker_history_metadata(self, **params: Unpack[YahooFinanceTickerHistoryMetadataDefaultParams]) -> YahooFinanceTickerHistoryMetadataResponse: ...
    @overload
    def ticker_holders(self, **params: Unpack[YahooFinanceTickerHoldersStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_holders(self, **params: Unpack[YahooFinanceTickerHoldersTextResponseParams]) -> str: ...
    @overload
    def ticker_holders(self, **params: Unpack[YahooFinanceTickerHoldersDefaultParams]) -> YahooFinanceTickerHoldersResponse: ...
    @overload
    def ticker_info(self, **params: Unpack[YahooFinanceTickerInfoStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_info(self, **params: Unpack[YahooFinanceTickerInfoTextResponseParams]) -> str: ...
    @overload
    def ticker_info(self, **params: Unpack[YahooFinanceTickerInfoDefaultParams]) -> YahooFinanceTickerInfoResponse: ...
    @overload
    def ticker_isin(self, **params: Unpack[YahooFinanceTickerIsinStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_isin(self, **params: Unpack[YahooFinanceTickerIsinTextResponseParams]) -> str: ...
    @overload
    def ticker_isin(self, **params: Unpack[YahooFinanceTickerIsinDefaultParams]) -> YahooFinanceTickerIsinResponse: ...
    @overload
    def ticker_news(self, **params: Unpack[YahooFinanceTickerNewsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_news(self, **params: Unpack[YahooFinanceTickerNewsTextResponseParams]) -> str: ...
    @overload
    def ticker_news(self, **params: Unpack[YahooFinanceTickerNewsDefaultParams]) -> YahooFinanceTickerNewsResponse: ...
    @overload
    def ticker_options(self, **params: Unpack[YahooFinanceTickerOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_options(self, **params: Unpack[YahooFinanceTickerOptionsTextResponseParams]) -> str: ...
    @overload
    def ticker_options(self, **params: Unpack[YahooFinanceTickerOptionsDefaultParams]) -> YahooFinanceTickerOptionsResponse: ...
    @overload
    def ticker_options_expiration(self, **params: Unpack[YahooFinanceTickerOptionsExpirationStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_options_expiration(self, **params: Unpack[YahooFinanceTickerOptionsExpirationTextResponseParams]) -> str: ...
    @overload
    def ticker_options_expiration(self, **params: Unpack[YahooFinanceTickerOptionsExpirationDefaultParams]) -> YahooFinanceTickerOptionsExpirationResponse: ...
    @overload
    def ticker_quote(self, **params: Unpack[YahooFinanceTickerQuoteStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_quote(self, **params: Unpack[YahooFinanceTickerQuoteTextResponseParams]) -> str: ...
    @overload
    def ticker_quote(self, **params: Unpack[YahooFinanceTickerQuoteDefaultParams]) -> YahooFinanceTickerQuoteResponse: ...
    @overload
    def ticker_sec_filings(self, **params: Unpack[YahooFinanceTickerSecFilingsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_sec_filings(self, **params: Unpack[YahooFinanceTickerSecFilingsTextResponseParams]) -> str: ...
    @overload
    def ticker_sec_filings(self, **params: Unpack[YahooFinanceTickerSecFilingsDefaultParams]) -> YahooFinanceTickerSecFilingsResponse: ...
    @overload
    def ticker_shares(self, **params: Unpack[YahooFinanceTickerSharesStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_shares(self, **params: Unpack[YahooFinanceTickerSharesTextResponseParams]) -> str: ...
    @overload
    def ticker_shares(self, **params: Unpack[YahooFinanceTickerSharesDefaultParams]) -> YahooFinanceTickerSharesResponse: ...
    @overload
    def ticker_shares_full(self, **params: Unpack[YahooFinanceTickerSharesFullStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_shares_full(self, **params: Unpack[YahooFinanceTickerSharesFullTextResponseParams]) -> str: ...
    @overload
    def ticker_shares_full(self, **params: Unpack[YahooFinanceTickerSharesFullDefaultParams]) -> YahooFinanceTickerSharesFullResponse: ...
    @overload
    def ticker_splits(self, **params: Unpack[YahooFinanceTickerSplitsStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_splits(self, **params: Unpack[YahooFinanceTickerSplitsTextResponseParams]) -> str: ...
    @overload
    def ticker_splits(self, **params: Unpack[YahooFinanceTickerSplitsDefaultParams]) -> YahooFinanceTickerSplitsResponse: ...
    @overload
    def ticker_sustainability(self, **params: Unpack[YahooFinanceTickerSustainabilityStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_sustainability(self, **params: Unpack[YahooFinanceTickerSustainabilityTextResponseParams]) -> str: ...
    @overload
    def ticker_sustainability(self, **params: Unpack[YahooFinanceTickerSustainabilityDefaultParams]) -> YahooFinanceTickerSustainabilityResponse: ...
    @overload
    def ticker_valuation(self, **params: Unpack[YahooFinanceTickerValuationStreamParams]) -> BinaryIO: ...
    @overload
    def ticker_valuation(self, **params: Unpack[YahooFinanceTickerValuationTextResponseParams]) -> str: ...
    @overload
    def ticker_valuation(self, **params: Unpack[YahooFinanceTickerValuationDefaultParams]) -> YahooFinanceTickerValuationResponse: ...
    @overload
    def trending(self, **params: Unpack[YahooFinanceTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def trending(self, **params: Unpack[YahooFinanceTrendingTextResponseParams]) -> str: ...
    @overload
    def trending(self, **params: Unpack[YahooFinanceTrendingDefaultParams]) -> YahooFinanceTrendingResponse: ...

class AsyncYahooFinanceClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncYahooFinanceClient: ...
    yahoo_finance: _AsyncYahooFinanceGroup
    @overload
    async def calendars(self, **params: Unpack[YahooFinanceCalendarsStreamParams]) -> BinaryIO: ...
    @overload
    async def calendars(self, **params: Unpack[YahooFinanceCalendarsTextResponseParams]) -> str: ...
    @overload
    async def calendars(self, **params: Unpack[YahooFinanceCalendarsDefaultParams]) -> YahooFinanceCalendarsResponse: ...
    @overload
    async def calendar(self, **params: Unpack[YahooFinanceCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar(self, **params: Unpack[YahooFinanceCalendarTextResponseParams]) -> str: ...
    @overload
    async def calendar(self, **params: Unpack[YahooFinanceCalendarDefaultParams]) -> YahooFinanceCalendarResponse: ...
    @overload
    async def download(self, **params: Unpack[YahooFinanceDownloadStreamParams]) -> BinaryIO: ...
    @overload
    async def download(self, **params: Unpack[YahooFinanceDownloadTextResponseParams]) -> str: ...
    @overload
    async def download(self, **params: Unpack[YahooFinanceDownloadDefaultParams]) -> YahooFinanceDownloadResponse: ...
    @overload
    async def industries(self, **params: Unpack[YahooFinanceIndustriesStreamParams]) -> BinaryIO: ...
    @overload
    async def industries(self, **params: Unpack[YahooFinanceIndustriesTextResponseParams]) -> str: ...
    @overload
    async def industries(self, **params: Unpack[YahooFinanceIndustriesDefaultParams]) -> YahooFinanceIndustriesResponse: ...
    @overload
    async def industry(self, **params: Unpack[YahooFinanceIndustryStreamParams]) -> BinaryIO: ...
    @overload
    async def industry(self, **params: Unpack[YahooFinanceIndustryTextResponseParams]) -> str: ...
    @overload
    async def industry(self, **params: Unpack[YahooFinanceIndustryDefaultParams]) -> YahooFinanceIndustryResponse: ...
    @overload
    async def lookup(self, **params: Unpack[YahooFinanceLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def lookup(self, **params: Unpack[YahooFinanceLookupTextResponseParams]) -> str: ...
    @overload
    async def lookup(self, **params: Unpack[YahooFinanceLookupDefaultParams]) -> YahooFinanceLookupResponse: ...
    @overload
    async def market_status(self, **params: Unpack[YahooFinanceMarketStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def market_status(self, **params: Unpack[YahooFinanceMarketStatusTextResponseParams]) -> str: ...
    @overload
    async def market_status(self, **params: Unpack[YahooFinanceMarketStatusDefaultParams]) -> YahooFinanceMarketStatusResponse: ...
    @overload
    async def market_summary(self, **params: Unpack[YahooFinanceMarketSummaryStreamParams]) -> BinaryIO: ...
    @overload
    async def market_summary(self, **params: Unpack[YahooFinanceMarketSummaryTextResponseParams]) -> str: ...
    @overload
    async def market_summary(self, **params: Unpack[YahooFinanceMarketSummaryDefaultParams]) -> YahooFinanceMarketSummaryResponse: ...
    @overload
    async def screener_custom(self, **params: Unpack[YahooFinanceScreenerCustomStreamParams]) -> BinaryIO: ...
    @overload
    async def screener_custom(self, **params: Unpack[YahooFinanceScreenerCustomTextResponseParams]) -> str: ...
    @overload
    async def screener_custom(self, **params: Unpack[YahooFinanceScreenerCustomDefaultParams]) -> YahooFinanceScreenerCustomResponse: ...
    @overload
    async def screener(self, **params: Unpack[YahooFinanceScreenerStreamParams]) -> BinaryIO: ...
    @overload
    async def screener(self, **params: Unpack[YahooFinanceScreenerTextResponseParams]) -> str: ...
    @overload
    async def screener(self, **params: Unpack[YahooFinanceScreenerDefaultParams]) -> YahooFinanceScreenerResponse: ...
    @overload
    async def screeners(self, **params: Unpack[YahooFinanceScreenersStreamParams]) -> BinaryIO: ...
    @overload
    async def screeners(self, **params: Unpack[YahooFinanceScreenersTextResponseParams]) -> str: ...
    @overload
    async def screeners(self, **params: Unpack[YahooFinanceScreenersDefaultParams]) -> YahooFinanceScreenersResponse: ...
    @overload
    async def search(self, **params: Unpack[YahooFinanceSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[YahooFinanceSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[YahooFinanceSearchDefaultParams]) -> YahooFinanceSearchResponse: ...
    @overload
    async def sectors(self, **params: Unpack[YahooFinanceSectorsStreamParams]) -> BinaryIO: ...
    @overload
    async def sectors(self, **params: Unpack[YahooFinanceSectorsTextResponseParams]) -> str: ...
    @overload
    async def sectors(self, **params: Unpack[YahooFinanceSectorsDefaultParams]) -> YahooFinanceSectorsResponse: ...
    @overload
    async def sector(self, **params: Unpack[YahooFinanceSectorStreamParams]) -> BinaryIO: ...
    @overload
    async def sector(self, **params: Unpack[YahooFinanceSectorTextResponseParams]) -> str: ...
    @overload
    async def sector(self, **params: Unpack[YahooFinanceSectorDefaultParams]) -> YahooFinanceSectorResponse: ...
    @overload
    async def ticker_actions(self, **params: Unpack[YahooFinanceTickerActionsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_actions(self, **params: Unpack[YahooFinanceTickerActionsTextResponseParams]) -> str: ...
    @overload
    async def ticker_actions(self, **params: Unpack[YahooFinanceTickerActionsDefaultParams]) -> YahooFinanceTickerActionsResponse: ...
    @overload
    async def ticker_analysts(self, **params: Unpack[YahooFinanceTickerAnalystsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_analysts(self, **params: Unpack[YahooFinanceTickerAnalystsTextResponseParams]) -> str: ...
    @overload
    async def ticker_analysts(self, **params: Unpack[YahooFinanceTickerAnalystsDefaultParams]) -> YahooFinanceTickerAnalystsResponse: ...
    @overload
    async def ticker_calendar(self, **params: Unpack[YahooFinanceTickerCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_calendar(self, **params: Unpack[YahooFinanceTickerCalendarTextResponseParams]) -> str: ...
    @overload
    async def ticker_calendar(self, **params: Unpack[YahooFinanceTickerCalendarDefaultParams]) -> YahooFinanceTickerCalendarResponse: ...
    @overload
    async def ticker_capital_gains(self, **params: Unpack[YahooFinanceTickerCapitalGainsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_capital_gains(self, **params: Unpack[YahooFinanceTickerCapitalGainsTextResponseParams]) -> str: ...
    @overload
    async def ticker_capital_gains(self, **params: Unpack[YahooFinanceTickerCapitalGainsDefaultParams]) -> YahooFinanceTickerCapitalGainsResponse: ...
    @overload
    async def ticker_dividends(self, **params: Unpack[YahooFinanceTickerDividendsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_dividends(self, **params: Unpack[YahooFinanceTickerDividendsTextResponseParams]) -> str: ...
    @overload
    async def ticker_dividends(self, **params: Unpack[YahooFinanceTickerDividendsDefaultParams]) -> YahooFinanceTickerDividendsResponse: ...
    @overload
    async def ticker_earnings(self, **params: Unpack[YahooFinanceTickerEarningsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_earnings(self, **params: Unpack[YahooFinanceTickerEarningsTextResponseParams]) -> str: ...
    @overload
    async def ticker_earnings(self, **params: Unpack[YahooFinanceTickerEarningsDefaultParams]) -> YahooFinanceTickerEarningsResponse: ...
    @overload
    async def ticker_earnings_dates(self, **params: Unpack[YahooFinanceTickerEarningsDatesStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_earnings_dates(self, **params: Unpack[YahooFinanceTickerEarningsDatesTextResponseParams]) -> str: ...
    @overload
    async def ticker_earnings_dates(self, **params: Unpack[YahooFinanceTickerEarningsDatesDefaultParams]) -> YahooFinanceTickerEarningsDatesResponse: ...
    @overload
    async def ticker_financials(self, **params: Unpack[YahooFinanceTickerFinancialsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_financials(self, **params: Unpack[YahooFinanceTickerFinancialsTextResponseParams]) -> str: ...
    @overload
    async def ticker_financials(self, **params: Unpack[YahooFinanceTickerFinancialsDefaultParams]) -> YahooFinanceTickerFinancialsResponse: ...
    @overload
    async def ticker_funds(self, **params: Unpack[YahooFinanceTickerFundsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_funds(self, **params: Unpack[YahooFinanceTickerFundsTextResponseParams]) -> str: ...
    @overload
    async def ticker_funds(self, **params: Unpack[YahooFinanceTickerFundsDefaultParams]) -> YahooFinanceTickerFundsResponse: ...
    @overload
    async def ticker_history(self, **params: Unpack[YahooFinanceTickerHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_history(self, **params: Unpack[YahooFinanceTickerHistoryTextResponseParams]) -> str: ...
    @overload
    async def ticker_history(self, **params: Unpack[YahooFinanceTickerHistoryDefaultParams]) -> YahooFinanceTickerHistoryResponse: ...
    @overload
    async def ticker_history_metadata(self, **params: Unpack[YahooFinanceTickerHistoryMetadataStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_history_metadata(self, **params: Unpack[YahooFinanceTickerHistoryMetadataTextResponseParams]) -> str: ...
    @overload
    async def ticker_history_metadata(self, **params: Unpack[YahooFinanceTickerHistoryMetadataDefaultParams]) -> YahooFinanceTickerHistoryMetadataResponse: ...
    @overload
    async def ticker_holders(self, **params: Unpack[YahooFinanceTickerHoldersStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_holders(self, **params: Unpack[YahooFinanceTickerHoldersTextResponseParams]) -> str: ...
    @overload
    async def ticker_holders(self, **params: Unpack[YahooFinanceTickerHoldersDefaultParams]) -> YahooFinanceTickerHoldersResponse: ...
    @overload
    async def ticker_info(self, **params: Unpack[YahooFinanceTickerInfoStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_info(self, **params: Unpack[YahooFinanceTickerInfoTextResponseParams]) -> str: ...
    @overload
    async def ticker_info(self, **params: Unpack[YahooFinanceTickerInfoDefaultParams]) -> YahooFinanceTickerInfoResponse: ...
    @overload
    async def ticker_isin(self, **params: Unpack[YahooFinanceTickerIsinStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_isin(self, **params: Unpack[YahooFinanceTickerIsinTextResponseParams]) -> str: ...
    @overload
    async def ticker_isin(self, **params: Unpack[YahooFinanceTickerIsinDefaultParams]) -> YahooFinanceTickerIsinResponse: ...
    @overload
    async def ticker_news(self, **params: Unpack[YahooFinanceTickerNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_news(self, **params: Unpack[YahooFinanceTickerNewsTextResponseParams]) -> str: ...
    @overload
    async def ticker_news(self, **params: Unpack[YahooFinanceTickerNewsDefaultParams]) -> YahooFinanceTickerNewsResponse: ...
    @overload
    async def ticker_options(self, **params: Unpack[YahooFinanceTickerOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_options(self, **params: Unpack[YahooFinanceTickerOptionsTextResponseParams]) -> str: ...
    @overload
    async def ticker_options(self, **params: Unpack[YahooFinanceTickerOptionsDefaultParams]) -> YahooFinanceTickerOptionsResponse: ...
    @overload
    async def ticker_options_expiration(self, **params: Unpack[YahooFinanceTickerOptionsExpirationStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_options_expiration(self, **params: Unpack[YahooFinanceTickerOptionsExpirationTextResponseParams]) -> str: ...
    @overload
    async def ticker_options_expiration(self, **params: Unpack[YahooFinanceTickerOptionsExpirationDefaultParams]) -> YahooFinanceTickerOptionsExpirationResponse: ...
    @overload
    async def ticker_quote(self, **params: Unpack[YahooFinanceTickerQuoteStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_quote(self, **params: Unpack[YahooFinanceTickerQuoteTextResponseParams]) -> str: ...
    @overload
    async def ticker_quote(self, **params: Unpack[YahooFinanceTickerQuoteDefaultParams]) -> YahooFinanceTickerQuoteResponse: ...
    @overload
    async def ticker_sec_filings(self, **params: Unpack[YahooFinanceTickerSecFilingsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_sec_filings(self, **params: Unpack[YahooFinanceTickerSecFilingsTextResponseParams]) -> str: ...
    @overload
    async def ticker_sec_filings(self, **params: Unpack[YahooFinanceTickerSecFilingsDefaultParams]) -> YahooFinanceTickerSecFilingsResponse: ...
    @overload
    async def ticker_shares(self, **params: Unpack[YahooFinanceTickerSharesStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_shares(self, **params: Unpack[YahooFinanceTickerSharesTextResponseParams]) -> str: ...
    @overload
    async def ticker_shares(self, **params: Unpack[YahooFinanceTickerSharesDefaultParams]) -> YahooFinanceTickerSharesResponse: ...
    @overload
    async def ticker_shares_full(self, **params: Unpack[YahooFinanceTickerSharesFullStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_shares_full(self, **params: Unpack[YahooFinanceTickerSharesFullTextResponseParams]) -> str: ...
    @overload
    async def ticker_shares_full(self, **params: Unpack[YahooFinanceTickerSharesFullDefaultParams]) -> YahooFinanceTickerSharesFullResponse: ...
    @overload
    async def ticker_splits(self, **params: Unpack[YahooFinanceTickerSplitsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_splits(self, **params: Unpack[YahooFinanceTickerSplitsTextResponseParams]) -> str: ...
    @overload
    async def ticker_splits(self, **params: Unpack[YahooFinanceTickerSplitsDefaultParams]) -> YahooFinanceTickerSplitsResponse: ...
    @overload
    async def ticker_sustainability(self, **params: Unpack[YahooFinanceTickerSustainabilityStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_sustainability(self, **params: Unpack[YahooFinanceTickerSustainabilityTextResponseParams]) -> str: ...
    @overload
    async def ticker_sustainability(self, **params: Unpack[YahooFinanceTickerSustainabilityDefaultParams]) -> YahooFinanceTickerSustainabilityResponse: ...
    @overload
    async def ticker_valuation(self, **params: Unpack[YahooFinanceTickerValuationStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_valuation(self, **params: Unpack[YahooFinanceTickerValuationTextResponseParams]) -> str: ...
    @overload
    async def ticker_valuation(self, **params: Unpack[YahooFinanceTickerValuationDefaultParams]) -> YahooFinanceTickerValuationResponse: ...
    @overload
    async def trending(self, **params: Unpack[YahooFinanceTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def trending(self, **params: Unpack[YahooFinanceTrendingTextResponseParams]) -> str: ...
    @overload
    async def trending(self, **params: Unpack[YahooFinanceTrendingDefaultParams]) -> YahooFinanceTrendingResponse: ...

class _AsyncYahooFinanceGroup:
    @overload
    async def calendars(self, **params: Unpack[YahooFinanceCalendarsStreamParams]) -> BinaryIO: ...
    @overload
    async def calendars(self, **params: Unpack[YahooFinanceCalendarsTextResponseParams]) -> str: ...
    @overload
    async def calendars(self, **params: Unpack[YahooFinanceCalendarsDefaultParams]) -> YahooFinanceCalendarsResponse: ...
    @overload
    async def calendar(self, **params: Unpack[YahooFinanceCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar(self, **params: Unpack[YahooFinanceCalendarTextResponseParams]) -> str: ...
    @overload
    async def calendar(self, **params: Unpack[YahooFinanceCalendarDefaultParams]) -> YahooFinanceCalendarResponse: ...
    @overload
    async def download(self, **params: Unpack[YahooFinanceDownloadStreamParams]) -> BinaryIO: ...
    @overload
    async def download(self, **params: Unpack[YahooFinanceDownloadTextResponseParams]) -> str: ...
    @overload
    async def download(self, **params: Unpack[YahooFinanceDownloadDefaultParams]) -> YahooFinanceDownloadResponse: ...
    @overload
    async def industries(self, **params: Unpack[YahooFinanceIndustriesStreamParams]) -> BinaryIO: ...
    @overload
    async def industries(self, **params: Unpack[YahooFinanceIndustriesTextResponseParams]) -> str: ...
    @overload
    async def industries(self, **params: Unpack[YahooFinanceIndustriesDefaultParams]) -> YahooFinanceIndustriesResponse: ...
    @overload
    async def industry(self, **params: Unpack[YahooFinanceIndustryStreamParams]) -> BinaryIO: ...
    @overload
    async def industry(self, **params: Unpack[YahooFinanceIndustryTextResponseParams]) -> str: ...
    @overload
    async def industry(self, **params: Unpack[YahooFinanceIndustryDefaultParams]) -> YahooFinanceIndustryResponse: ...
    @overload
    async def lookup(self, **params: Unpack[YahooFinanceLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def lookup(self, **params: Unpack[YahooFinanceLookupTextResponseParams]) -> str: ...
    @overload
    async def lookup(self, **params: Unpack[YahooFinanceLookupDefaultParams]) -> YahooFinanceLookupResponse: ...
    @overload
    async def market_status(self, **params: Unpack[YahooFinanceMarketStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def market_status(self, **params: Unpack[YahooFinanceMarketStatusTextResponseParams]) -> str: ...
    @overload
    async def market_status(self, **params: Unpack[YahooFinanceMarketStatusDefaultParams]) -> YahooFinanceMarketStatusResponse: ...
    @overload
    async def market_summary(self, **params: Unpack[YahooFinanceMarketSummaryStreamParams]) -> BinaryIO: ...
    @overload
    async def market_summary(self, **params: Unpack[YahooFinanceMarketSummaryTextResponseParams]) -> str: ...
    @overload
    async def market_summary(self, **params: Unpack[YahooFinanceMarketSummaryDefaultParams]) -> YahooFinanceMarketSummaryResponse: ...
    @overload
    async def screener_custom(self, **params: Unpack[YahooFinanceScreenerCustomStreamParams]) -> BinaryIO: ...
    @overload
    async def screener_custom(self, **params: Unpack[YahooFinanceScreenerCustomTextResponseParams]) -> str: ...
    @overload
    async def screener_custom(self, **params: Unpack[YahooFinanceScreenerCustomDefaultParams]) -> YahooFinanceScreenerCustomResponse: ...
    @overload
    async def screener(self, **params: Unpack[YahooFinanceScreenerStreamParams]) -> BinaryIO: ...
    @overload
    async def screener(self, **params: Unpack[YahooFinanceScreenerTextResponseParams]) -> str: ...
    @overload
    async def screener(self, **params: Unpack[YahooFinanceScreenerDefaultParams]) -> YahooFinanceScreenerResponse: ...
    @overload
    async def screeners(self, **params: Unpack[YahooFinanceScreenersStreamParams]) -> BinaryIO: ...
    @overload
    async def screeners(self, **params: Unpack[YahooFinanceScreenersTextResponseParams]) -> str: ...
    @overload
    async def screeners(self, **params: Unpack[YahooFinanceScreenersDefaultParams]) -> YahooFinanceScreenersResponse: ...
    @overload
    async def search(self, **params: Unpack[YahooFinanceSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[YahooFinanceSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[YahooFinanceSearchDefaultParams]) -> YahooFinanceSearchResponse: ...
    @overload
    async def sectors(self, **params: Unpack[YahooFinanceSectorsStreamParams]) -> BinaryIO: ...
    @overload
    async def sectors(self, **params: Unpack[YahooFinanceSectorsTextResponseParams]) -> str: ...
    @overload
    async def sectors(self, **params: Unpack[YahooFinanceSectorsDefaultParams]) -> YahooFinanceSectorsResponse: ...
    @overload
    async def sector(self, **params: Unpack[YahooFinanceSectorStreamParams]) -> BinaryIO: ...
    @overload
    async def sector(self, **params: Unpack[YahooFinanceSectorTextResponseParams]) -> str: ...
    @overload
    async def sector(self, **params: Unpack[YahooFinanceSectorDefaultParams]) -> YahooFinanceSectorResponse: ...
    @overload
    async def ticker_actions(self, **params: Unpack[YahooFinanceTickerActionsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_actions(self, **params: Unpack[YahooFinanceTickerActionsTextResponseParams]) -> str: ...
    @overload
    async def ticker_actions(self, **params: Unpack[YahooFinanceTickerActionsDefaultParams]) -> YahooFinanceTickerActionsResponse: ...
    @overload
    async def ticker_analysts(self, **params: Unpack[YahooFinanceTickerAnalystsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_analysts(self, **params: Unpack[YahooFinanceTickerAnalystsTextResponseParams]) -> str: ...
    @overload
    async def ticker_analysts(self, **params: Unpack[YahooFinanceTickerAnalystsDefaultParams]) -> YahooFinanceTickerAnalystsResponse: ...
    @overload
    async def ticker_calendar(self, **params: Unpack[YahooFinanceTickerCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_calendar(self, **params: Unpack[YahooFinanceTickerCalendarTextResponseParams]) -> str: ...
    @overload
    async def ticker_calendar(self, **params: Unpack[YahooFinanceTickerCalendarDefaultParams]) -> YahooFinanceTickerCalendarResponse: ...
    @overload
    async def ticker_capital_gains(self, **params: Unpack[YahooFinanceTickerCapitalGainsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_capital_gains(self, **params: Unpack[YahooFinanceTickerCapitalGainsTextResponseParams]) -> str: ...
    @overload
    async def ticker_capital_gains(self, **params: Unpack[YahooFinanceTickerCapitalGainsDefaultParams]) -> YahooFinanceTickerCapitalGainsResponse: ...
    @overload
    async def ticker_dividends(self, **params: Unpack[YahooFinanceTickerDividendsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_dividends(self, **params: Unpack[YahooFinanceTickerDividendsTextResponseParams]) -> str: ...
    @overload
    async def ticker_dividends(self, **params: Unpack[YahooFinanceTickerDividendsDefaultParams]) -> YahooFinanceTickerDividendsResponse: ...
    @overload
    async def ticker_earnings(self, **params: Unpack[YahooFinanceTickerEarningsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_earnings(self, **params: Unpack[YahooFinanceTickerEarningsTextResponseParams]) -> str: ...
    @overload
    async def ticker_earnings(self, **params: Unpack[YahooFinanceTickerEarningsDefaultParams]) -> YahooFinanceTickerEarningsResponse: ...
    @overload
    async def ticker_earnings_dates(self, **params: Unpack[YahooFinanceTickerEarningsDatesStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_earnings_dates(self, **params: Unpack[YahooFinanceTickerEarningsDatesTextResponseParams]) -> str: ...
    @overload
    async def ticker_earnings_dates(self, **params: Unpack[YahooFinanceTickerEarningsDatesDefaultParams]) -> YahooFinanceTickerEarningsDatesResponse: ...
    @overload
    async def ticker_financials(self, **params: Unpack[YahooFinanceTickerFinancialsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_financials(self, **params: Unpack[YahooFinanceTickerFinancialsTextResponseParams]) -> str: ...
    @overload
    async def ticker_financials(self, **params: Unpack[YahooFinanceTickerFinancialsDefaultParams]) -> YahooFinanceTickerFinancialsResponse: ...
    @overload
    async def ticker_funds(self, **params: Unpack[YahooFinanceTickerFundsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_funds(self, **params: Unpack[YahooFinanceTickerFundsTextResponseParams]) -> str: ...
    @overload
    async def ticker_funds(self, **params: Unpack[YahooFinanceTickerFundsDefaultParams]) -> YahooFinanceTickerFundsResponse: ...
    @overload
    async def ticker_history(self, **params: Unpack[YahooFinanceTickerHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_history(self, **params: Unpack[YahooFinanceTickerHistoryTextResponseParams]) -> str: ...
    @overload
    async def ticker_history(self, **params: Unpack[YahooFinanceTickerHistoryDefaultParams]) -> YahooFinanceTickerHistoryResponse: ...
    @overload
    async def ticker_history_metadata(self, **params: Unpack[YahooFinanceTickerHistoryMetadataStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_history_metadata(self, **params: Unpack[YahooFinanceTickerHistoryMetadataTextResponseParams]) -> str: ...
    @overload
    async def ticker_history_metadata(self, **params: Unpack[YahooFinanceTickerHistoryMetadataDefaultParams]) -> YahooFinanceTickerHistoryMetadataResponse: ...
    @overload
    async def ticker_holders(self, **params: Unpack[YahooFinanceTickerHoldersStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_holders(self, **params: Unpack[YahooFinanceTickerHoldersTextResponseParams]) -> str: ...
    @overload
    async def ticker_holders(self, **params: Unpack[YahooFinanceTickerHoldersDefaultParams]) -> YahooFinanceTickerHoldersResponse: ...
    @overload
    async def ticker_info(self, **params: Unpack[YahooFinanceTickerInfoStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_info(self, **params: Unpack[YahooFinanceTickerInfoTextResponseParams]) -> str: ...
    @overload
    async def ticker_info(self, **params: Unpack[YahooFinanceTickerInfoDefaultParams]) -> YahooFinanceTickerInfoResponse: ...
    @overload
    async def ticker_isin(self, **params: Unpack[YahooFinanceTickerIsinStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_isin(self, **params: Unpack[YahooFinanceTickerIsinTextResponseParams]) -> str: ...
    @overload
    async def ticker_isin(self, **params: Unpack[YahooFinanceTickerIsinDefaultParams]) -> YahooFinanceTickerIsinResponse: ...
    @overload
    async def ticker_news(self, **params: Unpack[YahooFinanceTickerNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_news(self, **params: Unpack[YahooFinanceTickerNewsTextResponseParams]) -> str: ...
    @overload
    async def ticker_news(self, **params: Unpack[YahooFinanceTickerNewsDefaultParams]) -> YahooFinanceTickerNewsResponse: ...
    @overload
    async def ticker_options(self, **params: Unpack[YahooFinanceTickerOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_options(self, **params: Unpack[YahooFinanceTickerOptionsTextResponseParams]) -> str: ...
    @overload
    async def ticker_options(self, **params: Unpack[YahooFinanceTickerOptionsDefaultParams]) -> YahooFinanceTickerOptionsResponse: ...
    @overload
    async def ticker_options_expiration(self, **params: Unpack[YahooFinanceTickerOptionsExpirationStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_options_expiration(self, **params: Unpack[YahooFinanceTickerOptionsExpirationTextResponseParams]) -> str: ...
    @overload
    async def ticker_options_expiration(self, **params: Unpack[YahooFinanceTickerOptionsExpirationDefaultParams]) -> YahooFinanceTickerOptionsExpirationResponse: ...
    @overload
    async def ticker_quote(self, **params: Unpack[YahooFinanceTickerQuoteStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_quote(self, **params: Unpack[YahooFinanceTickerQuoteTextResponseParams]) -> str: ...
    @overload
    async def ticker_quote(self, **params: Unpack[YahooFinanceTickerQuoteDefaultParams]) -> YahooFinanceTickerQuoteResponse: ...
    @overload
    async def ticker_sec_filings(self, **params: Unpack[YahooFinanceTickerSecFilingsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_sec_filings(self, **params: Unpack[YahooFinanceTickerSecFilingsTextResponseParams]) -> str: ...
    @overload
    async def ticker_sec_filings(self, **params: Unpack[YahooFinanceTickerSecFilingsDefaultParams]) -> YahooFinanceTickerSecFilingsResponse: ...
    @overload
    async def ticker_shares(self, **params: Unpack[YahooFinanceTickerSharesStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_shares(self, **params: Unpack[YahooFinanceTickerSharesTextResponseParams]) -> str: ...
    @overload
    async def ticker_shares(self, **params: Unpack[YahooFinanceTickerSharesDefaultParams]) -> YahooFinanceTickerSharesResponse: ...
    @overload
    async def ticker_shares_full(self, **params: Unpack[YahooFinanceTickerSharesFullStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_shares_full(self, **params: Unpack[YahooFinanceTickerSharesFullTextResponseParams]) -> str: ...
    @overload
    async def ticker_shares_full(self, **params: Unpack[YahooFinanceTickerSharesFullDefaultParams]) -> YahooFinanceTickerSharesFullResponse: ...
    @overload
    async def ticker_splits(self, **params: Unpack[YahooFinanceTickerSplitsStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_splits(self, **params: Unpack[YahooFinanceTickerSplitsTextResponseParams]) -> str: ...
    @overload
    async def ticker_splits(self, **params: Unpack[YahooFinanceTickerSplitsDefaultParams]) -> YahooFinanceTickerSplitsResponse: ...
    @overload
    async def ticker_sustainability(self, **params: Unpack[YahooFinanceTickerSustainabilityStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_sustainability(self, **params: Unpack[YahooFinanceTickerSustainabilityTextResponseParams]) -> str: ...
    @overload
    async def ticker_sustainability(self, **params: Unpack[YahooFinanceTickerSustainabilityDefaultParams]) -> YahooFinanceTickerSustainabilityResponse: ...
    @overload
    async def ticker_valuation(self, **params: Unpack[YahooFinanceTickerValuationStreamParams]) -> BinaryIO: ...
    @overload
    async def ticker_valuation(self, **params: Unpack[YahooFinanceTickerValuationTextResponseParams]) -> str: ...
    @overload
    async def ticker_valuation(self, **params: Unpack[YahooFinanceTickerValuationDefaultParams]) -> YahooFinanceTickerValuationResponse: ...
    @overload
    async def trending(self, **params: Unpack[YahooFinanceTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def trending(self, **params: Unpack[YahooFinanceTrendingTextResponseParams]) -> str: ...
    @overload
    async def trending(self, **params: Unpack[YahooFinanceTrendingDefaultParams]) -> YahooFinanceTrendingResponse: ...

YahooFinanceCalendarsDefaultParams = TypedDict('YahooFinanceCalendarsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooFinanceCalendarsTextResponseParams = TypedDict('YahooFinanceCalendarsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooFinanceCalendarsStreamParams = TypedDict('YahooFinanceCalendarsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooFinanceCalendarDefaultParams = TypedDict('YahooFinanceCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['earnings', 'ipo', 'economic-events', 'splits']],
    'start': NotRequired[str],
    'end': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'market_cap': NotRequired[float],
    'filter_most_active': NotRequired[bool],
}, total=False)

YahooFinanceCalendarTextResponseParams = TypedDict('YahooFinanceCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['earnings', 'ipo', 'economic-events', 'splits']],
    'start': NotRequired[str],
    'end': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'market_cap': NotRequired[float],
    'filter_most_active': NotRequired[bool],
}, total=False)

YahooFinanceCalendarStreamParams = TypedDict('YahooFinanceCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['earnings', 'ipo', 'economic-events', 'splits']],
    'start': NotRequired[str],
    'end': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'market_cap': NotRequired[float],
    'filter_most_active': NotRequired[bool],
}, total=False)

YahooFinanceDownloadDefaultParams = TypedDict('YahooFinanceDownloadDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'request': Required[YahooFinanceDownloadBody],
}, total=False)

YahooFinanceDownloadTextResponseParams = TypedDict('YahooFinanceDownloadTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'request': Required[YahooFinanceDownloadBody],
}, total=False)

YahooFinanceDownloadStreamParams = TypedDict('YahooFinanceDownloadStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'request': Required[YahooFinanceDownloadBody],
}, total=False)

YahooFinanceIndustriesDefaultParams = TypedDict('YahooFinanceIndustriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooFinanceIndustriesTextResponseParams = TypedDict('YahooFinanceIndustriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooFinanceIndustriesStreamParams = TypedDict('YahooFinanceIndustriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooFinanceIndustryDefaultParams = TypedDict('YahooFinanceIndustryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'key': Required[str],
}, total=False)

YahooFinanceIndustryTextResponseParams = TypedDict('YahooFinanceIndustryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'key': Required[str],
}, total=False)

YahooFinanceIndustryStreamParams = TypedDict('YahooFinanceIndustryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'key': Required[str],
}, total=False)

YahooFinanceLookupDefaultParams = TypedDict('YahooFinanceLookupDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'type': NotRequired[Literal['all', 'equity', 'etf', 'mutualfund', 'index', 'future', 'currency', 'cryptocurrency']],
    'count': NotRequired[int],
    'start': NotRequired[int],
}, total=False)

YahooFinanceLookupTextResponseParams = TypedDict('YahooFinanceLookupTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'type': NotRequired[Literal['all', 'equity', 'etf', 'mutualfund', 'index', 'future', 'currency', 'cryptocurrency']],
    'count': NotRequired[int],
    'start': NotRequired[int],
}, total=False)

YahooFinanceLookupStreamParams = TypedDict('YahooFinanceLookupStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'type': NotRequired[Literal['all', 'equity', 'etf', 'mutualfund', 'index', 'future', 'currency', 'cryptocurrency']],
    'count': NotRequired[int],
    'start': NotRequired[int],
}, total=False)

YahooFinanceMarketStatusDefaultParams = TypedDict('YahooFinanceMarketStatusDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'market': Required[str],
}, total=False)

YahooFinanceMarketStatusTextResponseParams = TypedDict('YahooFinanceMarketStatusTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'market': Required[str],
}, total=False)

YahooFinanceMarketStatusStreamParams = TypedDict('YahooFinanceMarketStatusStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'market': Required[str],
}, total=False)

YahooFinanceMarketSummaryDefaultParams = TypedDict('YahooFinanceMarketSummaryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'market': Required[str],
}, total=False)

YahooFinanceMarketSummaryTextResponseParams = TypedDict('YahooFinanceMarketSummaryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'market': Required[str],
}, total=False)

YahooFinanceMarketSummaryStreamParams = TypedDict('YahooFinanceMarketSummaryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'market': Required[str],
}, total=False)

YahooFinanceScreenerCustomDefaultParams = TypedDict('YahooFinanceScreenerCustomDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'request': Required[YahooFinanceScreenerCustomBody],
}, total=False)

YahooFinanceScreenerCustomTextResponseParams = TypedDict('YahooFinanceScreenerCustomTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'request': Required[YahooFinanceScreenerCustomBody],
}, total=False)

YahooFinanceScreenerCustomStreamParams = TypedDict('YahooFinanceScreenerCustomStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'request': Required[YahooFinanceScreenerCustomBody],
}, total=False)

YahooFinanceScreenerDefaultParams = TypedDict('YahooFinanceScreenerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'sort_field': NotRequired[str],
    'sort_asc': NotRequired[bool],
}, total=False)

YahooFinanceScreenerTextResponseParams = TypedDict('YahooFinanceScreenerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'sort_field': NotRequired[str],
    'sort_asc': NotRequired[bool],
}, total=False)

YahooFinanceScreenerStreamParams = TypedDict('YahooFinanceScreenerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'sort_field': NotRequired[str],
    'sort_asc': NotRequired[bool],
}, total=False)

YahooFinanceScreenersDefaultParams = TypedDict('YahooFinanceScreenersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooFinanceScreenersTextResponseParams = TypedDict('YahooFinanceScreenersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooFinanceScreenersStreamParams = TypedDict('YahooFinanceScreenersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooFinanceSearchDefaultParams = TypedDict('YahooFinanceSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'quotes_count': NotRequired[int],
    'news_count': NotRequired[int],
    'lists_count': NotRequired[int],
    'include_research': NotRequired[bool],
    'enable_fuzzy_query': NotRequired[bool],
}, total=False)

YahooFinanceSearchTextResponseParams = TypedDict('YahooFinanceSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'quotes_count': NotRequired[int],
    'news_count': NotRequired[int],
    'lists_count': NotRequired[int],
    'include_research': NotRequired[bool],
    'enable_fuzzy_query': NotRequired[bool],
}, total=False)

YahooFinanceSearchStreamParams = TypedDict('YahooFinanceSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'quotes_count': NotRequired[int],
    'news_count': NotRequired[int],
    'lists_count': NotRequired[int],
    'include_research': NotRequired[bool],
    'enable_fuzzy_query': NotRequired[bool],
}, total=False)

YahooFinanceSectorsDefaultParams = TypedDict('YahooFinanceSectorsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooFinanceSectorsTextResponseParams = TypedDict('YahooFinanceSectorsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooFinanceSectorsStreamParams = TypedDict('YahooFinanceSectorsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooFinanceSectorDefaultParams = TypedDict('YahooFinanceSectorDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'key': Required[str],
}, total=False)

YahooFinanceSectorTextResponseParams = TypedDict('YahooFinanceSectorTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'key': Required[str],
}, total=False)

YahooFinanceSectorStreamParams = TypedDict('YahooFinanceSectorStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'key': Required[str],
}, total=False)

YahooFinanceTickerActionsDefaultParams = TypedDict('YahooFinanceTickerActionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerActionsTextResponseParams = TypedDict('YahooFinanceTickerActionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerActionsStreamParams = TypedDict('YahooFinanceTickerActionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerAnalystsDefaultParams = TypedDict('YahooFinanceTickerAnalystsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerAnalystsTextResponseParams = TypedDict('YahooFinanceTickerAnalystsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerAnalystsStreamParams = TypedDict('YahooFinanceTickerAnalystsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerCalendarDefaultParams = TypedDict('YahooFinanceTickerCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerCalendarTextResponseParams = TypedDict('YahooFinanceTickerCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerCalendarStreamParams = TypedDict('YahooFinanceTickerCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerCapitalGainsDefaultParams = TypedDict('YahooFinanceTickerCapitalGainsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerCapitalGainsTextResponseParams = TypedDict('YahooFinanceTickerCapitalGainsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerCapitalGainsStreamParams = TypedDict('YahooFinanceTickerCapitalGainsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerDividendsDefaultParams = TypedDict('YahooFinanceTickerDividendsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerDividendsTextResponseParams = TypedDict('YahooFinanceTickerDividendsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerDividendsStreamParams = TypedDict('YahooFinanceTickerDividendsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerEarningsDefaultParams = TypedDict('YahooFinanceTickerEarningsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerEarningsTextResponseParams = TypedDict('YahooFinanceTickerEarningsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerEarningsStreamParams = TypedDict('YahooFinanceTickerEarningsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerEarningsDatesDefaultParams = TypedDict('YahooFinanceTickerEarningsDatesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

YahooFinanceTickerEarningsDatesTextResponseParams = TypedDict('YahooFinanceTickerEarningsDatesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

YahooFinanceTickerEarningsDatesStreamParams = TypedDict('YahooFinanceTickerEarningsDatesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

YahooFinanceTickerFinancialsDefaultParams = TypedDict('YahooFinanceTickerFinancialsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
    'statement': NotRequired[Literal['income', 'income-statement', 'balance-sheet', 'balance', 'cash-flow', 'cashflow']],
    'period': NotRequired[Literal['annual', 'quarterly', 'trailing']],
}, total=False)

YahooFinanceTickerFinancialsTextResponseParams = TypedDict('YahooFinanceTickerFinancialsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
    'statement': NotRequired[Literal['income', 'income-statement', 'balance-sheet', 'balance', 'cash-flow', 'cashflow']],
    'period': NotRequired[Literal['annual', 'quarterly', 'trailing']],
}, total=False)

YahooFinanceTickerFinancialsStreamParams = TypedDict('YahooFinanceTickerFinancialsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
    'statement': NotRequired[Literal['income', 'income-statement', 'balance-sheet', 'balance', 'cash-flow', 'cashflow']],
    'period': NotRequired[Literal['annual', 'quarterly', 'trailing']],
}, total=False)

YahooFinanceTickerFundsDefaultParams = TypedDict('YahooFinanceTickerFundsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerFundsTextResponseParams = TypedDict('YahooFinanceTickerFundsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerFundsStreamParams = TypedDict('YahooFinanceTickerFundsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerHistoryDefaultParams = TypedDict('YahooFinanceTickerHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
    'period': NotRequired[str],
    'start': NotRequired[str],
    'end': NotRequired[str],
    'interval': NotRequired[str],
    'include_prepost': NotRequired[bool],
    'include_actions': NotRequired[bool],
    'auto_adjust': NotRequired[bool],
    'back_adjust': NotRequired[bool],
    'keepna': NotRequired[bool],
    'rounding': NotRequired[bool],
}, total=False)

YahooFinanceTickerHistoryTextResponseParams = TypedDict('YahooFinanceTickerHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
    'period': NotRequired[str],
    'start': NotRequired[str],
    'end': NotRequired[str],
    'interval': NotRequired[str],
    'include_prepost': NotRequired[bool],
    'include_actions': NotRequired[bool],
    'auto_adjust': NotRequired[bool],
    'back_adjust': NotRequired[bool],
    'keepna': NotRequired[bool],
    'rounding': NotRequired[bool],
}, total=False)

YahooFinanceTickerHistoryStreamParams = TypedDict('YahooFinanceTickerHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
    'period': NotRequired[str],
    'start': NotRequired[str],
    'end': NotRequired[str],
    'interval': NotRequired[str],
    'include_prepost': NotRequired[bool],
    'include_actions': NotRequired[bool],
    'auto_adjust': NotRequired[bool],
    'back_adjust': NotRequired[bool],
    'keepna': NotRequired[bool],
    'rounding': NotRequired[bool],
}, total=False)

YahooFinanceTickerHistoryMetadataDefaultParams = TypedDict('YahooFinanceTickerHistoryMetadataDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerHistoryMetadataTextResponseParams = TypedDict('YahooFinanceTickerHistoryMetadataTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerHistoryMetadataStreamParams = TypedDict('YahooFinanceTickerHistoryMetadataStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerHoldersDefaultParams = TypedDict('YahooFinanceTickerHoldersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerHoldersTextResponseParams = TypedDict('YahooFinanceTickerHoldersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerHoldersStreamParams = TypedDict('YahooFinanceTickerHoldersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerInfoDefaultParams = TypedDict('YahooFinanceTickerInfoDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerInfoTextResponseParams = TypedDict('YahooFinanceTickerInfoTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerInfoStreamParams = TypedDict('YahooFinanceTickerInfoStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerIsinDefaultParams = TypedDict('YahooFinanceTickerIsinDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerIsinTextResponseParams = TypedDict('YahooFinanceTickerIsinTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerIsinStreamParams = TypedDict('YahooFinanceTickerIsinStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerNewsDefaultParams = TypedDict('YahooFinanceTickerNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
    'count': NotRequired[int],
    'tab': NotRequired[str],
}, total=False)

YahooFinanceTickerNewsTextResponseParams = TypedDict('YahooFinanceTickerNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
    'count': NotRequired[int],
    'tab': NotRequired[str],
}, total=False)

YahooFinanceTickerNewsStreamParams = TypedDict('YahooFinanceTickerNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
    'count': NotRequired[int],
    'tab': NotRequired[str],
}, total=False)

YahooFinanceTickerOptionsDefaultParams = TypedDict('YahooFinanceTickerOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerOptionsTextResponseParams = TypedDict('YahooFinanceTickerOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerOptionsStreamParams = TypedDict('YahooFinanceTickerOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerOptionsExpirationDefaultParams = TypedDict('YahooFinanceTickerOptionsExpirationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
    'expiration': Required[str],
}, total=False)

YahooFinanceTickerOptionsExpirationTextResponseParams = TypedDict('YahooFinanceTickerOptionsExpirationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
    'expiration': Required[str],
}, total=False)

YahooFinanceTickerOptionsExpirationStreamParams = TypedDict('YahooFinanceTickerOptionsExpirationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
    'expiration': Required[str],
}, total=False)

YahooFinanceTickerQuoteDefaultParams = TypedDict('YahooFinanceTickerQuoteDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerQuoteTextResponseParams = TypedDict('YahooFinanceTickerQuoteTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerQuoteStreamParams = TypedDict('YahooFinanceTickerQuoteStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSecFilingsDefaultParams = TypedDict('YahooFinanceTickerSecFilingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSecFilingsTextResponseParams = TypedDict('YahooFinanceTickerSecFilingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSecFilingsStreamParams = TypedDict('YahooFinanceTickerSecFilingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSharesDefaultParams = TypedDict('YahooFinanceTickerSharesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSharesTextResponseParams = TypedDict('YahooFinanceTickerSharesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSharesStreamParams = TypedDict('YahooFinanceTickerSharesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSharesFullDefaultParams = TypedDict('YahooFinanceTickerSharesFullDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
    'start': NotRequired[str],
    'end': NotRequired[str],
}, total=False)

YahooFinanceTickerSharesFullTextResponseParams = TypedDict('YahooFinanceTickerSharesFullTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
    'start': NotRequired[str],
    'end': NotRequired[str],
}, total=False)

YahooFinanceTickerSharesFullStreamParams = TypedDict('YahooFinanceTickerSharesFullStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
    'start': NotRequired[str],
    'end': NotRequired[str],
}, total=False)

YahooFinanceTickerSplitsDefaultParams = TypedDict('YahooFinanceTickerSplitsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSplitsTextResponseParams = TypedDict('YahooFinanceTickerSplitsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSplitsStreamParams = TypedDict('YahooFinanceTickerSplitsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSustainabilityDefaultParams = TypedDict('YahooFinanceTickerSustainabilityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSustainabilityTextResponseParams = TypedDict('YahooFinanceTickerSustainabilityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerSustainabilityStreamParams = TypedDict('YahooFinanceTickerSustainabilityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerValuationDefaultParams = TypedDict('YahooFinanceTickerValuationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerValuationTextResponseParams = TypedDict('YahooFinanceTickerValuationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTickerValuationStreamParams = TypedDict('YahooFinanceTickerValuationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'symbol': Required[str],
}, total=False)

YahooFinanceTrendingDefaultParams = TypedDict('YahooFinanceTrendingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'region': Required[str],
    'count': NotRequired[int],
}, total=False)

YahooFinanceTrendingTextResponseParams = TypedDict('YahooFinanceTrendingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'region': Required[str],
    'count': NotRequired[int],
}, total=False)

YahooFinanceTrendingStreamParams = TypedDict('YahooFinanceTrendingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'region': Required[str],
    'count': NotRequired[int],
}, total=False)
