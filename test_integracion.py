import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class PruebaIntegracion(unittest.TestCase):
    def test_carga_csv_en_sqlite(self):
        proyecto = Path(__file__).resolve().parent

        with tempfile.TemporaryDirectory() as carpeta:
            prueba = Path(carpeta)
            shutil.copy(proyecto / "pipeline.py", prueba / "pipeline.py")
            shutil.copytree(proyecto / "datos", prueba / "datos")

            subprocess.run(
                [sys.executable, "pipeline.py"],
                cwd=prueba,
                check=True,
            )

            base = prueba / "datavoz.sqlite"
            self.assertTrue(base.is_file(), "No se creó datavoz.sqlite")

            db = sqlite3.connect(base)
            try:
                aceptadas = db.execute(
                    "SELECT COUNT(*) FROM encuestas"
                ).fetchone()[0]
                motivos = db.execute(
                    "SELECT motivo FROM rechazos ORDER BY motivo"
                ).fetchall()
            finally:
                db.close()

            self.assertEqual(aceptadas, 2)
            self.assertEqual(
                motivos,
                [("duplicada",), ("edad inválida",), ("incompleta",)],
            )
