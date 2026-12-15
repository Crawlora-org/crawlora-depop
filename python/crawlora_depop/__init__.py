"""Typed Depop client for the Crawlora hosted API."""

from .platform import DepopClient, AsyncDepopClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = DepopClient
AsyncClient = AsyncDepopClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Depop'
PLATFORM = 'depop'
CONTRACT_REVISION = 'sha256:93a3142d73610759e1292dbef6671c9e460fa6d7859669733ed0a3609df9a3c4'

__all__ = [
    "DepopClient", "AsyncDepopClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
