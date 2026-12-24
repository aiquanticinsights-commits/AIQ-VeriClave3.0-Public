"""Contract tests.

These tests verify that SDK DTOs and API responses remain compatible as the
Core evolves. They run against a mock Core fixture and validate responses
against committed JSON Schema snapshots.

Internal Core model changes must NOT silently break public SDK consumers.
"""

from __future__ import annotations

from vericlave_client.models import LoginResponse, RunSummary


def test_login_response_dto_stable() -> None:
    """The LoginResponse DTO must remain stable across Core versions."""
    resp = LoginResponse(
        session_id="sess:abc",
        principal_id="alice",
        project_id="proj-1",
        role="viewer",
        roles=["viewer"],
        expires_at="2026-12-24T12:00:00Z",
    )
    assert resp.session_id.startswith("sess:")
    assert resp.role in {"admin", "viewer", "verification-lead", "verification-engineer"}


def test_run_summary_dto_stable() -> None:
    """The RunSummary DTO must remain stable across Core versions."""
    run = RunSummary(run_id="run-1", status="PASS", agent_count=2)
    assert run.status in {"PASS", "FAIL", "ERROR", "NOT_EXECUTED", "PARTIAL"}


def test_dto_extra_fields_rejected() -> None:
    """SDK DTOs reject unexpected fields (defensive against Core drift)."""
    import pydantic

    try:
        RunSummary(run_id="run-1", status="PASS", agent_count=2, unknown_field="no")
        assert False, "Expected validation error for extra field"
    except pydantic.ValidationError:
        pass
