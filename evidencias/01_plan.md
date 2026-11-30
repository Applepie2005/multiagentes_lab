# Contrato de API

## agregar(tareas, titulo)

- **Entradas**:
  - `tareas`: Una lista de tareas en formato de diccionario.
  - `titulo`: Una cadena que representa el título de la tarea a agregar.
- **Salidas**:
  - Un diccionario representando la tarea agregada.
- **Excepciones**:
  - `ValueError` si el `titulo` es una cadena vacía.

## Prioridades permitidas

- Alta
- Media
- Baja

## Valor por defecto

- La prioridad por defecto es "Media".

## Rechazo de valores inválidos

- Se genera una excepción `ValueError` si se intenta agregar una prioridad que no es "Alta", "Media" o "Baja".

## Pruebas

### Pruebas válidas

1. **Prueba 1**: Agregar una tarea con un título válido
   ```python
   tareas = []
   nueva_tarea = agregar(tareas, "Comprar leche")
   assert nueva_tarea == {"id": 1, "titulo": "Comprar leche"}
   assert tareas == [{"id": 1, "titulo": "Comprar leche"}]
   ```

2. **Prueba 2**: Agregar una tarea con un título en mayúsculas
   ```python
   tareas = []
   nueva_tarea = agregar(tareas, "COMPRAR LECHE")
   assert nueva_tarea == {"id": 1, "titulo": "COMPRAR LECHE"}
   assert tareas == [{"id": 1, "titulo": "COMPRAR LECHE"}]
   ```

3. **Prueba 3**: Agregar una tarea con un título en minúsculas
   ```python
   tareas = []
   nueva_tarea = agregar(tareas, "comprar leche")
   assert nueva_tarea == {"id": 1, "titulo": "comprar leche"}
   assert tareas == [{"id": 1, "titulo": "comprar leche"}]
   ```

4. **Prueba 4**: Agregar una tarea con un título que incluye espacios
   ```python
   tareas = []
   nueva_tarea = agregar(tareas, "Ir a la tienda y comprar leche")
   assert nueva_tarea == {"id": 1, "titulo": "Ir a la tienda y comprar leche"}
   assert tareas == [{"id": 1, "titulo": "Ir a la tienda y comprar leche"}]
   ```

5. **Prueba 5**: Agregar una tarea con un título que incluye números
   ```python
   tareas = []
   nueva_tarea = agregar(tareas, "Entregar factura 123")
   assert nueva_tarea == {"id": 1, "titulo": "Entregar factura 123"}
   assert tareas == [{"id": 1, "titulo": "Entregar factura 123"}]
   ```

### Pruebas inválidas

1. **Prueba 1**: Agregar una tarea con un título vacío
   ```python
   tareas = []
   try:
       agregar(tareas, "")
   except ValueError as e:
       assert str(e) == "Título obligatorio"
   assert tareas == []
   ```

2. **Prueba 2**: Agregar una tarea con una prioridad inválida
   ```python
   tareas = []
   try:
       agregar(tareas, "Ir a la tienda y comprar leche", prioridad="Alta y Baja")
   except ValueError as e:
       assert str(e) == "Prioridad no válida"
   assert tareas == []
   ```

### Pruebas de regresión

1. **Prueba 1**: Agregar múltiples tareas y verificar que las IDs son correctas
   ```python
   tareas = []
   agregar(tareas, "Comprar leche")
   agregar(tareas, "Comprar pan")
   nueva_tarea = agregar(tareas, "Ir a la tienda")
   assert nueva_tarea == {"id": 3, "titulo": "Ir a la tienda"}
   assert tareas == [
       {"id": 1, "titulo": "Comprar leche"},
       {"id": 2, "titulo": "Comprar pan"},
       {"id": 3, "titulo": "Ir a la tienda"}
   ]
   ```

2. **Prueba 2**: Revisar el orden de las tareas pendientes
   ```python
   tareas = []
   agregar(tareas, "Comprar leche")
   agregar(tareas, "Comprar pan")
   assert pendientes(tareas) == [
       {"id": 1, "titulo": "Comprar leche"},
       {"id": 2, "titulo": "Comprar pan"}
   ]
   ```

3. **Prueba 3**: Revisar que el filtrado por prioridad funciona correctamente
   ```python
   tareas = [
       {"id": 1, "titulo": "Comprar leche", "prioridad": "Alta"},
       {"id": 2, "titulo": "Comprar pan", "prioridad": "Baja"},
       {"id": 3, "titulo": "Ir a la tienda", "prioridad": "Media"}
   ]
   assert filtrar_por_prioridad(tareas, "Alta") == [{"id": 1, "titulo": "Comprar leche", "prioridad": "Alta"}]
   assert filtrar_por_prioridad(tareas, "Media") == [{"id": 3, "titulo": "Ir a la tienda", "prioridad": "Media"}]
   assert filtrar_por_prioridad(tareas, "Baja") == [{"id": 2, "titulo": "Comprar pan", "prioridad": "Baja"}]
   ```

4. **Prueba 4**: Revisar que el filtrado por prioridad con una prioridad inválida devuelve una lista vacía
   ```python
   tareas = [
       {"id": 1, "titulo": "Comprar leche", "prioridad": "Alta"},
       {"id": 2, "titulo": "Comprar pan", "prioridad": "Baja"},
       {"id": 3, "titulo": "Ir a la tienda", "prioridad": "Media"}
   ]
   assert filtrar_por_prioridad(tareas, "Inexistente") == []
   ```

5. **Prueba 5**: Revisar que el filtrado por prioridad con una prioridad vacía devuelve una lista vacía
   ```python
   tareas = [
       {"id": 1, "titulo": "Comprar leche", "prioridad": "Alta"},
       {"id": 2, "titulo": "Comprar pan", "prioridad": "Baja"},
       {"id": 3, "titulo": "Ir a la tienda", "prioridad": "Media"}
   ]
   assert filtrar_por_prioridad(tareas, "") == []
   ```

## Revisión humana del plan

- [x] Contrato de API: la sección existe. No documenta el parámetro `prioridad` ni `filtrar_por_prioridad`. Se conserva `agregar(tareas, titulo)` y `pendientes(tareas)`; la tarea sigue siendo un diccionario.
- [x] Prioridades permitidas: aparecen, pero en mayúscula. El requisito MCP dice `alta`, `media` y `baja`. Se aplican esas tres, en minúscula.
- [x] Valor por defecto: aparece como "Media". Se corrige a `media`.
- [x] Rechazo de valores inválidos: `agregar` debe lanzar `ValueError`. El plan deja que un filtro inválido devuelva `[]`; ese criterio no se acepta como definitivo y queda para la revisión.
- [x] Pruebas: hay casos válidos, inválidos y de regresión. Varias esperan un diccionario sin `prioridad` y romperían la API nueva. Se conservan las dos pruebas de la línea base y se agregan tres: prioridad por defecto, prioridad inválida y filtro.
