#!/usr/bin/env bash
# Fetch one SICP section as plain text from the sarabander HTML edition.
# Usage: fetch-section.sh <section-id>
# Example: fetch-section.sh 3.1.3
#
# Prints only the requested section (a section includes its subsections) and
# the footnotes it cites. Output is capped at SICP_MAX_LINES (default 400);
# a cut is announced, with narrower section ids to fetch instead.

set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "usage: fetch-section.sh <section-id>" >&2
  echo "example: fetch-section.sh 1.1.8" >&2
  exit 1
fi

SID="$1"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TOC="${SCRIPT_DIR}/../references/toc.json"
TEXT="${SCRIPT_DIR}/section_text.py"

if [[ ! -f "$TOC" ]]; then
  echo "missing toc.json; run generate-references.py first" >&2
  exit 1
fi

URL="$(python3 -I "$TEXT" url "$SID" "$TOC")"
PAGE="$(curl -fsSL "$URL")" || {
  echo "could not fetch $URL" >&2
  exit 3
}
printf '%s' "$PAGE" | python3 -I "$TEXT" text "$SID" "$TOC"
