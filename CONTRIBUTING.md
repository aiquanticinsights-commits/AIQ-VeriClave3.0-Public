# Contributing to AIQ-VeriClave-SDK

Thank you for your interest in contributing! This project follows an
**open-core** model:

## Scope of Contributions

### Accepted (Public Repository)
- Client SDK code (`sdk/vericlave_client/`)
- Documentation (`docs/`)
- JSON schemas (`schemas/`)
- Examples (`examples/`)
- Public tests (`tests/public_interface/`)
- Packaging and CI/CD workflows

### Not Accepted (Proprietary Core)
- Core verification engine and all internal modules
- Binary build scripts and signing infrastructure
- Any code that interfaces directly with proprietary core internals

## How to Contribute

1. Fork the public repository.
2. Create a feature branch from `main`.
3. Make your changes.
4. Add or update public interface tests.
5. Run `pytest` and `ruff check` to verify.
6. Submit a pull request against `main`.

## Contributor License Agreement

By submitting a pull request, you agree that your contributions are licensed
under the Apache-2.0 license (see `LICENSE`). You represent that you have the
right to submit the code under this license.

## Code Style

- Python 3.10+
- Follow PEP 8
- Lint with `ruff check`
- Format with `ruff format`
- Type hints required for all public APIs

## Reporting Issues

- Public client bugs: GitHub Issues in this repository
- Binary/core issues: Contact the private support channel
- Security vulnerabilities: See `SECURITY.md`