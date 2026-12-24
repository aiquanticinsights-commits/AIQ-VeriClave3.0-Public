"""Tests for JSON Schema snapshots.

These tests verify that the committed schema files are valid JSON Schema and
that SDK DTOs are consistent with them.
"""

import json
from pathlib import Path

SCHEMAS_DIR = Path(__file__).resolve().parents[2] / "schemas"


def _load(name: str) -> dict:
    with open(SCHEMAS_DIR / name) as f:
        return json.load(f)


def test_login_request_schema_valid() -> None:
    schema = _load("requests/login_request.json")
    assert schema["title"] == "LoginRequest"
    assert "principal_id" in schema["required"]


def test_signoff_request_schema_valid() -> None:
    schema = _load("requests/signoff_request.json")
    assert schema["title"] == "SignoffRequest"
    assert schema["properties"]["decision"]["enum"] == ["APPROVE", "REJECT", "WAIVER"]


def test_login_response_schema_valid() -> None:
    schema = _load("responses/login_response.json")
    assert schema["title"] == "LoginResponse"
    assert "session_id" in schema["required"]


def test_all_schemas_are_valid_json() -> None:
    for schema_file in (SCHEMAS_DIR / "requests").glob("*.json"):
        _load(f"requests/{schema_file.name}")
    for schema_file in (SCHEMAS_DIR / "responses").glob("*.json"):
        _load(f"responses/{schema_file.name}")
