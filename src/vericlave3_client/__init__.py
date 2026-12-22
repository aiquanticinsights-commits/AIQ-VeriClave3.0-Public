"""AIQ-VeriClave3-Client — public client SDK."""

__version__ = "3.0.0a1"

from vericlave3_client.api.client import VericlaveClient
from vericlave3_client.config.settings import ClientConfig

__all__ = ["VericlaveClient", "ClientConfig", "__version__"]