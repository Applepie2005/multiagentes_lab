# Notas de aplicación (persona, no el modelo)

La propuesta del intento 1 sustituía los diccionarios por una clase `Tarea`.
Eso rompe `agregar(...)["id"]`. No se aplicó.

La propuesta del intento 2 usa diccionarios, pero:

- Escribe las prioridades como `Alta`, `Media` y `Baja`. El texto de MCP dice `alta`, `media` y `baja`.
- El valor por defecto queda en `"Media"`. Se aplicó `"media"`.
- `filtrar_por_prioridad` devolvía `[]` si la prioridad venía vacía o era desconocida. El requisito pide `ValueError`. Tras la primera revisión, la persona agregó esa validación.
- Varias pruebas esperan un diccionario sin la clave `prioridad` y no importan las funciones. No se copiaron.
- No había comandos de shell en la propuesta. No se ejecutó ninguno.

Se conservaron `test_agregar` y `test_titulo_vacio`. Se agregaron pruebas de prioridad por defecto, prioridad inválida, filtro y filtro inválido.
