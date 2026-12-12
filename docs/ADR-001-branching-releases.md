# ADR-001: Estrategia de Ramas (Branching) y Releases

- **Estado:** Aceptado
- **Fecha:** 2026-12-12
- **Autor:** Yasmani Maqueda

## Contexto
Se requiere gestionar un monorepo (`api/`, `web/`, `db/`, `ops/`, `docs/`) con trazabilidad completa desde el ticket hasta el despliegue, protegiendo la rama principal (`main`) contra cambios directos sin revisión.

## Decisión
1. **Estructura Monorepo:** Se adopta un repositorio único para mantener sincronizados los cambios de API, Frontend, migraciones de base de datos y documentación en un solo historial atómico.
2. **Flujo Trunk-Based con ramas cortas:** `main` es la rama protegida de producción/integración. Todo cambio se desarrolla en ramas de corta duración (`feat/<ticket>-<desc>`, `fix/<ticket>-<desc>`, `docs/<desc>`) e ingresa exclusivamente mediante Pull Request (PR) con CI en verde.
3. **Convención de Commits:** Uso de Conventional Commits (`feat:`, `fix:`, `docs:`, `ci:`, `chore:`).
4. **Versionado Semántico:** Tags anotados `v0.1.0`, `v0.2.0` y `v1.0.0` acompañados de Release Notes.

## Consecuencias
- **Positivas:** Historial limpio, auditoría directa de cada cambio y prevención de integraciones rotas en `main`.
- **Negativas:** Requiere disciplina de abrir PR incluso para ajustes menores.
