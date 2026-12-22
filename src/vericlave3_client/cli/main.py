"""Command-line interface for the AIQ-VeriClave3-Client."""

from __future__ import annotations

import sys

import click

from vericlave3_client.api.client import VericlaveClient
from vericlave3_client.config.settings import ClientConfig


@click.group()
@click.option(
    "--core-url",
    envvar="VERICLAVE3_CORE_URL",
    default="http://127.0.0.1:8765",
    help="Base URL of the verification core API",
)
@click.option(
    "--core-path",
    envvar="VERICLAVE3_CORE_PATH",
    default=None,
    help="Path to the proprietary core binary (bitfile)",
)
@click.version_option(package_name="aiq-vericlave3-client")
def cli(core_url: str, core_path: str | None) -> None:
    """AIQ-VeriClave3-Client — open-source client SDK."""
    if core_path:
        click.echo(f"Core binary path: {core_path}")
    click.echo(f"Core API URL: {core_url}")


@cli.command()
@click.option("--principal-id", envvar="VERICLAVE3_PRINCIPAL_ID", required=True)
@click.option("--password", envvar="VERICLAVE3_PASSWORD", required=True)
def login(principal_id: str, password: str) -> None:
    """Authenticate with the verification core."""
    client = VericlaveClient()
    try:
        data = client.login(principal_id, password)
        click.echo(f"Signed in as {data['principal_id']} ({data['role']})")
        click.echo(f"Session: {data['session_id']}")
    except Exception as exc:  # noqa: BLE001
        click.echo(f"Login failed: {exc}", err=True)
        sys.exit(1)


@cli.command()
def health() -> None:
    """Check verification core health."""
    client = VericlaveClient()
    try:
        data = client.health()
        click.echo(f"Status: {data.get('status', 'unknown')}")
        click.echo(f"Service: {data.get('service', 'unknown')}")
    except Exception as exc:  # noqa: BLE001
        click.echo(f"Health check failed: {exc}", err=True)
        sys.exit(1)


@cli.command()
def runs() -> None:
    """List verification runs."""
    client = VericlaveClient()
    try:
        data = client.list_runs()
        click.echo(data)
    except Exception as exc:  # noqa: BLE001
        click.echo(f"Failed to list runs: {exc}", err=True)
        sys.exit(1)


def main() -> None:
    cli()


if __name__ == "__main__":
    main()