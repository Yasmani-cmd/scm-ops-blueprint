# Postmortem Simulado — INC-001

- **Fecha del incidente:** 2026-12-12
- **Severidad:** Alta (Simulación controlada en entorno `prod`)
- **Responsable:** Yasmani Maqueda

## 1. Resumen del Incidente
Durante una simulación de despliegue en `prod`, se detectó una configuración inconsistente en el contrato de variables de entorno al promover una actualización experimental.

## 2. Línea de Tiempo (UTC-4)
- **21:40:** Despliegue experimental detectado con falla de contrato en validación de arranque.
- **21:41:** Alerta registrada en logs estructurados JSON (`level: ERROR`).
- **21:42:** Ejecución de `./ops/rollback.sh 0.2.0 prod` verificando huella `SHA-256`.
- **21:43:** Servicio restaurado completamente en versión estable `v0.2.0` (`MTTR = 3 minutos`).

## 3. Causa Raíz y Acciones Correctivas
- **Causa raíz:** Ausencia de validación previa de variables opcionales nuevas antes de promover.
- **Acción 1:** Incorporar prueba automatizada de contrato de configuración en `api/test_app.py` (completado en PR #3 y PR #7).
- **Acción 2:** Estandarizar el uso obligatorio de `./ops/rollback.sh` en el Runbook operativo.
