# Installation

## Prerequisites

- Python 3.10 or later
- A running AIQ-VeriClave 3.0 Core (proprietary binary, obtained separately)
- Network access to the Core API (default `http://127.0.0.1:8765`)

## Install the SDK

```bash
pip install aiq-vericlave3-sdk
```

## Configure

The SDK reads configuration from environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `VERICLAVE3_CORE_URL` | `http://127.0.0.1:8765` | Core API base URL |
| `VERICLAVE3_PRINCIPAL_ID` | *(required for auth)* | Auth principal id |
| `VERICLAVE3_PASSWORD` | *(required for auth)* | Auth password |
| `VERICLAVE3_TIMEOUT` | `30.0` | Request timeout in seconds |

## Using the CLI

```bash
vericlave-sdk --help
vericlave-sdk health
vericlave-sdk --principal-id alice --password secret login
vericlave-sdk runs
vericlave-sdk evidence
```

## Using the Python client

```python
from vericlave_client import VericlaveClient, ClientConfig

config = ClientConfig(
    core_url="http://127.0.0.1:8765",
    principal_id="alice",
    password="secret",
)
client = VericlaveClient(config)

client.login()  # establishes a session
print(client.health())
for run in client.list_runs():
    print(run.run_id, run.status)
print("Evidence valid:", client.verify_evidence())
```

## Core binary

The proprietary Core binary is required for actual RTL verification. Download
it from the private release channel and run it before using the SDK. The Core
exposes its API on port 8765 by default.