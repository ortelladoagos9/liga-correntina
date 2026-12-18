# Plan: Tabla de posiciones

**Módulo:** `datos/`
**Spec:** `spec.md`

## Archivo de código
Según `datos/README.md`:
- `datos/sql/posiciones.sql` (consulta nueva)
- `datos/liga.py` (función `posiciones` e impresión en `__main__`)

## Enfoque
- Crear `sql/posiciones.sql` con un CTE `resultados` que proyecte cada partido jugado (`goles_local IS NOT NULL AND goles_visitante IS NOT NULL`) en dos filas (`UNION ALL`: local y visitante), luego agrupar por `equipo` calculando puntos, PJ, G, E, P, GF, GC y DG, y ordenar por los 4 criterios de desempate.
- Agregar `posiciones(base: sqlite3.Connection) -> list[tuple]` en `liga.py` delegando en `consultar(base, "posiciones")`, y un bloque de impresión en `__main__` debajo de `goles_por_fecha`.

## Estándares que aplican
- `sql/posiciones.sql`: palabras clave en MAYÚSCULA, una cláusula por línea, columnas explícitas (sin `SELECT *`), alias con `AS`, `NULL` tratado explícitamente, máximo 25 líneas.
- `liga.py`: `snake_case`, type hints y docstring de una línea en la función nueva, funciones <= 20 líneas, sin dependencias nuevas.
- Tests: `test_ca<N>_<frase>` en `tests/test_liga.py` (estructura Dado/Cuando/Entonces) y E2E con `@pytest.mark.e2e` en `tests/test_e2e.py`.

## Riesgos y casos borde
- Partido con un solo campo de gol en `NULL` (ej. `goles_local = 2, goles_visitante = NULL`): se filtra exigiendo ambos `IS NOT NULL`.
- Base sin partidos jugados: `GROUP BY` sobre conjunto vacío devuelve `[]`.
- Empate triple en puntos, DG y GF: se resuelve alfabéticamente por `equipo ASC`.
