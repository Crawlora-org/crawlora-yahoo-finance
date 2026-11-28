"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class YahooFinanceClient(CrawloraClient):
    """Synchronous Yahoo Finance API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-yahoo-finance-python/0.1.0')
        super().__init__(*args, **kwargs)

    def calendars(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-calendars', params, response_type=response_type, timeout=timeout, headers=headers)

    def calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def download(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-download', params, response_type=response_type, timeout=timeout, headers=headers)

    def industries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-industries', params, response_type=response_type, timeout=timeout, headers=headers)

    def industry(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-industry', params, response_type=response_type, timeout=timeout, headers=headers)

    def lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    def market_status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-market-status', params, response_type=response_type, timeout=timeout, headers=headers)

    def market_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-market-summary', params, response_type=response_type, timeout=timeout, headers=headers)

    def screener_custom(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-screener-custom', params, response_type=response_type, timeout=timeout, headers=headers)

    def screener(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-screener', params, response_type=response_type, timeout=timeout, headers=headers)

    def screeners(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-screeners', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def sectors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-sectors', params, response_type=response_type, timeout=timeout, headers=headers)

    def sector(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-sector', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_actions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-actions', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_analysts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-analysts', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_capital_gains(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-capital-gains', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_dividends(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-dividends', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_earnings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-earnings', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_earnings_dates(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-earnings-dates', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_financials(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-financials', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_funds(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-funds', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_history_metadata(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-history-metadata', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_holders(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-holders', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_info(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-info', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_isin(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-isin', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-news', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_options_expiration(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-options-expiration', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_quote(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-quote', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_sec_filings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-sec-filings', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_shares(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-shares', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_shares_full(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-shares-full', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_splits(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-splits', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_sustainability(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-sustainability', params, response_type=response_type, timeout=timeout, headers=headers)

    def ticker_valuation(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-ticker-valuation', params, response_type=response_type, timeout=timeout, headers=headers)

    def trending(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-finance-trending', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncYahooFinanceClient(AsyncCrawloraClient):
    """Asynchronous Yahoo Finance API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-yahoo-finance-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def calendars(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-calendars', params, response_type=response_type, timeout=timeout, headers=headers)

    async def calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def download(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-download', params, response_type=response_type, timeout=timeout, headers=headers)

    async def industries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-industries', params, response_type=response_type, timeout=timeout, headers=headers)

    async def industry(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-industry', params, response_type=response_type, timeout=timeout, headers=headers)

    async def lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market_status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-market-status', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-market-summary', params, response_type=response_type, timeout=timeout, headers=headers)

    async def screener_custom(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-screener-custom', params, response_type=response_type, timeout=timeout, headers=headers)

    async def screener(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-screener', params, response_type=response_type, timeout=timeout, headers=headers)

    async def screeners(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-screeners', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sectors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-sectors', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sector(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-sector', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_actions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-actions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_analysts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-analysts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_capital_gains(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-capital-gains', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_dividends(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-dividends', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_earnings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-earnings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_earnings_dates(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-earnings-dates', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_financials(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-financials', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_funds(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-funds', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_history_metadata(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-history-metadata', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_holders(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-holders', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_info(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-info', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_isin(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-isin', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-news', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_options_expiration(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-options-expiration', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_quote(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-quote', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_sec_filings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-sec-filings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_shares(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-shares', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_shares_full(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-shares-full', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_splits(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-splits', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_sustainability(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-sustainability', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ticker_valuation(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-ticker-valuation', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trending(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-finance-trending', params, response_type=response_type, timeout=timeout, headers=headers)
