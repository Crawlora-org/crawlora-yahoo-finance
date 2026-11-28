"""Typed Yahoo Finance client for the Crawlora hosted API."""

from .platform import YahooFinanceClient, AsyncYahooFinanceClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = YahooFinanceClient
AsyncClient = AsyncYahooFinanceClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Yahoo Finance'
PLATFORM = 'yahoo-finance'
CONTRACT_REVISION = 'sha256:15b94b9359a7632ce31b3ba0696470955b24473b6cc6365dda108fcbb1829d03'

__all__ = [
    "YahooFinanceClient", "AsyncYahooFinanceClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
