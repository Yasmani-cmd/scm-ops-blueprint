#!/usr/bin/env bash
set -euo pipefail

PREV_VERSION="${1:?Uso: ./ops/rollback.sh <version_estable_anterior> <stage|prod>}"
TARGET_ENV="${2:?Uso: ./ops/rollback.sh <version_estable_anterior> <stage|prod>}"
ARTIFACT="dist/scm-ops-blueprint-v${PREV_VERSION}.tar.gz"

echo "[ROLLBACK] Iniciando rollback en entorno '${TARGET_ENV}' hacia v${PREV_VERSION}..."
shasum -a 256 -c "${ARTIFACT}.sha256"

DEPLOY_DIR="deployments/${TARGET_ENV}"
rm -rf "$DEPLOY_DIR"
mkdir -p "$DEPLOY_DIR"
tar -xzf "$ARTIFACT" -C "$DEPLOY_DIR"

echo "[ROLLBACK] Completado exitosamente. Version activa en ${TARGET_ENV}: v${PREV_VERSION}"
