"""SDK exceptions mapped from HTTP status codes."""


class VericlaveClientError(Exception):
    """Base exception for SDK errors."""

    def __init__(self, message: str, status_code: int | None = None, detail: str | None = None):
        super().__init__(message)
        self.status_code = status_code
        self.detail = detail


class AuthError(VericlaveClientError):
    """Authentication failure (401)."""


class PermissionError(VericlaveClientError):
    """Insufficient role / project access (403)."""


class NotFoundError(VericlaveClientError):
    """Resource not found (404)."""


class ValidationError(VericlaveClientError):
    """Request or response validation failure (400/422)."""


class ServiceUnavailableError(VericlaveClientError):
    """Core unreachable / fail-closed (503)."""


class UnsupportedApiVersionError(VericlaveClientError):
    """Core API major version outside the supported SDK range."""


class ConflictError(VericlaveClientError):
    """Duplicate or conflict (409)."""


class ServerError(VericlaveClientError):
    """Internal core error (5xx)."""
