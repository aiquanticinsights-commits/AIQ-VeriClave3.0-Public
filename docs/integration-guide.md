# Integration Guide

This guide shows how to integrate the AIQ-VeriClave-SDK into your verification
workflow.

## 1. Install

```bash
pip install aiq-vericlave3-sdk
```

## 2. Start the Core

Obtain the proprietary Core binary from the private release channel and start
it:

```bash
./vericlave-core --port 8765
```

## 3. Authenticate

```python
from vericlave_client import VericlaveClient, ClientConfig, LoginRequest

config = ClientConfig(
    core_url="http://127.0.0.1:8765",
    principal_id="alice",
    password="secret",
)
client = VericlaveClient(config)

response = client.login(LoginRequest(principal_id="alice", password="secret"))
print(f"Session: {response.session_id}")
```

## 4. Query runs and evidence

```python
# List runs
runs = client.list_runs()
for run in runs:
    print(f"{run.run_id}: {run.status}")

# Verify evidence integrity
valid = client.verify_evidence()
print(f"Evidence valid: {valid}")

# List evidence records
evidence = client.list_evidence()
for rec in evidence:
    print(f"{rec.id}: {rec.verdict} ({rec.tool})")
```

## 5. Export an evidence package

```python
package = client.export_package("run-123")
with open("run-123_package.zip", "wb") as f:
    f.write(package)
```

Note: package export requires the `verification-lead` or `admin` role.

## 6. Record a signoff

```python
from vericlave_client.models import SignoffRequest

response = client.signoff(SignoffRequest(
    run_id="run-123",
    sequence=1,
    decision="APPROVE",
    rationale="Reviewed and verified",
))
print(f"Signoff: {response.decision} by {response.reviewer}")
```

Note: signoff requires the `verification-lead` or `admin` role.

## Authentication in CI

Use environment variables for CI/automation:

```bash
export VERICLAVE3_CORE_URL=http://core.internal:8765
export VERICLAVE3_PRINCIPAL_ID=ci-bot
export VERICLAVE3_PASSWORD=$(cat /run/secrets/vericlave-password)
vericlave-sdk health
vericlave-sdk runs
```

Never commit passwords to version control.