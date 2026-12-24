# Basic API Integration

This example demonstrates how to use the AIQ-VeriClave-SDK to connect to the
verification Core, authenticate, and query run and evidence data.

```python
from vericlave_client import (
    VericlaveClient,
    ClientConfig,
    LoginRequest,
)

# Configure the client
config = ClientConfig(
    core_url="http://127.0.0.1:8765",
    principal_id="alice",
    password="secret",
)
client = VericlaveClient(config)

# 1. Authenticate
response = client.login(LoginRequest(principal_id="alice", password="secret"))
print(f"Session established: {response.session_id}")

# 2. Check health
health = client.health()
print(f"Core status: {health.status}")

# 3. List runs
runs = client.list_runs()
for run in runs:
    print(f"Run {run.run_id}: {run.status}")

# 4. Verify evidence integrity
valid = client.verify_evidence()
print(f"Evidence chain valid: {valid}")
```

Run:

```bash
python basic_integration.py
```

Expected output (when the Core is running and authenticated):

```
Session established: sess:abc123...
Core status: ok
Run run-001: PASS
Run run-002: FAIL
Evidence chain valid: True
```