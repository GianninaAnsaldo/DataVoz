import unittest

from pipeline import validar


class PruebaValidacion(unittest.TestCase):
    def test_limites_de_edad(self):
        casos = [
            ("17", ("edad inválida", None)),
            ("18", (None, "18–19")),
            ("120", (None, "80 o más")),
            ("121", ("edad inválida", None)),
        ]

        for edad, esperado in casos:
            with self.subTest(edad=edad):
                fila = {
                    "id": "F001",
                    "region": "Metropolitana",
                    "edad": edad,
                    "preferencia": "Opción A",
                }
                self.assertEqual(validar(fila), esperado)
