#!/usr/bin/env bash
# Fetch one SICP section as plain text from sarabander HTML.
# Usage: fetch-section.sh <section-id>
# Example: fetch-section.sh 3.1.3

set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "usage: fetch-section.sh <section-id>" >&2
  echo "example: fetch-section.sh 1.1.8" >&2
  exit 1
fi

SID="$1"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TOC="${SCRIPT_DIR}/../references/toc.json"

if [[ ! -f "$TOC" ]]; then
  echo "missing toc.json; run generate-references.py first" >&2
  exit 1
fi

URL=$(python3 - "$SID" "$TOC" <<'PY'
import json, sys
sid, path = sys.argv[1], sys.argv[2]
data = json.load(open(path))
for s in data["sections"]:
    if s.get("id") == sid:
        print(s["url"])
        break
else:
    sys.exit(2)
PY
) || {
  echo "section id not found in toc.json: $SID" >&2
  exit 2
}

curl -sL "$URL" | python3 -c "
import sys, re
html = sys.stdin.read()
html = re.sub(r'<script[^>]*>.*?</script>', '', html, flags=re.S|re.I)
html = re.sub(r'<style[^>]*>.*?</style>', '', html, flags=re.S|re.I)
text = re.sub(r'<[^>]+>', '\n', html)
text = re.sub(r'\n{3,}', '\n\n', text)
lines = [ln.strip() for ln in text.splitlines()]
out = []
for ln in lines:
    if len(ln) < 2:
        continue
    if ln in ('⇡', '⇣', 'Contents', 'Prev', 'Next', 'Up'):
        continue
    out.append(ln)
print('\n'.join(out[:400]))
"