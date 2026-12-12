#!/usr/bin/env bash
set -euo pipefail

VERSION=$(cat VERSION | tr -d '[:space:]')
mkdir -p dist
ARTIFACT="dist/scm-ops-blueprint-v${VERSION}.tar.gz"

tar -czf "$ARTIFACT" VERSION api web db docs ops .env.example
shasum -a 256 "$ARTIFACT" > "${ARTIFACT}.sha256"

cat << MANIFEST > "dist/manifest-v${VERSION}.json"
{
  "version": "${VERSION}",
  "artifact": "${ARTIFACT}",
  "git_commit": "$(git rev-parse --short HEAD 2>/dev/null || echo 'local')",
  "sha256": "$(awk '{print $1}' "${ARTIFACT}.sha256")"
}
MANIFEST

echo "[BUILD] Artefacto inmutable generado: $ARTIFACT"
cat "${ARTIFACT}.sha256"
