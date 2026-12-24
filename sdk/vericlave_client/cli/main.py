"""Command-line interface for the AIQ-VeriClave-SDK."""

from __future__ import annotations

import sys

import click

from vericlave_client.client import VericlaveClient
from vericlave_client.config import ClientConfig
from vericlave_client.exceptions import VericlaveClientError


@click.group()
@click.option(
    "--core-url",
    envvar="VERICLAVE3_CORE_URL",
    default="http://127.0.0.1:8765",
    show_envvar=True,
    help="Base URL of the verification Core API",
)
@click.option(
    "--principal-id",
    envvar="VERICLAVE3_PRINCIPAL_ID",
    help="Auth principal id",
)
@click.option(
    "--password",
    envvar="VERICLAVE3_PASSWORD",
    help="Auth password",
)
@click.option(
    "--timeout",
    type=float,
    default=30.0,
    show_default=True,
    help="Request timeout in seconds",
)
@click.version_option(package_name="aiq-vericlave3-sdk")
def cli(core_url: str, principal_id: str | None, password: str | None, timeout: float) -> None:
    """AIQ-VeriClave-SDK — open-source client SDK for the Vericlave Core."""

    ctx = click.get_current_context()
    ctx.ensure_object(dict)
    ctx.obj["config"] = ClientConfig(
        core_url=core_url,
        principal_id=principal_id,
        password=password,
        timeout=timeout,
    )


@cli.command()
def health() -> None:
    """Check verification Core health."""
    from vericlave_client.client import VericlaveClient

    client = VericlaveClient(click.get_current_context().obj["config"])
    try:
        data = client.health()
        click.echo(f"Status:  {data.status}")
        click.echo(f"Service: {data.service}")
        click.echo(f"Version: {data.version}")
    except VericlaveClientError as exc:
        click.echo(f"Health check failed: {exc}", err=True)
        sys.exit(1)


@cli.command()
@click.option("--principal-id", envvar="VERICLAVE3_PRINCIPAL_ID", required=True)
@click.option("--password", envvar="VERICLAVE3_PASSWORD", required=True)
def login(principal_id: str, password: str) -> None:
    """Authenticate with the verification Core."""
    from vericlave_client.models import LoginRequest

    client = VericlaveClient(click.get_current_context().obj["config"])
    try:
        data = client.login(LoginRequest(principal_id=principal_id, password=password))
        click.echo(f"Signed in as {data.principal_id} ({data.role})")
        click.echo(f"Project:   {data.project_id}")
        click.echo(f"Session:   {data.session_id}")
        click.echo(f"Expires:   {data.expires_at}")
    except VericlaveClientError as exc:
        click.echo(f"Login failed: {exc}", err=True)
        sys.exit(1)


@cli.command()
def runs() -> None:
    """List verification runs."""
    client = VericlaveClient(click.get_current_context().obj["config"])
    try:
        runs = client.list_runs()
        for r in runs:
            click.echo(f"{r.run_id}  {r.status}  agents={r.agent_count}")
    except VericlaveClientError as exc:
        click.echo(f"Failed to list runs: {exc}", err=True)
        sys.exit(1)


@cli.command()
def evidence() -> None:
    """Verify evidence hash-chain integrity."""
    client = VericlaveClient(click.get_current_context().obj["config"])
    try:
        valid = client.verify_evidence()
        click.echo(f"Evidence chain valid: {valid}")
    except VericlaveClientError as exc:
        click.echo(f"Evidence verification failed: {exc}", err=True)
        sys.exit(1)


def main() -> None:
    cli()


if __name__ == "__main__":
    main()
