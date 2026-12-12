# ADR-003: Artefactos Inmutables y Promoción entre Entornos

- **Estado:** Aceptado
- **Fecha:** 2026-12-12
- **Autor:** Yasmani Maqueda

## Contexto
Recompilar o empaquetar de nuevo al pasar de `stage` a `prod` introduce riesgo de desviación (*drift*) entre lo probado y lo desplegado en producción.

## Decisión
1. **Principio "Promote, Don't Rebuild":** Cada release (`v0.1.0`, `v0.2.0`, `v1.0.0`) genera un único artefacto empaquetado e inmutable (`scm-ops-blueprint-<version>.tar.gz` o imagen Docker etiquetada por versión) junto con su manifiesto de build y huella `SHA-256`.
2. **Promoción controlada:** El mismo paquete verificado en `stage` (comprobando su suma `SHA-256`) es el que se promueve y despliega en `prod`, cambiando únicamente la configuración de entorno.
3. **Rollback inmediato:** Al conservar los artefactos inmutables anteriores, la reversión consiste en apuntar nuevamente a la versión estable previa sin recompilar.

## Consecuencias
- **Positivas:** Garantía criptográfica de que el código ejecutado en `prod` es idéntico al validado en `stage`.
- **Negativas:** Requiere almacenar histórico de paquetes versionados y sus metadatos.
