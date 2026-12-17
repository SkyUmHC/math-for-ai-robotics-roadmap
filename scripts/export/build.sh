#!/usr/bin/env bash
# Build the PDF and/or Word file from docs/ and weeks/.  Usage: build.sh [pdf|docx|all]
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
B="$ROOT/build"
TARGET="${1:-all}"
mkdir -p "$B"
cp -r "$HERE/stub" "$B/"
cp "$HERE/pdf_header.tex" "$HERE/hdr.lua" "$B/"
python3 "$ROOT/scripts/assemble.py" "$B/roadmap.md"
cd "$B"
export BUILD_DIR=.
pandoc -o ref.docx --print-default-data-file=reference.docx
python3 "$HERE/prep.py"
NAME=Mathematics_for_AI_and_Robotics_Roadmap_v2
if [[ "$TARGET" == "docx" || "$TARGET" == "all" ]]; then
  python3 "$HERE/make_ref.py"
  python3 "$HERE/build_docx.py"
  python3 "$HERE/post_docx.py"
  echo "wrote $B/$NAME.docx"
fi
if [[ "$TARGET" == "pdf" || "$TARGET" == "all" ]]; then
  python3 "$HERE/build_pdf.py"
  for i in 1 2 3; do
    TEXINPUTS=./stub: pdflatex -interaction=nonstopmode -halt-on-error out.tex > "tex$i.log" 2>&1 \
      || { tail -40 "tex$i.log"; exit 1; }
  done
  cp out.pdf "$NAME.pdf"
  echo "wrote $B/$NAME.pdf"
fi
