"""Client protocol interface for testing and mocking."""

from __future__ import annotations

from typing import Any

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


class IVericlaveClient:
    """Abstract interface for the Vericlave Core client.

    Implementations communicate with the Core over REST. The interface is
    intentionally decoupled from any transport so it can be mocked in tests
    without a running Core.
    """

    async def login(self, request: LoginRequest) -> LoginResponse:
        """Authenticate and establish a session."""
        raise NotImplementedError

    async def health(self) -> HealthResponse:
        """Check Core health (no authentication required)."""
        raise NotImplementedError

    async def list_runs(self) -> list[RunSummary]:
        """List verification runs for the current project."""
        raise NotImplementedError

    async def get_run(self, run_id: str) -> dict[str, Any]:
        """Get details for a specific run."""
        raise NotImplementedError

    async def get_run_report(self, run_id: str) -> dict[str, Any]:
        """Get the run report (JSON)."""
        raise NotImplementedError

    async def list_tests(self, run_id: str) -> list[TestCaseSummary]:
        """List test case summaries for a run."""
        raise NotImplementedError

    async def list_evidence(self) -> list[EvidenceRecordSummary]:
        """List evidence records."""
        raise NotImplementedError

    async def verify_evidence(self) -> bool:
        """Verify evidence hash-chain integrity. Returns True if valid."""
        raise NotImplementedError

    async def list_evidence_chain(self) -> list[EvidenceRecordSummary]:
        """List ordered evidence chain records."""
        raise NotImplementedError

    async def get_coverage_summary(self) -> dict[str, Any]:
        """Get coverage summary."""
        raise NotImplementedError

    async def export_package(self, run_id: str) -> bytes:
        """Export an evidence package ZIP for a run."""
        raise NotImplementedError

    async def list_review_queue(self) -> list[RunSummary]:
        """List pending signoff items."""
        raise NotImplementedError

    async def signoff(self, request: SignoffRequest) -> SignoffResponse:
        """Record a signoff decision."""
        raise NotImplementedError

    async def bulk_signoff(self, request: BulkSignoffRequest) -> BulkSignoffResponse:
        """Record bulk signoff decisions."""
        raise NotImplementedError

    def clear_session(self) -> None:
        """Clear the stored session (logout)."""
        raise NotImplementedError
