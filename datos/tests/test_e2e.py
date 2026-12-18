import subprocess
import sys
from pathlib import Path

import pytest

from liga import cargar, posiciones

SCRIPT = Path(__file__).parent.parent / "liga.py"


@pytest.mark.e2e
def test_el_script_corre_de_punta_a_punta():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Fecha 1: 10 goles" in salida.stdout


@pytest.mark.e2e
def test_hu1_consulta_tabla_posiciones_desde_csv():
    # Dado
    base = cargar()
    # Cuando
    tabla = posiciones(base)
    # Entonces
    assert len(tabla) == 8
    assert tabla[0] == ("boca-unidos", 4, 2, 1, 1, 0, 4, 1, 3)
    assert tabla[-1] == ("curupay", 0, 2, 0, 0, 2, 0, 3, -3)


@pytest.mark.e2e
def test_hu2_script_muestra_goles_y_posiciones():
    # Dado / Cuando
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)
    # Entonces
    assert "Fecha 1: 10 goles" in salida.stdout
    assert "Fecha 2: 8 goles" in salida.stdout
    assert "Posiciones:" in salida.stdout
    seccion = salida.stdout.split("Posiciones:", maxsplit=1)[1].strip()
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
