"""Client configuration loaded from environment or explicit arguments."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class ClientConfig:
    """Configuration for the AIQ-VeriClave-SDK client."""

    core_url: str = "http://127.0.0.1:8765"
    principal_id: str | None = None
    password: str | None = None
    timeout: float = 30.0

    @classmethod
    def from_env(cls) -> "ClientConfig":
        """Build configuration from environment variables.

        VERICLAVE3_CORE_URL   Base URL of the verification core API
        VERICLAVE3_PRINCIPAL_ID   Auth principal id
        VERICLAVE3_PASSWORD   Auth password
        VERICLAVE3_TIMEOUT    Request timeout in seconds
        """
        return cls(
            core_url=os.environ.get("VERICLAVE3_CORE_URL", "http://127.0.0.1:8765"),
            principal_id=os.environ.get("VERICLAVE3_PRINCIPAL_ID"),
            password=os.environ.get("VERICLAVE3_PASSWORD"),
            timeout=float(os.environ.get("VERICLAVE3_TIMEOUT", "30.0")),
        )
