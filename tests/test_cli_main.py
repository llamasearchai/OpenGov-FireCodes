from __future__ import annotations

import subprocess
import sys


def test_cli_main_entrypoint() -> None:
    """Test that the CLI can be executed directly as a module."""
    result = subprocess.run(
        [sys.executable, "-m", "open_gov_firecodes.cli", "--help"],
        capture_output=True,
        text=True,
        cwd="/Users/o11/OpenGov-FireProtection",
    )
    assert result.returncode == 0
    assert "OpenGov-FireCodes" in result.stdout
