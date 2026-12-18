# Revisión: `datos/specs/tabla-posiciones`

**Veredicto:** Aprobada con observaciones menores (sin bugs funcionales ni código artificial).

## 1. Historias de usuario (E2E)
- **HU-1** — Cumplida: `datos/tests/test_e2e.py::test_hu1_consulta_tabla_posiciones_desde_csv` (`@pytest.mark.e2e`).
- **HU-2** — Cumplida: `datos/tests/test_e2e.py::test_hu2_script_muestra_goles_y_posiciones` (`@pytest.mark.e2e`). Nota: solo valida las líneas de `boca-unidos` y `curupay` (no los 8 equipos ni su orden).

## 2. Criterios de aceptación (tests)
- **CA-1** — Cumplido: `datos/tests/test_liga.py::test_ca1_calcula_posiciones_excluyendo_sin_jugar` (8 equipos, 9 columnas, 3/1/0, excluye fecha 3; cálculos verificados contra `data/partidos.csv`).
- **CA-2** — Cumplido: `datos/tests/test_liga.py::test_ca2_ordena_por_desempates_y_nombre` (cubre puntos DESC, DG DESC, GF DESC y nombre ASC).
- **CA-3** — Parcial: `datos/tests/test_liga.py::test_ca3_devuelve_vacio_sin_partidos_jugados` prueba `(None, None)` y `(2, None)`, pero no una tabla vacía (0 filas) ni `(None, 2)`.
- **CA-4** — Parcial: `datos/tests/test_liga.py::test_ca4_imprime_goles_y_tabla_posiciones` valida goles y orden de los 8 equipos con `seccion.index(...)`, pero no que exista exactamente una línea por equipo ni sus valores numéricos.

## 3. T3 (prueba humana) antes de los E2E
- **No verificable** desde archivos: `T3` está marcada `[x]` en `datos/specs/tabla-posiciones/tasks.md`, pero sin historial git ni marcas de tiempo no es posible confirmar que se haya aprobado antes de escribir `datos/tests/test_e2e.py`.

## 4. Estado de `tasks.md`, `spec.md` y `README.md`
- `datos/specs/tabla-posiciones/tasks.md`: T1–T5 todas marcadas `[x]`.
- `datos/specs/tabla-posiciones/spec.md`: `**Estado:** implementada` (coincide con T5).
- `datos/README.md`: sección `## Tabla de posiciones (implementado)` agregada con resumen y comandos.

## 5. Cumplimiento de estándares
**`docs/estandares/general.md`**
- **Idioma y nombres:** OK (dominio en español, sin tildes ni ñ en identificadores/archivos).
- **Límites:** Todos cumplidos (`liga.py`: 57/150 líneas, función máx. `cargar` 20/20, máx. 2 parámetros, anidamiento máx. 1; `posiciones.sql`: 22/25; `test_liga.py`: 99/200; `test_e2e.py`: 40/200).
- **Código limpio:** OK (sin `TODO`, sin código comentado, sin `print` de debug).
- **Tests (hallazgos):**
  - Tensión entre `general.md` ("E2E: uno solo por tarea, del caso principal") y `tasks.md` ("una prueba por historia"): `test_e2e.py` tiene 2 E2E nuevos (`test_hu1`, `test_hu2`) además del preexistente `test_el_script_corre_de_punta_a_punta`.
  - `test_ca4_imprime_goles_y_tabla_posiciones` ejecuta `subprocess.run` dentro de `test_liga.py` (sin `@pytest.mark.e2e`), solapándose parcialmente con `test_hu2`.
  - List comprehension menor en `test_ca2` (`[fila[0] for fila in ...]`).
  - Import mixto en `test_liga.py` (`import liga` + `from liga import cargar, goles_por_fecha`).

**`docs/estandares/datos.md`**
- **Arquitectura, nombres, `pathlib.Path`, docstrings, pytest, sin deps nuevas:** OK.
- **SQL (`datos/sql/posiciones.sql`):** MAYÚSCULAS, sin `SELECT *`, alias `AS`, `NULL` explícito y ≤25 líneas (22): OK.
  - Observaciones menores: líneas 2 y 6 agrupan las 3 columnas en la misma línea de `SELECT` (inconsistente con líneas 10–19); línea 11 tiene alias redundante `equipo AS equipo`; literales `3/1/0` propios de SQLite.
- **Python (`datos/liga.py`):**
  - Type hints presentes en funciones nuevas (`list[tuple]`, genérico pero coincidente con `plan.md`).
  - Se extrajo `imprimir_posiciones` (no prevista en `plan.md`, que decía un bloque en `__main__`, ni en la descripción "solo llama a `consultar`" de `datos.md`, aunque es razonable para mantener limpio `__main__`).

## 6. Casos borde sin test
- Base/tabla `partidos` vacía (0 filas), mencionado explícitamente en `CA-3`.
- Partido con `goles_local = NULL` y `goles_visitante` informado (caso simétrico a `(2, None)`).
- Partido parcialmente `NULL` mezclado con partidos jugados del mismo equipo.
- Empate `0-0`.

## 7. Código solo para pasar tests
- **No se detecta** código de producción artificial o hardcodeado. Solo hay solapamiento menor entre `test_ca4` y `test_hu2`.

## 8. Cambios fuera de alcance
- **Ninguno detectado** en los archivos revisados (`sql/goles_por_fecha.sql` y `data/partidos.csv` conservan su contenido esperado; no se agregaron filtros ni desempates extra).
- **Límite de verificación:** sin acceso a shell/`git diff` no se puede confirmar que no existan otros archivos modificados fuera de la lista revisada.
