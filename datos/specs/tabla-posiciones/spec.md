# Tabla de posiciones

**Módulo:** `datos/`
**Estado:** implementada

## Problema
Hoy `datos/` solo calcula goles por fecha. Falta consultar y mostrar la tabla de posiciones del torneo a partir de `data/partidos.csv`.

## Decisiones
- Puntaje: 3 por victoria, 1 por empate, 0 por derrota.
- Columnas por tupla: `(equipo, puntos, partidos_jugados, ganados, empatados, perdidos, goles_favor, goles_contra, diferencia_goles)`.
- Orden y desempate: `puntos` DESC, `diferencia_goles` DESC, `goles_favor` DESC, `equipo` ASC.
- Partidos con `goles_local` o `goles_visitante` en `NULL` se excluyen; sin partidos jugados devuelve `[]`.
- `python liga.py` mantiene `goles_por_fecha` y agrega debajo la tabla de posiciones en texto simple (una línea por equipo).

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | hincha | consultar la tabla de posiciones con `posiciones(base)` | saber el ranking y estadísticas de cada equipo |
| HU-2 | usuario de consola | ver la tabla al ejecutar `python liga.py` | revisarla junto con los goles por fecha |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | `data/partidos.csv` (con fecha 3 sin jugar) | llamo a `posiciones(cargar())` | devuelve los 8 equipos con `(equipo, puntos, partidos_jugados, ganados, empatados, perdidos, goles_favor, goles_contra, diferencia_goles)` usando 3/1/0 y excluyendo `NULL` |
| CA-2 | HU-1 | partidos con empates en puntos, DG y GF | llamo a `posiciones(base)` | ordena por `puntos` DESC, `diferencia_goles` DESC, `goles_favor` DESC y `equipo` ASC |
| CA-3 | HU-1 | base vacía o solo con goles `NULL` | llamo a `posiciones(base)` | devuelve `[]` |
| CA-4 | HU-2 | `data/partidos.csv` | ejecuto `python liga.py` | imprime `goles_por_fecha` y debajo la tabla de posiciones ordenada (una línea por equipo) |

## Fuera de alcance
- Filtros por fecha.
- Desempate por enfrentamiento directo o tablas local/visitante.
- Cambios en `data/partidos.csv` o `sql/goles_por_fecha.sql`.
