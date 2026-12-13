# Contrato de Configuración (Config Contract)

La aplicación valida estas variables al iniciar. Si una variable obligatoria no está definida, el arranque se aborta con código de error `1`.

| Variable | Obligatoria | Default | Tipo | Descripción | Ejemplo |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `APP_ENV` | Sí | `dev` | `string` | Entorno activo (`dev`, `stage`, `prod`) | `stage` |
| `APP_PORT` | Sí | `8001` | `int` | Puerto HTTP donde escucha la API | `8002` |
| `DB_PATH` | Sí | `./data/dev.db` | `string` | Ruta al archivo SQLite del entorno | `./data/stage.db` |
| `API_SECRET_KEY` | Sí | *(ninguno)* | `secret` | Clave secreta de operación (no versionar valor real) | `changeme-local-only` |
| `FEATURE_AUDIT_LOG` | No | `true` | `bool` | Feature flag para activar registro extendido de auditoría | `true` |
| `FEATURE_BANNER_MSG` | No | `Sistema operativo bajo control SCM` | `string` | Mensaje operativo controlado por configuración | `Mantenimiento programado` |
