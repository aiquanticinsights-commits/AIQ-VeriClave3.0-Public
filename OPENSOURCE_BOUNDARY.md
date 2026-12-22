# Open Source Boundary

This document defines the boundary between open-source and proprietary
components of AIQ-VeriClave3.0.

## Open Source (Public Repository: `AIQ-VeriClave3-Public`)

The following components are released under Apache-2.0:

- `src/vericlave3_client/` — REST API client, CLI, configuration models
- `tests/` — Tests for the public client SDK
- `docs/` — User and API documentation
- `pyproject.toml` — Public client packaging metadata

## Proprietary (Private Repository: `AIQ-VeriClave3-Core`)

The following components are proprietary and distributed only as a
signed binary artifact:

- `src/vericlave3/` — Core verification engine
  - Evidence ledger (hash-chain, signoff)
  - Execution adapters (Verilator, Yosys, SymbiYosys, Icarus, Cocotb, Vivado)
  - AI gateway and retrieval pipeline
  - Persistence layer (PostgreSQL, object store)
  - Policy engine and RBAC
  - Error injection framework
- Build and signing infrastructure
- CI/CD workflows that produce the binary artifact

## Interface Between Components

The public client communicates with the proprietary core through:

- A versioned REST API (defined in `docs/api.md`)
- A configuration file format (JSON/YAML schemas in `src/vericlave3_client/config/`)
- A CLI contract (subcommands and exit codes)

No source code from the proprietary core is included in the public repository.

## Versioning

Both components follow Semantic Versioning (SemVer). The public client and
proprietary binary are released with matching version tags (e.g., `v3.0.0`).
Breaking changes to the client API or core interface trigger a major version
bump in both components.