#!/usr/bin/env bash
# Thin wrapper so `./install.sh [--link] [--claude] [--codex] [--uninstall]` keeps working.
set -euo pipefail
exec python3 "$(cd "$(dirname "$0")" && pwd)/install.py" "$@"
