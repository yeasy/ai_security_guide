#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "$0")/.." && pwd)"
sample="$repo_root/tests/fixtures/publication"
work="$(mktemp -d)"
trap 'python3 -c "import shutil, sys; shutil.rmtree(sys.argv[1])" "$work"' EXIT
title="$(python3 -c 'import json, sys; print(json.load(open(sys.argv[1]))["title"])' "$sample/book.json")"

(cd "$sample" && mdpress build --format pdf --output "$work/sample.pdf")
python3 "$repo_root/tools/render_mermaid.py" --book-dir "$sample" --svg-out "$work/mermaid" --strict
python3 "$repo_root/tools/build_html_reader.py" \
  --book-dir "$sample" --title "$title" --svg-dir "$work/mermaid" --out "$work/sample.html"
python3 "$repo_root/tools/verify_artifacts.py" --title "$title" \
  --pdf "$work/sample.pdf" --html "$work/sample.html" --source-root "$sample" --checksums "$work/SHA256SUMS"
(cd "$work" && shasum -a 256 -c SHA256SUMS)

pdftotext "$work/sample.pdf" "$work/sample.txt"
grep -Fq '中文排版测试' "$work/sample.txt"
grep -Eq 'src="data:image/svg\+xml[;,]' "$work/sample.html"
grep -Eq '<a href="#[^"]+">第二章样例</a>' "$work/sample.html"
