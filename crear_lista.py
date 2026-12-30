import csv
from datetime import date
from pathlib import Path

with open("canciones.csv", "w", newline="", encoding="utf-8") as archivo:
    tabla = csv.writer(archivo)
    tabla.writerow(["disco", "cancion", "elegida_el"])
    for letra in sorted(Path("letras").glob("*/*.txt")):
        tabla.writerow([letra.parent.name, letra.stem, date.today()])

print("Listo: canciones.csv")