# AIQ-VeriClave3 Client Documentation

## Overview

The AIQ-VeriClave3-Client is an open-source Python SDK for interacting with
the AIQ-VeriClave3.0 verification platform. It provides:

- A REST API client (`VericlaveClient`)
- A command-line interface (`vericlave3-client`)
- Configuration management via environment variables or `ClientConfig`

The proprietary verification core (execution adapters, evidence ledger, AI
gateway, persistence) is distributed separately as a signed binary artifact.

## Installation

```bash
pip install aiq-vericlave3-client
```

## Configuration

Configure via environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `VERICLAVE3_CORE_URL` | `http://127.0.0.1:8765` | Core API base URL |
| `VERICLAVE3_CORE_PATH` | *(none)* | Path to core binary (bitfile) |
| `VERICLAVE3_PRINCIPAL_ID` | *(none)* | Authentication principal ID |
| `VERICLAVE3_PASSWORD` | *(none)* | Authentication password |
| `VERICLAVE3_TIMEOUT` | `30.0` | Request timeout in seconds |

## Usage

### Python API

```python
from vericlave3_client import VericlaveClient

client = VericlaveClient()
client.login(principal_id="amin", password="...")
print(client.health())
runs = client.list_runs()
evidence = client.verify_evidence()
```

### CLI

```bash
vericlave3-client --principal-id amin --password ... login
vericlave3-client health
vericlave3-client runs
```

## Core Binary

The proprietary core binary is required for actual RTL verification.
Download it from the private release channel and set `VERICLAVE3_CORE_PATH`
to its location before running verification commands.

## License

Apache-2.0. See `LICENSE`.