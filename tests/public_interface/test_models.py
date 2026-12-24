"""Tests for Pydantic DTOs.

These tests verify that SDK DTOs are independently defined and validate
correctly. They do NOT import from the private `vericlave3` package.
"""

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


def test_login_request_validation() -> None:
    req = LoginRequest(principal_id="alice", password="secret")
    assert req.principal_id == "alice"
    assert req.password == "secret"
    assert req.role == "viewer"  # server-assigned default


def test_login_response_validation() -> None:
    resp = LoginResponse(
        session_id="sess:abc",
        principal_id="alice",
        project_id="proj-1",
        role="viewer",
        roles=["viewer"],
        expires_at="2026-12-24T12:00:00Z",
    )
    assert resp.session_id == "sess:abc"
    assert resp.principal_id == "alice"


def test_health_response_validation() -> None:
    health = HealthResponse(status="ok", service="aiq-vericlave3-experience", version="3.0.0a1")
    assert health.status == "ok"


def test_run_summary_validation() -> None:
    run = RunSummary(run_id="run-1", status="PASS", agent_count=2)
    assert run.run_id == "run-1"
    assert run.status == "PASS"


def test_evidence_record_summary_validation() -> None:
    rec = EvidenceRecordSummary(
        id="ev:1",
        sequence=1,
        timestamp="2026-12-24T12:00:00Z",
        verdict="PASS",
        tool="verilator",
        test_id="t1",
    )
    assert rec.verdict == "PASS"


def test_signoff_request_validation() -> None:
    req = SignoffRequest(run_id="run-1", sequence=1, decision="APPROVE", rationale="ok")
    assert req.decision == "APPROVE"


def test_signoff_response_validation() -> None:
    resp = SignoffResponse(
        status="ok", sequence=1, reviewer="alice", decision="APPROVE", rationale="ok"
    )
    assert resp.decision == "APPROVE"


def test_test_case_summary_validation() -> None:
    tc = TestCaseSummary(test_id="t1", status="PASS", runtime_ms=100, coverage_percent=85.0)
    assert tc.test_id == "t1"


def test_bulk_signoff_request_validation() -> None:
    req = BulkSignoffRequest(run_ids=["run-1", "run-2"], decision="APPROVE")
    assert len(req.run_ids) == 2


def test_bulk_signoff_response_validation() -> None:
    resp = BulkSignoffResponse(results=[{"run_id": "run-1", "status": "ok"}])
    assert len(resp.results) == 1


def test_dto_extra_fields_forbidden() -> None:
    # DTOs use extra="forbid"; unknown fields should raise
    import pydantic

    try:
        HealthResponse(status="ok", service="x", version="1", unknown_field="no")
        assert False, "Expected validation error for extra field"
    except pydantic.ValidationError:
        pass
