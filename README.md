# Gestor de tareas con prioridad

Laboratorio 16 de Tópicos Especiales II. Un orquestador consulta un requisito por MCP y coordina agentes con roles separados. La persona revisa cada propuesta antes de tocarla el repositorio.

## Comportamiento

`agregar(tareas, titulo)` sigue creando una tarea. La prioridad por defecto es `media`. También se aceptan `alta` y `baja`. Cualquier otro valor, igual que un título vacío, lanza `ValueError`.

`pendientes(tareas)` devuelve una copia de la lista. `filtrar_por_prioridad(tareas, prioridad)` devuelve las tareas de esa prioridad y rechaza una prioridad no definida.

```python
from tareas import agregar, filtrar_por_prioridad

tareas = []
agregar(tareas, "Leer")
agregar(tareas, "Entregar", "alta")
filtrar_por_prioridad(tareas, "alta")
```

## Pruebas

```text
python -m unittest discover -s tests -v
```

## Agentes

Hace falta Ollama con el modelo `qwen2.5-coder:3b` y `pip install ollama "mcp[cli]"`.

```text
python multiagentes.py
```

Modos: `proponer`, `revisar` y `documentar`. Cada uno escribe solo en `evidencias/`. El comando de pruebas del revisor está fijo en el programa; el modelo no lo elige. El documentador sugiere texto para este README y no lo escribe.

El servidor `mcp_requisitos.py` es de solo lectura. El cliente lo llama en memoria, sin red.

## Integración continua

`.github/workflows/ci.yml` ejecuta las pruebas en cada pull request y en cada push a `main`. Esas pruebas no instalan Ollama ni MCP.

Si el push es a `main` y las pruebas pasaron, el job `delivery` copia `tareas.py` y publica el artefacto `paquete-lab`. Ese empaquetado no despliega la aplicación.
