import re
from pathlib import Path

VENTANA = 100


def palabras(texto):
    """Separa un texto en palabras, en minúscula y sin signos."""
    return re.findall(r"[a-záéíóúüñ]+", texto.lower())


def variedad(lista):
    """% de palabras distintas en tramos de 100, promediado."""
    tramos = []
    for inicio in range(len(lista) - VENTANA + 1):
        tramo = lista[inicio:inicio + VENTANA]
        tramos.append(100 * len(set(tramo)) / VENTANA)
    return sum(tramos) / len(tramos)


for disco in sorted(Path("letras").iterdir()):
    todas = []
    for cancion in sorted(disco.glob("*.txt")):
        todas += palabras(cancion.read_text(encoding="utf-8"))

    simple = 100 * len(set(todas)) / len(todas)
    print(disco.name, len(todas), "palabras |", round(simple), "% simple |", round(variedad(todas)), "% en tramos")