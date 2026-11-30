Aquí tienes el código completo para los archivos `tareas.py` y `tests/test_tareas.py`:

**tareas.py**

```python
def agregar(tareas, titulo, prioridad="Media"):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")

    if prioridad not in ["Alta", "Media", "Baja"]:
        raise ValueError("Prioridad no válida")

    tarea = {"id": len(tareas) + 1, "titulo": titulo, "prioridad": prioridad}
    tareas.append(tarea)
    return tarea


def pendientes(tareas):
    return list(tareas)


def filtrar_por_prioridad(tareas, prioridad):
    if not prioridad:
        return []
    return [tarea for tarea in tareas if tarea["prioridad"] == prioridad]
```

**tests/test_tareas.py**

```python
import unittest

class TestTareas(unittest.TestCase):
    def setUp(self):
        self.tareas = []

    def test_agregar_tarea_valida(self):
        nueva_tarea = agregar(self.tareas, "Comprar leche")
        self.assertEqual(nueva_tarea, {"id": 1, "titulo": "Comprar leche"})
        self.assertEqual(self.tareas, [{"id": 1, "titulo": "Comprar leche"}])

    def test_agregar_tarea_titulo_en_mayusculas(self):
        nueva_tarea = agregar(self.tareas, "COMPRAR LECHE")
        self.assertEqual(nueva_tarea, {"id": 1, "titulo": "COMPRAR LECHE"})
        self.assertEqual(self.tareas, [{"id": 1, "titulo": "COMPRAR LECHE"}])

    def test_agregar_tarea_titulo_en_minusculas(self):
        nueva_tarea = agregar(self.tareas, "comprar leche")
        self.assertEqual(nueva_tarea, {"id": 1, "titulo": "comprar leche"})
        self.assertEqual(self.tareas, [{"id": 1, "titulo": "comprar leche"}])

    def test_agregar_tarea_titulo_con_espacios(self):
        nueva_tarea = agregar(self.tareas, "Ir a la tienda y comprar leche")
        self.assertEqual(nueva_tarea, {"id": 1, "titulo": "Ir a la tienda y comprar leche"})
        self.assertEqual(self.tareas, [{"id": 1, "titulo": "Ir a la tienda y comprar leche"}])

    def test_agregar_tarea_titulo_con_numeros(self):
        nueva_tarea = agregar(self.tareas, "Entregar factura 123")
        self.assertEqual(nueva_tarea, {"id": 1, "titulo": "Entregar factura 123"})
        self.assertEqual(self.tareas, [{"id": 1, "titulo": "Entregar factura 123"}])

    def test_agregar_tarea_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar(self.tareas, "")

    def test_agregar_tarea_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            agregar(self.tareas, "Ir a la tienda y comprar leche", prioridad="Alta y Baja")

    def test_agregar_multiples_tareas(self):
        nueva_tarea1 = agregar(self.tareas, "Comprar leche")
        nueva_tarea2 = agregar(self.tareas, "Comprar pan")
        nueva_tarea3 = agregar(self.tareas, "Ir a la tienda")
        self.assertEqual(nueva_tarea3, {"id": 3, "titulo": "Ir a la tienda"})
        self.assertEqual(self.tareas, [
            {"id": 1, "titulo": "Comprar leche"},
            {"id": 2, "titulo": "Comprar pan"},
            {"id": 3, "titulo": "Ir a la tienda"}
        ])

    def test_pendientes_tareas(self):
        agregar(self.tareas, "Comprar leche")
        agregar(self.tareas, "Comprar pan")
        self.assertEqual(pendientes(self.tareas), [
            {"id": 1, "titulo": "Comprar leche"},
            {"id": 2, "titulo": "Comprar pan"}
        ])

    def test_filtrar_por_prioridad_alta(self):
        tareas = [
            {"id": 1, "titulo": "Comprar leche", "prioridad": "Alta"},
            {"id": 2, "titulo": "Comprar pan", "prioridad": "Baja"},
            {"id": 3, "titulo": "Ir a la tienda", "prioridad": "Media"}
        ]
        self.assertEqual(filtrar_por_prioridad(tareas, "Alta"), [{"id": 1, "titulo": "Comprar leche", "prioridad": "Alta"}])

    def test_filtrar_por_prioridad_media(self):
        tareas = [
            {"id": 1, "titulo": "Comprar leche", "prioridad": "Alta"},
            {"id": 2, "titulo": "Comprar pan", "prioridad": "Baja"},
            {"id": 3, "titulo": "Ir a la tienda", "prioridad": "Media"}
        ]
        self.assertEqual(filtrar_por_prioridad(tareas, "Media"), [{"id": 3, "titulo": "Ir a la tienda", "prioridad": "Media"}])

    def test_filtrar_por_prioridad_baja(self):
        tareas = [
            {"id": 1, "titulo": "Comprar leche", "prioridad": "Alta"},
            {"id": 2, "titulo": "Comprar pan", "prioridad": "Baja"},
            {"id": 3, "titulo": "Ir a la tienda", "prioridad": "Media"}
        ]
        self.assertEqual(filtrar_por_prioridad(tareas, "Baja"), [{"id": 2, "titulo": "Comprar pan", "prioridad": "Baja"}])

    def test_filtrar_por_prioridad_invalida(self):
        tareas = [
            {"id": 1, "titulo": "Comprar leche", "prioridad": "Alta"},
            {"id": 2, "titulo": "Comprar pan", "prioridad": "Baja"},
            {"id": 3, "titulo": "Ir a la tienda", "prioridad": "Media"}
        ]
        self.assertEqual(filtrar_por_prioridad(tareas, "Inexistente"), [])

    def test_filtrar_por_prioridad_vacia(self):
        tareas = [
            {"id": 1, "titulo": "Comprar leche", "prioridad": "Alta"},
            {"id": 2, "titulo": "Comprar pan", "prioridad": "Baja"},
            {"id": 3, "titulo": "Ir a la tienda", "prioridad": "Media"}
        ]
        self.assertEqual(filtrar_por_prioridad(tareas, ""), [])

if __name__ == '__main__':
    unittest.main()
```

Este código define las funciones `agregar`, `pendientes` y `filtrar_por_prioridad` según el contrato proporcionado, y incluye pruebas unitarias para cada función.
