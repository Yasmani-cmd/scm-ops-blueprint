# Runbook Operativo: Despliegue, Promoción y Rollback

## 1. Pre-requisitos de Despliegue
- Artefacto inmutable generado y verificado (`sha256sum -c <artefacto>.sha256`).
- Variables de entorno configuradas según `docs/config-contract.md`.
- Migraciones de base de datos ejecutadas (`python3 db/migrate.py`).

## 2. Procedimiento de Despliegue en Stage y Promoción a Prod
1. Descargar o ubicar el artefacto versionado (`dist/scm-ops-blueprint-vX.Y.Z.tar.gz`).
2. Verificar integridad: `shasum -a 256 -c dist/scm-ops-blueprint-vX.Y.Z.tar.gz.sha256`.
3. Desplegar en `stage` (puerto `8002`) y validar endpoint `/health` y `/version`.
4. **Promoción a Prod:** Sin reconstruir el paquete, desplegar exactamente el mismo `.tar.gz` en `prod` (puerto `8003`) con las variables de `prod`.
5. Verificar `curl http://localhost:8003/health` (debe responder `{"status": "ok", ...}`).

## 3. Procedimiento de Rollback (Ante Degradación o Incidente)
### Opción A: Rollback por Feature Flag (menos de 1 minuto)
1. Cambiar `FEATURE_AUDIT_LOG=false` (o el flag afectado) en la configuración del entorno.
2. Reiniciar el servicio y validar `/health`.

### Opción B: Rollback de Artefacto Inmutable (menos de 3 minutos)
1. Detener la instancia con la versión degradada (ej. `v1.0.0-bad` o `v0.2.0`).
2. Seleccionar el artefacto inmutable estable anterior (`v0.2.0` o `v0.1.0`) y verificar su `.sha256`.
3. Extraer y levantar el servicio con la versión anterior.
4. Confirmar restauración en `/health` y `/version`, y abrir Postmortem en `docs/postmortem-INC-001.md`.
