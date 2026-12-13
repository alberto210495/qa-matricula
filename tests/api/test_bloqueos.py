"""RN-BLO · Bloqueos financieros y académicos (épica O4 · historias SCRUM-32 a SCRUM-34)."""
import pytest

from conftest import codigo, inscritos

pytestmark = pytest.mark.bloqueos


def test_cp_blo_01_bloqueo_financiero(api):
    """CP-BLO-01 · SCRUM-33 · RN-BLO-01 · escenario de error
    Dado que el estudiante 4001 tiene un bloqueo financiero activo en Tesorería
    Cuando intenta inscribirse en la sección 40
    Entonces es rechazado con RN-BLO-01
    """
    st, c = api.inscribir(4001, 40)
    assert (st, codigo(c)) == (409, "RN-BLO-01")


def test_cp_blo_02_bloqueo_academico(api):
    """CP-BLO-02 · SCRUM-33 · RN-BLO-02 · escenario de error
    Dado que el estudiante 4002 tiene un bloqueo académico activo
    Cuando intenta inscribirse en la sección 40
    Entonces es rechazado con RN-BLO-02
    """
    st, c = api.inscribir(4002, 40)
    assert (st, codigo(c)) == (409, "RN-BLO-02")


def test_cp_blo_03_ambos_bloqueos(api):
    """CP-BLO-03 · SCRUM-33 · RN-BLO-01/02 · escenario alternativo
    Dado que el estudiante 4003 tiene bloqueo académico y financiero
    Cuando intenta inscribirse en la sección 40
    Entonces es rechazado por un bloqueo (RN-BLO-01 o RN-BLO-02)
    """
    st, c = api.inscribir(4003, 40)
    assert st == 409 and codigo(c) in {"RN-BLO-01", "RN-BLO-02"}


def test_cp_blo_04_bloqueo_levantado(api):
    """CP-BLO-04 · SCRUM-33 · RN-BLO-01 · escenario exitoso
    Dado que el bloqueo financiero del estudiante 4004 ya fue levantado
    Cuando se inscribe en la sección 40 y confirma
    Entonces la inscripción y la confirmación son aceptadas
    """
    st1, _ = api.inscribir(4004, 40)
    st2, _ = api.confirmar(4004)
    assert (st1, st2) == (201, 200)


def test_cp_blo_05_bloqueo_a_mitad_de_la_matricula(api):
    """CP-BLO-05 · SCRUM-34 · RN-BLO-03 · escenario de excepción
    Dado que el estudiante 4005 apartó un cupo en la sección 40 sin bloqueos
    Cuando Tesorería le aplica un bloqueo y luego intenta confirmar
    Entonces la confirmación es rechazada con RN-BLO-03 y el cupo apartado se libera
    """
    st1, _ = api.inscribir(4005, 40)
    assert st1 == 201
    api.bloquear(4005, True, "Saldo pendiente")
    st2, c2 = api.confirmar(4005)
    assert (st2, codigo(c2)) == (409, "RN-BLO-03")
    assert inscritos(40) == 0
