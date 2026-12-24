# AIQ-VeriClave-SDK

Open-source client SDK for the AIQ-VeriClave 3.0 verification platform.

AIQ-VeriClave 3.0 is an evidence-first, governed AI verification platform for
semiconductor design. This repository contains the **public client SDK** only.
The proprietary verification core (execution adapters, evidence ledger, AI
gateway, persistence) remains closed-source and is distributed separately as a
signed binary artifact.

## Open Source vs. Proprietary

| Component | License | Distribution |
|-----------|---------|--------------|
| Client SDK (`sdk/vericlave_client/`) | Apache-2.0 | PyPI / GitHub (this repo) |
| Documentation (`docs/`) | CC-BY-4.0 | GitHub (this repo) |
| Proprietary verification core binary | Proprietary EULA | Private release channel |

The SDK communicates with the proprietary core through a documented,
versioned REST API. The SDK is a thin client: it queries and reports
verification results but cannot modify verdicts, sealed manifests, or
evidence ledger records, and cannot bypass approval controls.

## Quick Start

```bash
# 1. Install the open-source client
pip install aiq-vericlave3-sdk

# 2. Start the proprietary core binary (from the private release channel)
#    and ensure it is reachable at http://127.0.0.1:8765

# 3. Configure and use
export VERICLAVE3_CORE_URL=http://127.0.0.1:8765
export VERICLAVE3_PRINCIPAL_ID=<your-principal-id>
export VERICLAVE3_PASSWORD=<your-password>

vericlave-sdk health
vericlave-sdk runs
vericlave-sdk evidence verify
```

## Documentation

- [Usage Guide](docs/installation.md)
- [Integration Guide](docs/integration-guide.md)
- [API Reference](docs/api-reference.md)
- [Examples](docs/examples.md)
- [Open Source Boundary](OPENSOURCE_BOUNDARY.md)

## License

Client SDK and documentation: [Apache-2.0](LICENSE).
Proprietary core binary: separate EULA distributed with the binary artifact.

## Security

See [SECURITY.md](SECURITY.md) for vulnerability disclosure.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions are accepted for the
public client SDK and documentation only.