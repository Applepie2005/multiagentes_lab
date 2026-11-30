import unittest

from tareas import agregar, filtrar_por_prioridad, pendientes


class TestTareas(unittest.TestCase):
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)

    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], " ")

    def test_prioridad_por_defecto(self):
        tarea = agregar([], "Estudiar")
        self.assertEqual(tarea["prioridad"], "media")

    def test_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            agregar([], "Estudiar", "urgente")

    def test_prioridad_mayuscula_rechazada(self):
        with self.assertRaises(ValueError):
            agregar([], "Estudiar", "Alta")

    def test_filtrar_por_prioridad(self):
        tareas = []
        agregar(tareas, "A", "alta")
        agregar(tareas, "B", "baja")
        agregar(tareas, "C", "alta")
        filtradas = filtrar_por_prioridad(tareas, "alta")
        self.assertEqual([tarea["titulo"] for tarea in filtradas], ["A", "C"])
        self.assertEqual(len(tareas), 3)

    def test_filtrar_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            filtrar_por_prioridad([], "urgente")


if __name__ == "__main__":
    unittest.main()
