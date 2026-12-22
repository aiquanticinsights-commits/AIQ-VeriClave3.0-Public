# API Reference

## `VericlaveClient`

```python
class VericlaveClient:
    def __init__(self, base_url: str = "http://127.0.0.1:8765", timeout: float = 30.0)
    def login(self, principal_id: str, password: str) -> dict
    def health(self) -> dict
    def list_runs(self) -> dict
    def get_run(self, run_id: str) -> dict
    def verify_evidence(self) -> dict
```

### `login`

Authenticate with the verification core. Returns session details including
`session_id`, `principal_id`, `role`, and `expires_at`.

### `health`

Check service health. No authentication required.

### `list_runs`

List verification runs for the current session.

### `get_run`

Get details for a specific verification run.

### `verify_evidence`

Verify evidence hash-chain integrity.

## `ClientConfig`

```python
@dataclass(frozen=True)
class ClientConfig:
    core_url: str = "http://127.0.0.1:8765"
    core_path: str | None = None
    principal_id: str | None = None
    password: str | None = None
    timeout: float = 30.0

    @classmethod
    def from_env(cls) -> "ClientConfig"
```

Build configuration from `VERICLAVE3_*` environment variables.