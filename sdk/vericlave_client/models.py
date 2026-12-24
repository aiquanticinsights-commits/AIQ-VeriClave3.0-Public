"""Public data-transfer objects (DTOs).

These are independently defined in the SDK and are NOT imported from the
private `vericlave3` package. They mirror the public response shapes of
the Core REST API.
"""

from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, Field


class LoginRequest(BaseModel):
    """Credentials submitted to POST /auth/login."""

    model_config = ConfigDict(extra="forbid")

    principal_id: str
    password: str = ""
    project_id: str = ""
    role: str = "viewer"  # ignored by the Core; server-assigned


class LoginResponse(BaseModel):
    """Response from POST /auth/login."""

    model_config = ConfigDict(extra="forbid")

    session_id: str
    principal_id: str
    project_id: str
    role: str
    roles: list[str] = Field(default_factory=list)
    expires_at: str


class HealthResponse(BaseModel):
    """Response from GET /health."""

    model_config = ConfigDict(extra="forbid")

    status: str = "ok"
    service: str = "aiq-vericlave3-experience"
    version: str = "3.0.0a1"


class RunSummary(BaseModel):
    """Summary of a verification run."""

    model_config = ConfigDict(extra="forbid")

    run_id: str
    status: str
    agent_count: int
    generated_at: Optional[str] = None


class EvidenceRecordSummary(BaseModel):
    """Summary of an evidence ledger record."""

    model_config = ConfigDict(extra="forbid")

    id: str
    sequence: int
    timestamp: str
    verdict: str
    tool: Optional[str] = None
    test_id: Optional[str] = None
    artefact_path: Optional[str] = None
    reviewer: Optional[str] = None
    decision: Optional[str] = None


class TestCaseSummary(BaseModel):
    """Summary of a test case result."""

    model_config = ConfigDict(extra="forbid")

    test_id: str
    status: str
    runtime_ms: Optional[int] = None
    coverage_percent: Optional[float] = None
    tool: Optional[str] = None
    error_message: Optional[str] = None
    stack_trace: Optional[str] = None


class SignoffRequest(BaseModel):
    """Request body for POST /review/signoff."""

    model_config = ConfigDict(extra="forbid")

    run_id: str
    sequence: int
    decision: str  # APPROVE | REJECT | WAIVER
    rationale: str = ""


class SignoffResponse(BaseModel):
    """Response from POST /review/signoff."""

    model_config = ConfigDict(extra="forbid")

    status: str
    sequence: int
    reviewer: str
    decision: str
    rationale: str


class BulkSignoffRequest(BaseModel):
    """Request body for POST /review/bulk-signoff."""

    model_config = ConfigDict(extra="forbid")

    run_ids: list[str]
    decision: str  # APPROVE | REJECT | WAIVER
    rationale: str = ""


class BulkSignoffResponse(BaseModel):
    """Response from POST /review/bulk-signoff."""

    model_config = ConfigDict(extra="forbid")

    results: list[dict[str, Any]]


class UnsupportedApiVersion(BaseModel):
    """Returned when Core API major version is unsupported."""

    model_config = ConfigDict(extra="forbid")

    supported: str
    actual: str
