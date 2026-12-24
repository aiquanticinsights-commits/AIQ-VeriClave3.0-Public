"""HTTP client for the AIQ-VeriClave 3.0 Core REST API.

A thin client that communicates with the proprietary Core over HTTPS/REST.
Does NOT import from the private `vericlave3` package.
"""

from __future__ import annotations

from typing import Any

import httpx

from vericlave_client.config import ClientConfig
from vericlave_client.exceptions import (
    AuthError,
    ConflictError,
    NotFoundError,
    PermissionError,
    ServiceUnavailableError,
    ServerError,
    UnsupportedApiVersionError,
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
    UnsupportedApiVersion,
)


class VericlaveClient(IVericlaveClient):
    """Thin REST client for the Vericlave Core API."""

    def __init__(self, config: ClientConfig | None = None) -> None:
        self.config = config or ClientConfig.from_env()
        self._session_id: str | None = None
        self._client = httpx.Client(timeout=self.config.timeout)

    # ------------------------------------------------------------------
    # Session management
    # ------------------------------------------------------------------

    @property
    def session_id(self) -> str | None:
        return self._session_id

    def _auth_headers(self) -> dict[str, str]:
        if not self._session_id:
            return {}
        return {"Authorization": f"Bearer {self._session_id}"}

    def clear_session(self) -> None:
        """Clear the stored session (logout)."""
        self._session_id = None

    # ------------------------------------------------------------------
    # Version negotiation
    # ------------------------------------------------------------------

    def _check_api_version(self, response: httpx.Response) -> None:
        """Reject unsupported major API versions; warn on untested ones."""
        core_version = response.headers.get("X-Vericlave-Core-Version")
        if not core_version:
            return
        try:
            major = int(core_version.split(".")[0])
        except (ValueError, IndexError):
            return
        supported_major = 3
        if major != supported_major:
            raise UnsupportedApiVersionError(
                f"Unsupported Core API major version {major}; " f"SDK supports {supported_major}.x",
                status_code=response.status_code,
                detail=str(
                    UnsupportedApiVersion(supported="3.x", actual=core_version).model_dump()
                ),
            )

    # ------------------------------------------------------------------
    # Request helper
    # ------------------------------------------------------------------

    def _request(
        self,
        method: str,
        path: str,
        *,
        json: Any = None,
        auth: bool = True,
    ) -> httpx.Response:
        url = f"{self.config.core_url.rstrip('/')}{path}"
        headers = {}
        if auth:
            headers = self._auth_headers()
        try:
            response = self._client.request(method, url, json=json, headers=headers)
        except httpx.RequestError as exc:
            raise ServiceUnavailableError(
                f"Core unreachable: {exc}",
                status_code=None,
                detail=str(exc),
            ) from exc
        self._check_api_version(response)
        self._raise_for_status(response)
        return response

    @staticmethod
    def _raise_for_status(response: httpx.Response) -> None:
        if response.is_success:
            return
        status = response.status_code
        detail = response.text
        try:
            body = response.json()
            if isinstance(body, dict):
                detail = body.get("detail", detail)
        except Exception:
            pass
        if status == 401:
            raise AuthError(detail or "Authentication failed", status_code=status, detail=detail)
        if status == 403:
            raise PermissionError(detail or "Forbidden", status_code=status, detail=detail)
        if status == 404:
            raise NotFoundError(detail or "Not found", status_code=status, detail=detail)
        if status == 409:
            raise ConflictError(detail or "Conflict", status_code=status, detail=detail)
        if status == 422:
            raise ValidationError(detail or "Validation failed", status_code=status, detail=detail)
        if status == 429:
            raise ServiceUnavailableError(
                detail or "Rate limited", status_code=status, detail=detail
            )
        if status == 503:
            raise ServiceUnavailableError(
                detail or "Service unavailable", status_code=status, detail=detail
            )
        if 500 <= status < 600:
            raise ServerError(detail or "Server error", status_code=status, detail=detail)
        raise VericlaveClientError(detail or f"HTTP {status}", status_code=status, detail=detail)

    # ------------------------------------------------------------------
    # Auth
    # ------------------------------------------------------------------

    def login(self, request: LoginRequest) -> LoginResponse:
        response = self._request("POST", "/auth/login", json=request.model_dump(), auth=False)
        data = LoginResponse.model_validate(response.json())
        self._session_id = data.session_id
        return data

    def health(self) -> HealthResponse:
        response = self._request("GET", "/health", auth=False)
        return HealthResponse.model_validate(response.json())

    # ------------------------------------------------------------------
    # Runs
    # ------------------------------------------------------------------

    def list_runs(self) -> list[RunSummary]:
        response = self._request("GET", "/runs")
        return [RunSummary.model_validate(item) for item in response.json()]

    def get_run(self, run_id: str) -> dict[str, Any]:
        response = self._request("GET", f"/runs/{run_id}")
        return response.json()

    def get_run_report(self, run_id: str) -> dict[str, Any]:
        response = self._request("GET", f"/runs/{run_id}/report")
        return response.json()

    def list_tests(self, run_id: str) -> list[TestCaseSummary]:
        response = self._request("GET", f"/runs/{run_id}/tests")
        return [TestCaseSummary.model_validate(item) for item in response.json()]

    # ------------------------------------------------------------------
    # Evidence
    # ------------------------------------------------------------------

    def list_evidence(self) -> list[EvidenceRecordSummary]:
        response = self._request("GET", "/evidence")
        return [EvidenceRecordSummary.model_validate(item) for item in response.json()]

    def verify_evidence(self) -> bool:
        response = self._request("GET", "/evidence/verify")
        data = response.json()
        return bool(data.get("valid", False))

    def list_evidence_chain(self) -> list[EvidenceRecordSummary]:
        response = self._request("GET", "/evidence/chain")
        return [EvidenceRecordSummary.model_validate(item) for item in response.json()]

    # ------------------------------------------------------------------
    # Coverage
    # ------------------------------------------------------------------

    def get_coverage_summary(self) -> dict[str, Any]:
        response = self._request("GET", "/coverage/summary")
        return response.json()

    # ------------------------------------------------------------------
    # Evidence package export
    # ------------------------------------------------------------------

    def export_package(self, run_id: str) -> bytes:
        response = self._request("GET", f"/package/export?run_id={run_id}")
        return response.content

    # ------------------------------------------------------------------
    # Review / signoff
    # ------------------------------------------------------------------

    def list_review_queue(self) -> list[RunSummary]:
        response = self._request("GET", "/review/queue")
        return [RunSummary.model_validate(item) for item in response.json()]

    def signoff(self, request: SignoffRequest) -> SignoffResponse:
        response = self._request("POST", "/review/signoff", json=request.model_dump())
        return SignoffResponse.model_validate(response.json())

    def bulk_signoff(self, request: BulkSignoffRequest) -> BulkSignoffResponse:
        response = self._request("POST", "/review/bulk-signoff", json=request.model_dump())
        return BulkSignoffResponse.model_validate(response.json())
