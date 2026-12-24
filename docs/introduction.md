# AIQ-VeriClave-SDK Introduction

AIQ-VeriClave 3.0 is an evidence-first, governed AI verification platform for
semiconductor design. This repository contains the **public client SDK** for
interacting with the proprietary verification Core.

## What the SDK provides

- A Python client (`VericlaveClient`) for the Core REST API
- A command-line tool (`vericlave-sdk`) for login, health checks, runs, and evidence verification
- Pydantic data-transfer objects mirroring the public API contract
- JSON Schema snapshots of request/response schemas
- Examples for basic API integration and RTL verification workflows

## What the SDK does NOT provide

- The proprietary verification Core (execution adapters, Evidence Ledger, AI gateway, persistence)
- Internal implementation modules or source code
- The ability to modify verdicts, sealed manifests, or evidence ledger records
- The ability to bypass approval controls

The Core is distributed separately as a signed binary artifact under a
proprietary End User License Agreement (EULA).

## Open core model

The public SDK is open source (Apache-2.0). The proprietary Core remains
closed source. The SDK communicates with the Core through a documented,
versioned REST interface. See `OPENSOURCE_BOUNDARY.md` for details.