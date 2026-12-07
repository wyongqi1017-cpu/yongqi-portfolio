#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 scripts/build.py
git add --all
if git diff --cached --quiet; then
  echo '没有需要上传的修改。'
  exit 0
fi
git commit -m "${1:-Update portfolio works}"
git push origin main
