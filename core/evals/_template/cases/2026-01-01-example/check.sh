#!/usr/bin/env bash
# Optional mechanical check. $OUTPUT_FILE = the worker's output, $CASE_DIR = this folder.
# Exit 0 = pass. Example: output under 300 words.
set -euo pipefail
words=$(wc -w < "$OUTPUT_FILE")
[ "$words" -le 300 ]
