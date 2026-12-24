"""Tests for the CLI.

These tests exercise the CLI command structure. They do not require a live
Core server.
"""

from click.testing import CliRunner
from vericlave_client.cli.main import cli


def test_cli_help() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "AIQ-VeriClave-SDK" in result.output


def test_cli_version() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["--version"])
    assert result.exit_code == 0


def test_cli_health_no_server() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["health"])
    # Should fail gracefully (no server) with a non-zero exit
    assert result.exit_code != 0
