import sqlite3

import liga
from liga import cargar, goles_por_fecha


def _crear_base(partidos: list[tuple]) -> sqlite3.Connection:
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", partidos)
    return base


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_posiciones_excluyendo_sin_jugar():
    # Dado
    base = cargar()
    # Cuando
    resultado = liga.posiciones(base)
    # Entonces
    assert resultado == [
        ("boca-unidos", 4, 2, 1, 1, 0, 4, 1, 3),
        ("sportivo", 4, 2, 1, 1, 0, 3, 1, 2),
        ("camba-cua", 4, 2, 1, 1, 0, 4, 3, 1),
        ("mandiyu", 4, 2, 1, 1, 0, 2, 1, 1),
        ("alvear", 3, 2, 1, 0, 1, 1, 3, -2),
        ("boca", 2, 2, 0, 2, 0, 3, 3, 0),
        ("river", 0, 2, 0, 0, 2, 1, 3, -2),
        ("curupay", 0, 2, 0, 0, 2, 0, 3, -3),
    ]


def test_ca2_ordena_por_desempates_y_nombre():
    # Dado
    base = _crear_base([
        (1, "zeta", "perdedor_a", 2, 1),
        (1, "alfa", "perdedor_b", 2, 1),
        (1, "medio", "perdedor_c", 3, 2),
        (1, "alto_dg", "perdedor_d", 2, 0),
    ])
    # Cuando
    resultado = [fila[0] for fila in liga.posiciones(base)]
    # Entonces
    assert resultado == [
        "alto_dg",
        "medio",
        "alfa",
        "zeta",
        "perdedor_c",
        "perdedor_a",
        "perdedor_b",
        "perdedor_d",
    ]


def test_ca3_devuelve_vacio_sin_partidos_jugados():
    # Dado
    base = _crear_base([
        (1, "camba-cua", "river", None, None),
        (1, "mandiyu", "boca", 2, None),
        (1, "alvear", "curupay", None, 2),
    ])
    # Cuando
    resultado = liga.posiciones(base)
    # Entonces
    assert resultado == []


def test_ca3_devuelve_vacio_con_tabla_vacia():
    # Dado
    base = _crear_base([])
    # Cuando
    resultado = liga.posiciones(base)
    # Entonces
    assert resultado == []


def test_ca4_imprime_una_linea_por_equipo_con_sus_valores(capsys):
    # Dado
    filas = liga.posiciones(cargar())
    # Cuando
    liga.imprimir_posiciones(filas)
    # Entonces
    salida = capsys.readouterr().out
    assert salida.startswith("\nPosiciones:\n")
    seccion = salida.split("Posiciones:", maxsplit=1)[1].strip()
    assert seccion.splitlines() == [
        "boca-unidos - 4 pts | PJ:2 G:1 E:1 P:0 GF:4 GC:1 DG:3",
        "sportivo - 4 pts | PJ:2 G:1 E:1 P:0 GF:3 GC:1 DG:2",
        "camba-cua - 4 pts | PJ:2 G:1 E:1 P:0 GF:4 GC:3 DG:1",
        "mandiyu - 4 pts | PJ:2 G:1 E:1 P:0 GF:2 GC:1 DG:1",
        "alvear - 3 pts | PJ:2 G:1 E:0 P:1 GF:1 GC:3 DG:-2",
        "boca - 2 pts | PJ:2 G:0 E:2 P:0 GF:3 GC:3 DG:0",
        "river - 0 pts | PJ:2 G:0 E:0 P:2 GF:1 GC:3 DG:-2",
        "curupay - 0 pts | PJ:2 G:0 E:0 P:2 GF:0 GC:3 DG:-3",
    ]
