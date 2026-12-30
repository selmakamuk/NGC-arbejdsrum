"""Minimal environment verification script."""

import sys
from pathlib import Path


workspace = Path(__file__).resolve().parents[1]
expected_environment = workspace / ".venv"
actual_executable = Path(sys.executable).resolve()

print(f"Python executable: {actual_executable}")
print(f"Python version: {sys.version.split()[0]}")
print(f"Using workspace environment: {expected_environment in actual_executable.parents}")
print ("Environment verification successful.")


if expected_environment not in actual_executable.parents:
    raise SystemExit("The script is not running from the workspace .venv environment.")
