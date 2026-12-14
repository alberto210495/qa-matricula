"""RN-PRE · Prerrequisitos (épica O2 · historias SCRUM-27 a SCRUM-29)."""
import pytest

from conftest import codigo

pytestmark = pytest.mark.prerrequisitos


def test_cp_pre_01_prerrequisito_aprobado(api):
    """CP-PRE-01 · SCRUM-28 · RN-PRE-01 · escenario exitoso
    Dado que el estudiante 2001 aprobó INF101
    Cuando se inscribe en INF102 (sección 30)
    Entonces la inscripción es aceptada (201)
    """
    st, _ = api.inscribir(2001, 30)
    assert st == 201


def test_cp_pre_02_prerrequisito_reprobado(api):
    """CP-PRE-02 · SCRUM-28 · RN-PRE-01 · escenario de error
    Dado que el estudiante 2002 reprobó INF101
    Cuando intenta inscribirse en INF102 (sección 30)
    Entonces es rechazado con RN-PRE-01
    """
    st, c = api.inscribir(2002, 30)
    assert (st, codigo(c)) == (409, "RN-PRE-01")


def test_cp_pre_03_sin_historial(api):
    """CP-PRE-03 · SCRUM-28 · RN-PRE-01 · escenario de error
    Dado que el estudiante 2003 no tiene historial
    Cuando intenta inscribirse en INF102 (sección 30)
    Entonces es rechazado con RN-PRE-01
    """
    st, c = api.inscribir(2003, 30)
    assert (st, codigo(c)) == (409, "RN-PRE-01")


def test_cp_pre_04_prerrequisito_en_curso(api):
    """CP-PRE-04 · SCRUM-28 · RN-PRE-01 · escenario alternativo
    Dado que el estudiante 2004 tiene INF101 en curso (no aprobado)
    Cuando intenta inscribirse en INF102 (sección 30)
    Entonces es rechazado con RN-PRE-01, porque solo cuenta un curso aprobado
    """
    st, c = api.inscribir(2004, 30)
    assert (st, codigo(c)) == (409, "RN-PRE-01")


def test_cp_pre_05_varios_prerrequisitos_incompletos(api):
    """CP-PRE-05 · SCRUM-29 · RN-PRE-01 · escenario de error
    Dado que el estudiante 2005 aprobó INF102 pero no MAT101
    Cuando intenta inscribirse en INF202 (sección 32), que requiere ambos
    Entonces es rechazado con RN-PRE-01
    """
    st, c = api.inscribir(2005, 32)
    assert (st, codigo(c)) == (409, "RN-PRE-01")


def test_cp_pre_06_varios_prerrequisitos_completos(api):
    """CP-PRE-06 · SCRUM-29 · RN-PRE-01 · escenario exitoso
    Dado que el estudiante 2006 aprobó INF102 y MAT101
    Cuando se inscribe en INF202 (sección 32)
    Entonces la inscripción es aceptada (201)
    """
    st, _ = api.inscribir(2006, 32)
    assert st == 201


def test_cp_pre_07_cadena_con_eslabon_en_curso(api):
    """CP-PRE-07 · SCRUM-29 · RN-PRE-01 · escenario alternativo
    Dado que el estudiante 2007 aprobó INF101 e INF102 y tiene INF201 en curso
    Cuando intenta inscribirse en INF301 (sección 33), que requiere INF201
    Entonces es rechazado con RN-PRE-01
    """
    st, c = api.inscribir(2007, 33)
    assert (st, codigo(c)) == (409, "RN-PRE-01")


def test_cp_pre_08_cadena_completa(api):
    """CP-PRE-08 · SCRUM-29 · RN-PRE-01 · escenario exitoso
    Dado que el estudiante 2008 aprobó INF101, INF102 e INF201
    Cuando se inscribe en INF301 (sección 33)
    Entonces la inscripción es aceptada (201)
    """
    st, _ = api.inscribir(2008, 33)
    assert st == 201


def test_cp_pre_09_nivel_intermedio_sin_requisito(api):
    """CP-PRE-09 · SCRUM-29 · RN-PRE-02 · cadena, nivel intermedio, escenario de error
    Dado que INF201 requiere INF102 y el estudiante 2001 solo aprobó INF101
    Cuando intenta inscribirse en INF201 (sección 31)
    Entonces es rechazado con RN-PRE-01 porque le falta el eslabón INF102
    """
    st, c = api.inscribir(2001, 31)
    assert (st, codigo(c)) == (409, "RN-PRE-01")


def test_cp_pre_10_nivel_intermedio_con_requisito(api):
    """CP-PRE-10 · SCRUM-29 · RN-PRE-02 · cadena, nivel intermedio, escenario exitoso
    Dado que INF201 requiere INF102 y el estudiante 2006 aprobó INF102
    Cuando se inscribe en INF201 (sección 31)
    Entonces la inscripción es aceptada (201)
    """
    st, _ = api.inscribir(2006, 31)
    assert st == 201
