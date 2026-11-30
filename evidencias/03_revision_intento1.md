El código proporcionado cumple con los requisitos solicitados. A continuación, se detallan las pruebas y verificaciones realizadas:

1. **Requisito: Agregar prioridad alta, media o baja; por defecto media. Rechazar otra prioridad con ValueError.**

   - **`agregar(tareas, titulo, prioridad="media")`**: Funciona correctamente, ya que al no proporcionar una prioridad, se utiliza la por defecto "media".
   - **`agregar(tareas, titulo, prioridad="urgente")`**: Lanza un `ValueError` ya que "urgente" no es una prioridad válida.

2. **Requisito: Crear filtrar_por_prioridad(tareas, prioridad). Conservar agregar(tareas, titulo) y pendientes(tareas).**

   - **`filtrar_por_prioridad(tareas, prioridad)`**: Funciona correctamente para filtrar las tareas por una prioridad específica.
   - **`agregar(tareas, titulo)` y `pendientes(tareas)`**: Estas funcionan correctamente sin cambios.

3. **Requisito: Agregar pruebas válidas, inválidas y de regresión.**

   - **Pruebas válidas**:
     - `test_agregar`: Agrega una tarea y verifica que se asigna una prioridad por defecto.
     - `test_prioridad_por_defecto`: Agrega una tarea sin prioridad y verifica que se asigna la prioridad por defecto.
     - `test_filtrar_por_prioridad`: Filtra tareas por una prioridad específica y verifica el resultado.

   - **Pruebas inválidas**:
     - `test_titulo_vacio`: Lanza un `ValueError` al intentar agregar una tarea con un título vacío.

   - **Pruebas de regresión**:
     - `test_prioridad_invalida`: Lanza un `ValueError` al intentar agregar una tarea con una prioridad inválida.

4. **Requisito: Evalúa requisito, seguridad y pruebas.**

   - La función `agregar(tareas, titulo, prioridad)` evalúa la prioridad proporcionada y lanza un `ValueError` si la prioridad no es válida.
   - La función `filtrar_por_prioridad(tareas, prioridad)` evalúa correctamente las prioridades proporcionadas y devuelve las tareas correspondientes.
   - Las pruebas realizadas aseguran que las funciones funcionan correctamente en diferentes escenarios, incluyendo validaciones de entrada y la correcta gestión de errores.

En resumen, el código cumple con todos los requisitos solicitados y las pruebas están diseñadas para asegurar la integridad y la funcionalidad del sistema.
