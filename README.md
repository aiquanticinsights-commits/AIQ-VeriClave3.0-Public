# AIQ-VeriClave3-Client — Open Source Client SDK

AIQ-VeriClave3.0 is an evidence-first, governed AI verification platform for semiconductor design.
This public repository contains the **open-source client SDK** and documentation. The proprietary
verification core (execution adapters, evidence ledger, AI gateway, persistence layer) is distributed
separately as a signed binary artifact ("bitfile").

## Open Source vs. Proprietary

| Component | License | Distribution |
|-----------|---------|--------------|
| Client SDK (`src/vericlave3_client/`) | Apache-2.0 | PyPI / GitHub (this repo) |
| Documentation (`docs/`) | CC-BY-4.0 | GitHub (this repo) |
| Verification core binary | Proprietary EULA | GitHub Releases (private core repo) |

The client SDK requires the proprietary core binary to perform actual RTL verification. The binary
is distributed separately and must be obtained through the private distribution channel.

## Quick Start

```bash
# 1. Install the open-source client
pip install aiq-vericlave3-client

# 2. Download the signed core binary from the private release channel
#    (see https://github.com/aiquanticinsights-commits/AIQ-VeriClave3-Core/releases)

# 3. Configure and run
export VERICLAVE3_CORE_PATH=./aiq-vericlave3-core-linux-x86_64
vericlave3-client --core-path "$VERICLAVE3_CORE_PATH" --help
```

## Documentation

- [Usage Guide](docs/usage.md)
- [API Reference](docs/api.md)
- [Open Source Boundary](OPENSOURCE_BOUNDARY.md)

## License

Client SDK and documentation: [Apache-2.0](LICENSE).
Proprietary core binary: separate EULA distributed with the binary artifact.

## Security

See [SECURITY.md](SECURITY.md) for vulnerability disclosure.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions are accepted for the public client SDK
and documentation only. The proprietary core is not open to external contributions.