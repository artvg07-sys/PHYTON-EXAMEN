# Pruebas automáticas sin instalar pytest.
# python3 examen/comprobar.py          -> funciones del alumno
# python3 examen/comprobar.py --solucion -> solución de referencia
import sys
import unittest
from copy import deepcopy
from io import StringIO
from contextlib import redirect_stdout
from listas import INCIDENCIAS

if "--solucion" in sys.argv:
    sys.argv.remove("--solucion")
    from solucion import funciones as f
else:
    import funciones as f


class Examen(unittest.TestCase):
    def setUp(self):
        self.datos = deepcopy(INCIDENCIAS)

    def test_01_mostrar(self):
        salida = StringIO()
        with redirect_stdout(salida):
            f.mostrar_incidencias(self.datos)
        for dato in ("101", "SRV01", "Ana", "106", "PC06", "Marta"):
            self.assertIn(dato, salida.getvalue())
        salida = StringIO()
        with redirect_stdout(salida):
            f.mostrar_incidencias([])
        self.assertIn("No hay incidencias", salida.getvalue())

    def test_02_buscar(self):
        self.assertEqual(f.buscar_incidencia(self.datos, 103), self.datos[2])
        self.assertIsNone(f.buscar_incidencia(self.datos, 999))

    def test_03_filtrar(self):
        self.assertEqual([x["id"] for x in f.filtrar_incidencias(self.datos, "red")], [101, 103])
        self.assertEqual([x["id"] for x in f.filtrar_incidencias(self.datos, "hardware", True)], [106])
        self.assertEqual(f.filtrar_incidencias(self.datos), INCIDENCIAS)
        self.assertEqual(f.filtrar_incidencias(self.datos, "otro"), [])
        self.assertEqual(self.datos, INCIDENCIAS)

    def test_04_resumen(self):
        self.assertEqual(f.calcular_resumen(self.datos), {
            "total": 6, "abiertas": 4, "cerradas": 2, "criticas_abiertas": 2,
            "media_minutos_cerradas": 30.0, "porcentaje_cerradas": 33.33})
        self.assertEqual(f.calcular_resumen([]), {
            "total": 0, "abiertas": 0, "cerradas": 0, "criticas_abiertas": 0,
            "media_minutos_cerradas": 0.0, "porcentaje_cerradas": 0.0})
        self.assertEqual(f.calcular_resumen([self.datos[0]])["media_minutos_cerradas"], 0.0)

    def test_05_tecnicos(self):
        self.assertEqual(f.contar_por_tecnico(self.datos), {"Ana": 2, "Luis": 2, "Marta": 2})
        self.assertEqual(f.contar_por_tecnico([]), {})

    def test_06_estado(self):
        for identificador, estado in ((999, "abierta"), (101, "error"), (-1, "abierta")):
            with self.assertRaises(ValueError):
                f.cambiar_estado(self.datos, identificador, estado)
            self.assertEqual(self.datos, INCIDENCIAS)
        self.assertIsNone(f.cambiar_estado(self.datos, 101, "cerrada"))
        self.assertEqual(self.datos[0]["estado"], "cerrada")
        self.assertEqual(self.datos[0]["minutos"], 30)

    def test_07_nueva(self):
        for args in ((101, "PC", "red", 2, "Ana", "mañana"),
                     (-1, "PC", "red", 2, "Ana", "mañana"),
                     (107, "", "red", 2, "Ana", "mañana"),
                     (107, "PC", "otro", 2, "Ana", "mañana"),
                     (107, "PC", "red", 4, "Ana", "mañana"),
                     (107, "PC", "red", 2, " ", "mañana"),
                     (107, "PC", "red", 2, "Ana", "")):
            with self.assertRaises(ValueError):
                f.nueva_incidencia(self.datos, *args)
            self.assertEqual(self.datos, INCIDENCIAS)
        nueva = f.nueva_incidencia(self.datos, 107, "PC07", "red", 2, "Ana", "mañana")
        self.assertEqual(nueva, {"id": 107, "equipo": "PC07", "tipo": "red",
            "prioridad": 2, "estado": "abierta", "minutos": 0,
            "tecnico": {"nombre": "Ana", "turno": "mañana"}})
        self.assertEqual(len(self.datos), 7)
        self.assertEqual(self.datos[-1], nueva)


if __name__ == "__main__":
    unittest.main(verbosity=2)
