"""Compara los discos y prueba si la tendencia puede ser azar."""
import csv
import random

VECES = 10_000


def promedio(lista):
    return sum(lista) / len(lista)


def correlacion(x, y):
    """Entre -1 y 1: qué tan juntas suben o bajan dos listas."""
    mx, my = promedio(x), promedio(y)
    arriba = sum((a - mx) * (b - my) for a, b in zip(x, y))
    abajo = (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** 0.5
    return arriba / abajo


def probar(anios, valores):
    """Mezcla los discos y cuenta cuántas veces sale una tendencia igual o más fuerte."""
    random.seed(42)
    real = correlacion(anios, valores)
    iguales_o_mas = 0
    for _ in range(VECES):
        mezclada = random.sample(valores, len(valores))
        if abs(correlacion(anios, mezclada)) >= abs(real) - 1e-9:
            iguales_o_mas += 1
    return real, 100 * iguales_o_mas / VECES


discos = {}
with open("resultados.csv", encoding="utf-8") as archivo:
    for fila in csv.DictReader(archivo):
        discos.setdefault((int(fila["anio"]), fila["disco"]), []).append(fila)

anios = [anio for anio, _ in discos]
for medida in ["renglones_repetidos", "variedad_sin_repetir"]:
    valores = [promedio([float(f[medida]) for f in filas]) for filas in discos.values()]
    print("\n" + medida)
    for (anio, disco), valor in zip(discos, valores):
        print(f"  {anio} {disco:12} {valor:3.0f} %")

    real, azar = probar(anios, valores)
    print(f"  correlación {real:.2f}, por azar {azar:.1f} %")
    real, azar = probar(anios[1:], valores[1:])
    print(f"  sin el primer disco {real:.2f}, por azar {azar:.1f} %")
