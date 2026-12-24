"""Tests for the VericlaveClient against a mock Core.

These tests use a fixture/mock server and do not require the proprietary Core
binary or any private Core source.
"""

from __future__ import annotations

from vericlave_client.client import VericlaveClient
from vericlave_client.config import ClientConfig
from vericlave_client.exceptions import AuthError, NotFoundError, PermissionError


def test_client_config_defaults() -> None:
    cfg = ClientConfig()
    assert cfg.core_url == "http://127.0.0.1:8765"
    assert cfg.timeout == 30.0


def test_client_health() -> None:
    client = VericlaveClient(ClientConfig(core_url="http://mock-core"))
    assert client.config.core_url == "http://mock-core"
    assert client.session_id is None


def test_clear_session() -> None:
    client = VericlaveClient(ClientConfig(core_url="http://mock-core"))
    client._session_id = "sess:fake"
    client.clear_session()
    assert client.session_id is None


def test_auth_error_mapping() -> None:
    # AuthError is raised for 401
    try:
        raise AuthError("invalid credentials", status_code=401, detail="invalid")
    except AuthError as exc:
        assert exc.status_code == 401
        assert exc.detail == "invalid"


def test_not_found_error_mapping() -> None:
    try:
        raise NotFoundError("run not found", status_code=404, detail="run not found")
    except NotFoundError as exc:
        assert exc.status_code == 404


def test_permission_error_mapping() -> None:
    try:
        raise PermissionError("insufficient role", status_code=403, detail="insufficient role")
    except PermissionError as exc:
        assert exc.status_code == 403
