# Open Source Boundary

This document defines the boundary between open-source and proprietary
components of AIQ-VeriClave 3.0.

## Open Source (Public Repository: `AIQ-VeriClave-SDK`)

The following components are released under Apache-2.0:

- `sdk/vericlave_client/` — REST API client, CLI, configuration models, DTOs, exceptions
- `tests/public_interface/` — Tests for the public SDK interface
- `docs/` — User and API documentation
- `schemas/` — JSON Schema request/response snapshots
- `examples/` — Synthetic examples using non-sensitive RTL
- `pyproject.toml` — Public SDK packaging metadata

## Proprietary (Private Repository: `AIQ-VeriClave3.0`)

The following components are proprietary and distributed only as a signed
binary artifact:

- Core verification engine (execution adapters, Evidence Ledger, AI gateway,
  persistence layer, control plane, security plane)
- Binary build and signing infrastructure
- CI/CD workflows that produce the binary artifact

## Interface Between Components

The public SDK communicates with the proprietary Core through:

- A versioned REST API (HTTPS, JSON)
- Bearer session token authentication (`Authorization: Bearer <token>`)
- JSON Schema request/response snapshots (`schemas/`)
- A CLI contract (subcommands and exit codes)

No source code from the proprietary Core is included in the public repository.

## Versioning

Both components follow Semantic Versioning (SemVer). The public SDK and
proprietary binary are released with matching version tags
(e.g., `v3.0.0`). Breaking changes to the SDK API or Core interface trigger
a major version bump in both components.

## Verification Integrity

The SDK is a read-only thin client. It cannot:
- Modify authoritative verdicts
- Modify sealed RunManifests
- Modify Evidence Ledger records
- Bypass approval controls

All write/verification-critical operations remain Core-side.