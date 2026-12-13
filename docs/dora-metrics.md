# Métricas DORA — SCM Ops Blueprint

Cálculo basado en los registros reales del repositorio (`10 PRs` y `3 releases`: `v0.1.0`, `v0.2.0`, `v1.0.0`):

| Métrica DORA | Valor Medido / Estimado | Fuente de Evidencia |
| :--- | :--- | :--- |
| **Deployment Frequency (Frecuencia de despliegue)** | 3 releases completas en el ciclo del proyecto (`v0.1.0`, `v0.2.0`, `v1.0.0`) | Tags en Git y manifiestos en `dist/` |
| **Lead Time for Changes (Tiempo de entrega de cambios)** | ~4 a 8 minutos promedio desde commit en rama hasta merge en `main` con CI verde | Historial de PRs #1 a #10 en GitHub |
| **Change Failure Rate (Tasa de fallos en cambios)** | 10% (1 incidente simulado `INC-001` sobre 10 cambios integrados) | `docs/postmortem-INC-001.md` |
| **Mean Time to Restore / Rollback (MTTR)** | 3 minutos (restauración completa mediante artefacto inmutable `SHA-256`) | Ejecución de `./ops/rollback.sh` |
