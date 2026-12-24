"""AIQ-VeriClave-SDK — public client SDK.

A thin, independently maintained client for the AIQ-VeriClave 3.0
proprietary verification core. Communicates over a versioned REST API.
Does NOT import from the private `vericlave3` package.
"""

__version__ = "3.0.0a1"

from vericlave_client.client import VericlaveClient
from vericlave_client.config import ClientConfig
from vericlave_client.exceptions import (
    AuthError,
    NotFoundError,
    PermissionError,
    ServiceUnavailableError,
    ValidationError,
    VericlaveClientError,
)
from vericlave_client.interfaces import IVericlaveClient
from vericlave_client.models import (
    BulkSignoffRequest,
    BulkSignoffResponse,
    EvidenceRecordSummary,
    HealthResponse,
    LoginRequest,
    LoginResponse,
    RunSummary,
    SignoffRequest,
    SignoffResponse,
    TestCaseSummary,
)

__all__ = [
    "__version__",
    "VericlaveClient",
    "ClientConfig",
    "IVericlaveClient",
    "LoginRequest",
    "LoginResponse",
    "HealthResponse",
    "RunSummary",
    "EvidenceRecordSummary",
    "TestCaseSummary",
    "SignoffRequest",
    "SignoffResponse",
    "BulkSignoffRequest",
    "BulkSignoffResponse",
    "VericlaveClientError",
    "AuthError",
    "PermissionError",
    "NotFoundError",
    "ServiceUnavailableError",
    "ValidationError",
]
