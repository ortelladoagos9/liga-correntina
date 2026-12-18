# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

Probar a mano: `python liga.py`

## Tabla de posiciones (implementado)

- `sql/posiciones.sql`: calcula `(equipo, puntos, partidos_jugados, ganados, empatados, perdidos, goles_favor, goles_contra, diferencia_goles)` con puntaje 3/1/0, excluye partidos con goles `NULL` y ordena por `puntos` DESC, `diferencia_goles` DESC, `goles_favor` DESC y `equipo` ASC.
- `liga.py`: agrega `posiciones(base)` e imprime la tabla debajo de `goles_por_fecha` al ejecutar `python liga.py`.
- Tests: `python -m pytest -m "not e2e"` (unitarios) y `python -m pytest -m e2e` (E2E).
