"""RN-HOR · Choques de horario (épica O3 · historias SCRUM-30 y SCRUM-31).

Base: la sección 40 se imparte el lunes de 13:00 a 15:00. Cada caso inscribe primero
al estudiante en la sección 40 y luego intenta la segunda sección.
"""
import pytest

from conftest import codigo

pytestmark = pytest.mark.horario

CASOS = [
    # id, estudiante, sección, descripción, ¿choca?
    ("CP-HOR-01", 3001, 41, "lunes 13:00–15:00, mismo horario", True),
    ("CP-HOR-02", 3002, 42, "lunes 14:00–16:00, inicia dentro de la base", True),
    ("CP-HOR-03", 3003, 43, "lunes 12:00–14:00, inicia antes y se traslapa", True),
    ("CP-HOR-04", 3004, 44, "lunes 13:30–14:30, contenida en la base", True),
    ("CP-HOR-05", 3005, 47, "lunes 11:00–17:00, contiene a la base", True),
    ("CP-HOR-06", 3006, 45, "lunes 15:00–17:00, contigua", False),
    ("CP-HOR-07", 3007, 46, "martes 13:00–15:00, otro día", False),
]


@pytest.mark.parametrize("cp, estudiante, seccion, descripcion, choca", CASOS, ids=[c[0] for c in CASOS])
def test_choque_de_horario(api, cp, estudiante, seccion, descripcion, choca):
    """CP-HOR-01 a 07 · SCRUM-31 · RN-HOR-01
    Dado que el estudiante está inscrito en la sección 40 (lunes 13:00–15:00)
    Cuando intenta inscribirse en una sección con otro horario
    Entonces se rechaza con RN-HOR-01 si los horarios se traslapan
    y se acepta (201) si son contiguos o de otro día
    """
    st0, _ = api.inscribir(estudiante, 40)
    assert st0 == 201
    st, c = api.inscribir(estudiante, seccion)
    if choca:
        assert (st, codigo(c)) == (409, "RN-HOR-01"), f"{cp}: {descripcion} debería chocar"
    else:
        assert st == 201, f"{cp}: {descripcion} no debería chocar"
