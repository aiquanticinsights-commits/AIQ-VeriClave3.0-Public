"""Public client SDK tests.

These tests exercise the public client against a mock or local core API.
They do not require the proprietary binary to be present.
"""

from __future__ import annotations

from vericlave3_client.config.settings import ClientConfig


def test_client_config_defaults() -> None:
    cfg = ClientConfig()
    assert cfg.core_url == "http://127.0.0.1:8765"
    assert cfg.core_path is None
    assert cfg.timeout == 30.0


def test_client_config_from_env(monkeypatch) -> None:
    import os

    monkeypatch.setenv("VERICLAVE3_CORE_URL", "http://custom:9999")
    monkeypatch.setenv("VERICLAVE3_CORE_PATH", "/opt/core/vericlave3")
    monkeypatch.setenv("VERICLAVE3_TIMEOUT", "60")

    cfg = ClientConfig.from_env()
    assert cfg.core_url == "http://custom:9999"
    assert cfg.core_path == "/opt/core/vericlave3"
    assert cfg.timeout == 60.0