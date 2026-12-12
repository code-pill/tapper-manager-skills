#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
for skill in "$here"/skills/*/; do
  mkdir -p "$skill/references"
  cp "$here/references/regras-do-gerente.md" "$skill/references/regras-do-gerente.md"
done
