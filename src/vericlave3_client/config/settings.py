"""Client configuration schema."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ClientConfig:
    """Configuration for the AIQ-VeriClave3-Client."""

    core_url: str = "http://127.0.0.1:8765"
    core_path: str | None = None
    principal_id: str | None = None
    password: str | None = None
    timeout: float = 30.0

    @classmethod
    def from_env(cls) -> "ClientConfig":
        """Build configuration from environment variables."""
        import os

        return cls(
            core_url=os.environ.get("VERICLAVE3_CORE_URL", "http://127.0.0.1:8765"),
            core_path=os.environ.get("VERICLAVE3_CORE_PATH"),
            principal_id=os.environ.get("VERICLAVE3_PRINCIPAL_ID"),
            password=os.environ.get("VERICLAVE3_PASSWORD"),
            timeout=float(os.environ.get("VERICLAVE3_TIMEOUT", "30.0")),
        )