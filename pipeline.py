import csv
import sqlite3

with open("datos/regiones.csv", encoding="utf-8", newline="") as archivo:
    catalogo = csv.DictReader(archivo)
    regiones = {fila["region"].strip() for fila in catalogo}

def validar(fila):
    campos = ("id", "region", "edad", "preferencia")

    for campo in campos:
        if not fila.get(campo, "").strip():
            return "incompleta", None

    try:
        edad = int(fila["edad"])
    except ValueError:
        return "edad inválida", None

    region = fila["region"].strip()

    if region not in regiones:
        return "región inválida", None

    opciones = ("Opción A", "Opción B", "Indecisa")
    preferencia = fila["preferencia"].strip()

    if preferencia not in opciones:
        return "preferencia inválida", None

    if edad < 18:
        return "edad inválida", None

    if edad < 20:
        return None, "18–19"

    if not 18 <= edad <= 120:
        return "edad inválida", None

    if edad >= 80:
        return None, "80 o más"

    for inicio in range(20, 80, 5):
        if inicio <= edad <= inicio + 4:
            return None, f"{inicio}–{inicio + 4}"
	
if __name__ == "__main__":
    ids_vistos = set()
    filas_aceptadas = []
    filas_rechazadas = []

    for ruta in ("datos/telefonica.csv", "datos/web.csv"):
        with open(ruta, encoding="utf-8", newline="") as archivo:
            encuestas = csv.DictReader(archivo)

            for fila in encuestas:
                motivo, tramo = validar(fila)
                id_encuesta = fila["id"].strip()

                if motivo is None and id_encuesta in ids_vistos:
                    motivo = "duplicada"

                if motivo is None:
                    ids_vistos.add(id_encuesta)
                    filas_aceptadas.append((
                        ruta, encuestas.line_num, fila["region"].strip(),
                        tramo, fila["preferencia"].strip()
                    ))
                    print(f"{ruta} | {id_encuesta}: aceptada, tramo {tramo}")
                else:
                    filas_rechazadas.append((ruta, encuestas.line_num, motivo))
                    print(f"{ruta} | {id_encuesta}: rechazada, {motivo}")

    aceptadas = len(filas_aceptadas)
    rechazadas = len(filas_rechazadas)
    print(f"\nRecibidas: {aceptadas + rechazadas}")
    print(f"Aceptadas: {aceptadas}")
    print(f"Rechazadas: {rechazadas}")

    with sqlite3.connect("datavoz.sqlite") as conexion:
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS encuestas (
                fuente TEXT, linea INTEGER, region TEXT,
                tramo TEXT, preferencia TEXT
            )
        """)
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS rechazos (
                fuente TEXT, linea INTEGER, motivo TEXT
            )
        """)
        conexion.execute("DELETE FROM encuestas")
        conexion.execute("DELETE FROM rechazos")
        conexion.executemany(
            "INSERT INTO encuestas VALUES (?, ?, ?, ?, ?)", filas_aceptadas
        )
        conexion.executemany(
            "INSERT INTO rechazos VALUES (?, ?, ?)", filas_rechazadas
        )

    conexion.close()
    print("Base guardada en datavoz.sqlite")
