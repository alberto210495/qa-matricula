"""Configuración común de las pruebas de API de MatriculaRef.

Cada prueba arranca con la base en el estado inicial: antes de cada caso se ejecuta
data/seed/seed.sql (el mismo reinicio que data/reset.ps1).

Variables de entorno:
  BASE_URL       API de matrícula        (por defecto http://localhost:8000)
  TESORERIA_URL  Tesorería simulada      (por defecto http://localhost:8001)
  DATABASE_URL   PostgreSQL del ambiente (por defecto postgresql://matricula:matricula@localhost:5432/matricula)
"""
import os
from pathlib import Path

import psycopg
import pytest
import requests

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")
TESORERIA_URL = os.getenv("TESORERIA_URL", "http://localhost:8001")
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://matricula:matricula@localhost:5432/matricula")
SEED = (Path(__file__).resolve().parents[2] / "data" / "seed" / "seed.sql").read_text(encoding="utf-8")


class Api:
    """Cliente mínimo de la API; devuelve (status, cuerpo)."""

    def __init__(self):
        self.s = requests.Session()

    def _r(self, metodo, url, **kw):
        r = self.s.request(metodo, url, timeout=15, **kw)
        try:
            cuerpo = r.json()
        except ValueError:
            cuerpo = r.text
        return r.status_code, cuerpo

    def inscribir(self, estudiante, seccion):
        return self._r("POST", f"{BASE_URL}/inscripciones", json={"estudiante_id": estudiante, "seccion_id": seccion})

    def retirar(self, inscripcion_id):
        return self._r("DELETE", f"{BASE_URL}/inscripciones/{inscripcion_id}")

    def confirmar(self, estudiante):
        return self._r("POST", f"{BASE_URL}/estudiantes/{estudiante}/confirmar")

    def cancelar(self, estudiante):
        return self._r("POST", f"{BASE_URL}/estudiantes/{estudiante}/cancelar")

    def matricula(self, estudiante):
        return self._r("GET", f"{BASE_URL}/estudiantes/{estudiante}/matricula")

    def oferta(self, curso=None):
        return self._r("GET", f"{BASE_URL}/oferta", params={"curso": curso} if curso else None)

    def bloquear(self, estudiante, bloqueado=True, motivo="prueba"):
        return self._r("PUT", f"{TESORERIA_URL}/bloqueos/{estudiante}", json={"bloqueado": bloqueado, "motivo": motivo})


def codigo(cuerpo):
    """Código de la regla incumplida en un rechazo 409/404."""
    return cuerpo.get("detail", {}).get("codigo") if isinstance(cuerpo, dict) else None


def inscritos(seccion_id):
    """Inscripciones activas de una sección, leídas directamente de la base."""
    with psycopg.connect(DATABASE_URL) as conn:
        return conn.execute(
            "SELECT COUNT(*) FROM inscripciones WHERE seccion_id = %s AND estado IN ('apartada','confirmada')",
            (seccion_id,)).fetchone()[0]


@pytest.fixture(scope="session")
def version():
    r = requests.get(f"{BASE_URL}/salud", timeout=10)
    assert r.status_code == 200, "La API no responde: levante el ambiente con docker compose"
    return r.json()["version"]


@pytest.fixture(autouse=True)
def base_inicial(version):
    """Precondición de todos los casos: base reiniciada al estado inicial."""
    with psycopg.connect(DATABASE_URL, autocommit=True) as conn:
        conn.execute(SEED)
    yield


@pytest.fixture
def api():
    return Api()


def pytest_html_report_title(report):
    report.title = "Pruebas de API · MatriculaRef"


def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend([f"<p>API: {BASE_URL} · Tesorería: {TESORERIA_URL}</p>"])


# ---------- Informe HTML: columna con el caso de prueba y su escenario ----------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    salida = yield
    rep = salida.get_result()
    doc = (item.function.__doc__ or "").strip().splitlines()
    caso = doc[0].strip() if doc else item.name
    if hasattr(item, "callspec") and "cp" in item.callspec.params:
        caso = f"{item.callspec.params['cp']} · {item.callspec.params['descripcion']}"
    rep.caso = caso
    rep.escenario = " ".join(l.strip() for l in doc[1:])


def pytest_html_results_table_header(cells):
    cells.insert(1, "<th>Caso</th>")


def pytest_html_results_table_row(report, cells):
    cells.insert(1, f"<td>{getattr(report, 'caso', '')}</td>")
