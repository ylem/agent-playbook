#!/usr/bin/env bash
# Link the kit's global rules, core skills and agents into ~/.claude. Dry run unless --apply.
exec python3 "$(cd "$(dirname "$0")" && pwd)/install.py" "$@"
