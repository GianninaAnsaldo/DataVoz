import sqlite3
from contextlib import closing


def contar_preferencias(region, tramo):
    consulta = """
        SELECT preferencia, COUNT(*)
        FROM encuestas
        WHERE region = ? AND tramo = ?
        GROUP BY preferencia
        ORDER BY preferencia
    """

    with closing(sqlite3.connect("file:datavoz.sqlite?mode=ro", uri=True)) as db:
        return db.execute(consulta, (region, tramo)).fetchall()
