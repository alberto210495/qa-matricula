"""RN-LIM · Créditos, secciones cerradas, duplicados y cancelación (épica O5 · historia SCRUM-37)."""
import pytest

from conftest import codigo, inscritos

pytestmark = pytest.mark.limites


def test_cp_lim_01_creditos_en_el_limite(api):
    """CP-LIM-01 · SCRUM-37 · RN-LIM-01 · valor límite exitoso
    Dado que el estudiante 5001 tiene 14 créditos y el máximo es 18
    Cuando se inscribe en CRD206 (4 créditos, sección 65)
    Entonces la inscripción es aceptada: 18 créditos no supera el máximo
    """
    st, _ = api.inscribir(5001, 65)
    assert st == 201


def test_cp_lim_02_creditos_sobre_el_limite(api):
    """CP-LIM-02 · SCRUM-37 · RN-LIM-01 · valor límite de error
    Dado que el estudiante 5002 tiene 16 créditos y el máximo es 18
    Cuando intenta inscribirse en CRD206 (4 créditos, sección 65)
    Entonces es rechazado con RN-LIM-01: 20 créditos supera el máximo
    """
    st, c = api.inscribir(5002, 65)
    assert (st, codigo(c)) == (409, "RN-LIM-01")


def test_cp_lim_03_seccion_cerrada(api):
    """CP-LIM-03 · SCRUM-37 · RN-LIM-02 · escenario de error
    Dado que la sección 50 está cerrada
    Cuando el estudiante 3008 intenta inscribirse
    Entonces es rechazado con RN-LIM-02
    """
    st, c = api.inscribir(3008, 50)
    assert (st, codigo(c)) == (409, "RN-LIM-02")


def test_cp_lim_04_inscripcion_duplicada(api):
    """CP-LIM-04 · SCRUM-37 · DUPLICADA · escenario de error
    Dado que el estudiante 3009 ya está inscrito en la sección 40
    Cuando intenta inscribirse de nuevo en la misma sección
    Entonces es rechazado con DUPLICADA
    """
    api.inscribir(3009, 40)
    st, c = api.inscribir(3009, 40)
    assert (st, codigo(c)) == (409, "DUPLICADA")


def test_cp_lim_05_cancelar_libera_cupos(api):
    """CP-LIM-05 · SCRUM-37 · RN-LIM-03 · escenario alternativo
    Dado que el estudiante 1001 apartó el único cupo de la sección 1
    Cuando cancela el proceso de matrícula
    Entonces el cupo se libera y el estudiante 1002 puede tomarlo
    """
    api.inscribir(1001, 1)
    st_c, _ = api.cancelar(1001)
    st, _ = api.inscribir(1002, 1)
    assert (st_c, st) == (200, 201)
    assert inscritos(1) == 1


def test_cp_lim_06_estudiante_inexistente(api):
    """CP-LIM-06 · SCRUM-37 · ESTUDIANTE_NO_EXISTE · escenario de error
    Dado un identificador de estudiante que no existe (999999)
    Cuando intenta inscribirse en la sección 40
    Entonces la API responde 404 ESTUDIANTE_NO_EXISTE
    """
    st, c = api.inscribir(999999, 40)
    assert (st, codigo(c)) == (404, "ESTUDIANTE_NO_EXISTE")


def test_cp_lim_07_un_credito_sobre_el_limite(api):
    """CP-LIM-07 · SCRUM-37 · RN-LIM-01 · valor límite exacto (máximo + 1)
    Dado que el estudiante 5002 tiene 16 créditos y el máximo es 18
    Cuando intenta inscribirse en GEN095 (3 créditos, sección 45)
    Entonces es rechazado con RN-LIM-01: 19 créditos supera el máximo por uno
    """
    st, c = api.inscribir(5002, 45)
    assert (st, codigo(c)) == (409, "RN-LIM-01")
