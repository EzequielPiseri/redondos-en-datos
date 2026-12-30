from pathlib import Path

from palabras import palabras


def lineas_repetidas(texto):
    """% de renglones que ya habían aparecido antes en la canción."""
    renglones = [" ".join(palabras(r)) for r in texto.splitlines()]
    renglones = [r for r in renglones if r]
    return 100 * (len(renglones) - len(set(renglones))) / len(renglones)


print("\ndisco / canción | palabras | % distintas | % renglones repetidos")
for archivo in sorted(Path("letras").glob("*/*.txt")):
    texto = archivo.read_text(encoding="utf-8")
    todas = palabras(texto)
    distintas = 100 * len(set(todas)) / len(todas)
    print(f"{archivo.parent.name} / {archivo.stem} | {len(todas)} | {distintas:.0f} | {lineas_repetidas(texto):.0f}")