# ADR-002: Gestión de Configuración por Entornos y Secretos

- **Estado:** Aceptado
- **Fecha:** 2026-12-12
- **Autor:** Yasmani Maqueda

## Contexto
El sistema debe operar en tres entornos aislados (`dev`, `stage`, `prod`) sin hardcodear parámetros ni filtrar credenciales en el control de versiones.

## Decisión
1. **Separación Configuración vs. Código:** Todos los parámetros variables se inyectan mediante variables de entorno (`APP_ENV`, `APP_PORT`, `DB_PATH`, `API_SECRET_KEY`, `FEATURE_MAINTENANCE_MODE`).
2. **Contrato de Configuración:** Se versiona `.env.example` y `docs/config-contract.md`. La aplicación valida al arranque las variables obligatorias y falla rápido (`fail-fast`) si falta alguna.
3. **Gestión Segura de Secretos:** Ningún archivo `.env` real entra en Git (bloqueado por `.gitignore` y escaneo en CI). Los secretos se inyectan mediante variables protegidas en GitHub Actions o archivos locales fuera del repositorio.

## Consecuencias
- **Positivas:** Cero exposición de credenciales y paridad estructural entre `dev`, `stage` y `prod`.
- **Negativas:** Si se añade una nueva variable de entorno, es obligatorio actualizar el contrato y la validación de arranque.
