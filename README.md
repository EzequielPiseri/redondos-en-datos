# ¿El Indio cambió su forma de escribir?

*Proyecto 5 de mi serie de 10 proyectos de datos.*

Medí las letras de 30 canciones de Patricio Rey y sus Redonditos de Ricota, 3 por cada uno de sus 10 discos (1985-2000). Las palabras no muestran un cambio claro, pero los renglones se repiten mucho menos desde 1989. Está hecho en Python, sin librerías externas.

![El Indio dejó de repetir tanto sus estribillos](img/redondos.png)

## Qué encontré

**Las canciones pasaron a repetir mucho menos sus renglones.** En los tres primeros discos, cerca de la mitad de los renglones o más ya habían aparecido en la misma canción. Desde 1989, ningún disco llega al 30 %.

| Disco | Año | Renglones repetidos | Palabras distintas* |
|---|---|---|---|
| Gulp! | 1985 | 62 % | 71 % |
| Oktubre | 1986 | 49 % | 78 % |
| Un baión para el ojo idiota | 1988 | 47 % | 79 % |
| ¡Bang! ¡Bang! Estás liquidado | 1989 | 18 % | 85 % |
| La mosca y la sopa | 1991 | 19 % | 79 % |
| Lobo suelto, cordero atado (cordero) | 1993 | 24 % | 83 % |
| Lobo suelto, cordero atado (lobo) | 1993 | 21 % | 80 % |
| Luzbelito | 1996 | 22 % | 78 % |
| Último bondi a Finisterre | 1998 | 29 % | 81 % |
| Momo Sampler | 2000 | 13 % | 81 % |

*Contando cada renglón una sola vez, en tramos de 50 palabras.

**En la variedad de palabras no encontré un cambio claro.** Eso no prueba que no haya cambiado: con 10 discos, un cambio chico no se vería.

## ¿Puede ser casualidad?

Mezclé los discos 10.000 veces y conté cuántas veces aparecía una tendencia igual o más fuerte.

| Medida | Con los 10 discos | Sin Gulp! |
|---|---|---|
| Renglones repetidos | 1,4 % | 6,3 % |
| Palabras distintas | 22,4 % | 85,1 % |

La baja de la repetición es una buena señal, pero parte de su fuerza viene del primer disco.

## Limitaciones

- Son las 3 canciones más escuchadas de cada disco en Spotify al 29/12/2026, no los discos completos. Las que hoy son famosas pueden ser justo las más coreables.
- Usé las letras que muestra Spotify. Si omiten una repetición, el número queda más bajo.
- El corte en 1989 lo vi después de mirar los datos. La prueba mide la tendencia a lo largo de los años, no ese corte.
- Probé varias medidas antes de llegar a esta, y eso aumenta la chance de encontrar algo por azar.
- Los números describen las letras. No dicen por qué cambiaron.

## Cómo correrlo

```
python azar.py
```

Usa `resultados.csv`, que tiene solo números.

Las letras no están en el repositorio porque tienen derechos de autor. Para rehacer la medición, guardá cada una en `letras/<año>-<disco>/<cancion>.txt` y corré `python medir.py`.
