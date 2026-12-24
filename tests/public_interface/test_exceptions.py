"""Tests for SDK exceptions."""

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


def test_base_exception() -> None:
    exc = VericlaveClientError("boom", status_code=500, detail="detail")
    assert str(exc) == "boom"
    assert exc.status_code == 500
    assert exc.detail == "detail"


def test_auth_error() -> None:
    exc = AuthError("no session", status_code=401)
    assert exc.status_code == 401
    assert isinstance(exc, VericlaveClientError)


def test_permission_error() -> None:
    exc = PermissionError("forbidden", status_code=403)
    assert exc.status_code == 403


def test_not_found_error() -> None:
    exc = NotFoundError("missing", status_code=404)
    assert exc.status_code == 404


def test_validation_error() -> None:
    exc = ValidationError("bad input", status_code=422)
    assert exc.status_code == 422


def test_service_unavailable() -> None:
    exc = ServiceUnavailableError("down", status_code=503)
    assert exc.status_code == 503


def test_server_error() -> None:
    exc = ServerError("internal", status_code=500)
    assert exc.status_code == 500


def test_conflict_error() -> None:
    exc = ConflictError("dup", status_code=409)
    assert exc.status_code == 409


def test_unsupported_api_version() -> None:
    exc = UnsupportedApiVersionError("major mismatch", status_code=None, detail="detail")
    assert isinstance(exc, VericlaveClientError)
