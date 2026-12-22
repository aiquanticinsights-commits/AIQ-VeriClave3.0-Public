"""REST API client for the AIQ-VeriClave3.0 verification core.

This client communicates with the proprietary core binary through a
versioned HTTP API. The core binary is distributed separately under
a proprietary EULA.
"""

from __future__ import annotations

from typing import Any, Optional

import httpx


class VericlaveClient:
    """Thin client for interacting with the verification core API."""

    def __init__(
        self,
        base_url: str = "http://127.0.0.1:8765",
        timeout: float = 30.0,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self._session_id: Optional[str] = None

    def login(self, principal_id: str, password: str) -> dict[str, Any]:
        """Authenticate with the verification core and establish a session."""
        resp = httpx.post(
            f"{self.base_url}/auth/login",
            json={"principal_id": principal_id, "password": password},
            timeout=self.timeout,
        )
        resp.raise_for_status()
        data = resp.json()
        self._session_id = data["session_id"]
        return data

    def health(self) -> dict[str, Any]:
        """Check service health (no authentication required)."""
        resp = httpx.get(f"{self.base_url}/health", timeout=self.timeout)
        resp.raise_for_status()
        return resp.json()

    def _headers(self) -> dict[str, str]:
        if not self._session_id:
            return {}
        return {"Authorization": f"Bearer {self._session_id}"}

    def list_runs(self) -> dict[str, Any]:
        """List verification runs for the current session."""
        resp = httpx.get(
            f"{self.base_url}/runs",
            headers=self._headers(),
            timeout=self.timeout,
        )
        resp.raise_for_status()
        return resp.json()

    def get_run(self, run_id: str) -> dict[str, Any]:
        """Get details for a specific run."""
        resp = httpx.get(
            f"{self.base_url}/runs/{run_id}",
            headers=self._headers(),
            timeout=self.timeout,
        )
        resp.raise_for_status()
        return resp.json()

    def verify_evidence(self) -> dict[str, Any]:
        """Verify evidence hash-chain integrity."""
        resp = httpx.get(
            f"{self.base_url}/evidence/verify",
            headers=self._headers(),
            timeout=self.timeout,
        )
        resp.raise_for_status()
        return resp.json()