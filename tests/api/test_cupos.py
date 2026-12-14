"""RN-CUP · Integridad de cupos (épica O1 · historias SCRUM-22 a SCRUM-26)."""
from concurrent.futures import ThreadPoolExecutor

import pytest

from conftest import Api, codigo, inscritos

pytestmark = pytest.mark.cupo


def test_cp_cup_01_ultimo_cupo_secuencial(api):
    """CP-CUP-01 · SCRUM-23 · RN-CUP-01 · escenario exitoso y de error
    Dado que la sección 1 tiene cupo 1 y ningún inscrito
    Cuando el estudiante 1001 se inscribe y luego el 1002 intenta inscribirse
    Entonces el 1001 obtiene el cupo (201) y el 1002 es rechazado con RN-CUP-01
    """
    st1, _ = api.inscribir(1001, 1)
    st2, c2 = api.inscribir(1002, 1)
    assert st1 == 201
    assert (st2, codigo(c2)) == (409, "RN-CUP-01")
    assert inscritos(1) == 1


@pytest.mark.concurrencia
def test_cp_cup_02_ultimo_cupo_20_simultaneos():
    """CP-CUP-02 · SCRUM-23 / SCRUM-24 · RN-CUP-01 · escenario de concurrencia
    Dado que la sección 1 tiene cupo 1 y ningún inscrito
    Cuando 20 estudiantes distintos (1001–1020) solicitan el cupo al mismo tiempo
    Entonces exactamente una solicitud es aceptada, 19 son rechazadas con RN-CUP-01
    y la base registra 1 inscrito (sin sobrecupo)
    """
    def solicitar(e):
        return Api().inscribir(e, 1)

    with ThreadPoolExecutor(max_workers=20) as ex:
        resultados = list(ex.map(solicitar, range(1001, 1021)))
    aceptadas = sum(1 for st, _ in resultados if st == 201)
    rechazadas = sum(1 for st, c in resultados if st == 409 and codigo(c) == "RN-CUP-01")
    en_base = inscritos(1)
    assert (aceptadas, rechazadas, en_base) == (1, 19, 1), \
        f"Sobrecupo: {aceptadas} aceptadas para 1 cupo; la base registra {en_base} inscritos"


def test_cp_cup_03_retiro_libera_cupo(api):
    """CP-CUP-03 · SCRUM-25 · RN-CUP-01 · escenario alternativo
    Dado que la sección 2 está llena (el estudiante 1500 tiene su único cupo)
    Cuando el 1500 se retira y luego el 1001 se inscribe
    Entonces el retiro libera el cupo y el 1001 lo obtiene (201)
    """
    st0, c0 = api.inscribir(1001, 2)
    assert (st0, codigo(c0)) == (409, "RN-CUP-01")
    _, mat = api.matricula(1500)
    insc = next(i for i in mat["inscripciones"] if i["seccion_id"] == 2)
    st_r, _ = api.retirar(insc["inscripcion_id"])
    st1, _ = api.inscribir(1001, 2)
    assert (st_r, st1) == (200, 201)
    assert inscritos(2) == 1


def test_cp_cup_04_seccion_sin_cupo(api):
    """CP-CUP-04 · SCRUM-37 · RN-CUP-01 · valor límite
    Dado que la sección 51 tiene cupo 0
    Cuando el estudiante 1001 intenta inscribirse
    Entonces es rechazado con RN-CUP-01
    """
    st, c = api.inscribir(1001, 51)
    assert (st, codigo(c)) == (409, "RN-CUP-01")


def test_cp_cup_05_oferta_coincide_con_base(api):
    """CP-CUP-05 · SCRUM-26 · RN-CUP-01 · coherencia de datos
    Dado que el estudiante 1001 tomó el único cupo de la sección 1
    Cuando se consulta la oferta de INF101
    Entonces la sección 1 muestra 0 disponibles y 1 inscrito, igual que la base
    """
    api.inscribir(1001, 1)
    _, oferta = api.oferta("INF101")
    s1 = next(s for s in oferta if s["seccion_id"] == 1)
    assert (s1["inscritos"], s1["disponibles"]) == (inscritos(1), 0)


@pytest.mark.concurrencia
def test_cp_cup_06_varias_secciones_pocos_cupos():
    """CP-CUP-06 · SCRUM-22 · RN-CUP-01 · escenario de concurrencia
    Dado que las secciones 3 a 22 tienen 3 cupos cada una y ningún inscrito
    Cuando 300 estudiantes (1001–1300) se inscriben al mismo tiempo, 15 por sección
    Entonces cada sección acepta exactamente 3, rechaza 12 con RN-CUP-01
    y ninguna queda con sobrecupo en la base
    """
    pares = [(1001 + i, 3 + i // 15) for i in range(300)]

    def solicitar(p):
        return p[1], Api().inscribir(*p)

    with ThreadPoolExecutor(max_workers=50) as ex:
        resultados = list(ex.map(solicitar, pares))
    for s in range(3, 23):
        aceptadas = sum(1 for sec, (st, _) in resultados if sec == s and st == 201)
        rechazadas = sum(1 for sec, (st, c) in resultados if sec == s and st == 409 and codigo(c) == "RN-CUP-01")
        assert (aceptadas, rechazadas, inscritos(s)) == (3, 12, 3), f"Sección {s}: {aceptadas} aceptadas, {inscritos(s)} en base"


@pytest.mark.concurrencia
def test_cp_cup_07_retiro_e_inscripcion_simultaneos(api):
    """CP-CUP-07 · SCRUM-25 · RN-CUP-02 · escenario de concurrencia
    Dado que la sección 2 está llena con el estudiante 1500
    Cuando el 1500 se retira al mismo tiempo que 10 estudiantes (1001–1010) intentan inscribirse
    Entonces el cupo liberado lo toma un solo estudiante: a lo sumo 1 aceptado en la ráfaga,
    y si la ráfaga llegó antes del retiro, el siguiente intento lo toma y el posterior se rechaza
    """
    _, mat = api.matricula(1500)
    insc = next(i for i in mat["inscripciones"] if i["seccion_id"] == 2)

    def tarea(k):
        cliente = Api()
        return ("retiro", cliente.retirar(insc["inscripcion_id"])) if k == 0 else ("insc", cliente.inscribir(1000 + k, 2))

    with ThreadPoolExecutor(max_workers=11) as ex:
        resultados = list(ex.map(tarea, range(11)))
    assert dict(resultados)["retiro"][0] == 200
    aceptadas = sum(1 for t, (st, _) in resultados if t == "insc" and st == 201)
    assert aceptadas <= 1 and inscritos(2) <= 1
    st_a, _ = api.inscribir(1011, 2)
    st_b, c_b = api.inscribir(1012, 2)
    total = aceptadas + (st_a == 201) + (st_b == 201)
    assert total == 1 and inscritos(2) == 1, f"El cupo liberado se asignó {total} veces"
    assert (st_b, codigo(c_b)) == (409, "RN-CUP-01")


def test_cp_cup_08_matricula_mostrada_coincide_con_base(api):
    """CP-CUP-08 · SCRUM-26 · RN-CUP-03 · coherencia de datos (requisito 5)
    Dado que el estudiante 1001 se inscribe en las secciones 1 y 40 y confirma
    Cuando consulta su matrícula
    Entonces ve las dos inscripciones confirmadas y sus créditos, igual que en la base
    """
    import psycopg
    from conftest import DATABASE_URL
    assert api.inscribir(1001, 1)[0] == 201
    assert api.inscribir(1001, 40)[0] == 201
    assert api.confirmar(1001)[0] == 200
    st, mat = api.matricula(1001)
    with psycopg.connect(DATABASE_URL) as conn:
        en_base = conn.execute(
            """SELECT i.id, i.estado, i.seccion_id FROM inscripciones i
               WHERE i.estudiante_id = 1001 AND i.estado <> 'retirada' ORDER BY i.id""").fetchall()
        creditos = conn.execute(
            """SELECT COALESCE(SUM(c.creditos), 0) FROM inscripciones i JOIN secciones s ON s.id = i.seccion_id
               JOIN cursos c ON c.codigo = s.curso WHERE i.estudiante_id = 1001 AND i.estado <> 'retirada'""").fetchone()[0]
    mostradas = [(i["inscripcion_id"], i["estado"], i["seccion_id"]) for i in mat["inscripciones"]]
    assert st == 200
    assert mostradas == [tuple(r) for r in en_base]
    assert all(e == "confirmada" for _, e, _ in mostradas) and len(mostradas) == 2
    assert mat["creditos"] == creditos
