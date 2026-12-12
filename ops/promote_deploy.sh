#!/usr/bin/env bash
set -euo pipefail

VERSION="${1:?Uso: ./ops/promote_deploy.sh <version> <stage|prod>}"
TARGET_ENV="${2:?Uso: ./ops/promote_deploy.sh <version> <stage|prod>}"
ARTIFACT="dist/scm-ops-blueprint-v${VERSION}.tar.gz"

echo "[PROMOTE] Verificando integridad SHA-256 de $ARTIFACT..."
shasum -a 256 -c "${ARTIFACT}.sha256"

DEPLOY_DIR="deployments/${TARGET_ENV}"
rm -rf "$DEPLOY_DIR"
mkdir -p "$DEPLOY_DIR"
tar -xzf "$ARTIFACT" -C "$DEPLOY_DIR"

echo "[PROMOTE] Artefacto v${VERSION} promovido sin reconstruir a entorno: ${TARGET_ENV} ($DEPLOY_DIR)"
