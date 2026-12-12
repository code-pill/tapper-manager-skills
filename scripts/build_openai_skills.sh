#!/usr/bin/env bash
set -euo pipefail
[ $# -eq 1 ] || { echo "usage: build_openai_skills.sh DEST" >&2; exit 2; }
here="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$1"
rm -rf "$1/skills" "$1/references"
cp -R "$here/skills" "$here/references" "$1/"
echo "$(cd "$1" && pwd)"
