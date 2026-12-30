"""Lee las letras (que no se publican) y guarda solo los números en resultados.csv."""
import csv
import re
from pathlib import Path

VENTANA = 50


def palabras(texto):
    """Separa un texto en palabras, en minúscula y sin signos."""
    return re.findall(r"[a-záéíóúüñ]+", texto.lower())


def renglones(texto):
    """Lista de renglones, sin signos ni renglones vacíos."""
    limpios = [" ".join(palabras(r)) for r in texto.splitlines()]
    return [r for r in limpios if r]


def variedad(lista):
    """% de palabras distintas en tramos de 50, promediado."""
    tramos = []
    for inicio in range(max(1, len(lista) - VENTANA + 1)):
        tramo = lista[inicio:inicio + VENTANA]
        tramos.append(100 * len(set(tramo)) / len(tramo))
    return sum(tramos) / len(tramos)


with open("resultados.csv", "w", newline="", encoding="utf-8") as archivo:
    tabla = csv.writer(archivo)
    tabla.writerow(["anio", "disco", "cancion", "palabras", "renglones_repetidos", "palabras_sin_repetir", "variedad_sin_repetir"])

    for letra in sorted(Path("letras").glob("*/*.txt")):
        anio, disco = letra.parent.name.split("-", 1)
        texto = letra.read_text(encoding="utf-8")
        todos = renglones(texto)
        unicos = list(dict.fromkeys(todos))   # cada renglón una sola vez, en orden

        repetidos = 100 * (len(todos) - len(unicos)) / len(todos)
        sin_repetir = " ".join(unicos).split()
        tabla.writerow([anio, disco, letra.stem, len(palabras(texto)), round(repetidos),
                        len(sin_repetir), round(variedad(sin_repetir))])

print("Listo: resultados.csv")
