#!/usr/bin/env bash
# Add the kit to a repo: adopt.sh <repo> --pack <name> [--pack <name>] [--orchestrator] [--apply]
exec python3 "$(cd "$(dirname "$0")" && pwd)/adopt.py" "$@"
