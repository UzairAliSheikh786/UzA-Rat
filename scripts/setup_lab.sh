#!/usr/bin/env bash
set -euo pipefail

# Resolve the checked-out repository root from this script's location.
REPO_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"

# Ensure the Python package markers exist in this checkout.
mkdir -p "${REPO_ROOT}/agent" "${REPO_ROOT}/server" "${REPO_ROOT}/crypto"
touch "${REPO_ROOT}/agent/__init__.py"
touch "${REPO_ROOT}/server/__init__.py"
touch "${REPO_ROOT}/crypto/__init__.py"

echo "[+] Lab setup complete: ${REPO_ROOT}"
