"""Genera docs/casos_de_prueba.md: el catálogo de casos con sus resultados reales.

Lee el escenario Dado / Cuando / Entonces de cada prueba en tests/api y los resultados
de las corridas guardadas en evidencias/pytest_v*.xml (JUnit).
Uso (desde la raíz del repositorio):  python tests/api/catalogo.py
"""
import ast
import re
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PRUEBAS = Path(__file__).resolve().parent
TILDES = {"ultimo": "último", "seccion": "sección", "simultaneos": "simultáneos", "eslabon": "eslabón",
          "academico": "académico", "matricula": "matrícula", "creditos": "créditos", "limite": "límite"}
RESPONSABLE = "Alberto León Rojas (automatización)"


def casos():
    for archivo in sorted(PRUEBAS.glob("test_*.py")):
        arbol = ast.parse(archivo.read_text(encoding="utf-8"))
        tabla_hor = None
        for nodo in arbol.body:
            if isinstance(nodo, ast.Assign) and getattr(nodo.targets[0], "id", "") == "CASOS":
                tabla_hor = ast.literal_eval(nodo.value)
        for nodo in arbol.body:
            if not (isinstance(nodo, ast.FunctionDef) and nodo.name.startswith("test_")):
                continue
            doc = (ast.get_docstring(nodo) or "").splitlines()
            cab, escenario = doc[0], [l.strip() for l in doc[1:] if l.strip()]
            if tabla_hor and "parametrize" in ast.unparse(nodo.decorator_list[0]):
                historia, regla = cab.split(" · ")[1:3]
                for cp, est, sec, desc, choca in tabla_hor:
                    yield {
                        "id": cp, "historia": historia, "regla": regla, "archivo": archivo.name,
                        "prueba": f"{nodo.name}[{cp}]",
                        "objetivo": f"Choque de horario: {desc}",
                        "dado": f"el estudiante {est} está inscrito en la sección 40 (lunes 13:00–15:00)",
                        "cuando": f"intenta inscribirse en la sección {sec} ({desc})",
                        "entonces": "rechazo 409 RN-HOR-01" if choca else "inscripción aceptada (201)",
                    }
                continue
            partes = cab.split(" · ")
            texto = " ".join(escenario)
            m = re.match(r"Dado (?:que )?(.*?) Cuando (.*?) Entonces (.*)", texto)
            yield {
                "id": partes[0], "historia": partes[1], "regla": partes[2] if len(partes) > 2 else "—",
                "archivo": archivo.name, "prueba": nodo.name,
                "objetivo": " ".join(TILDES.get(w, w) for w in re.sub(r"^test_cp_[a-z]+_\d+_", "", nodo.name).split("_")).capitalize()
                + (f" ({partes[3]})" if len(partes) > 3 else ""),
                "dado": m.group(1) if m else texto, "cuando": m.group(2) if m else "", "entonces": m.group(3) if m else "",
            }


def resultados():
    """{versión: (fecha, {nombre_prueba: (estado, detalle)})} desde evidencias/pytest_v*.xml"""
    salida = {}
    for xml in sorted((RAIZ / "evidencias").glob("pytest_v*.xml")):
        version = xml.stem.replace("pytest_", "")
        suite = ET.parse(xml).getroot()
        suite = suite.find("testsuite") if suite.tag == "testsuites" else suite
        fecha = suite.get("timestamp", "")[:16].replace("T", " ")
        r = {}
        for tc in suite.iter("testcase"):
            fallo = tc.find("failure") if tc.find("failure") is not None else tc.find("error")
            if fallo is not None:
                msg = (fallo.get("message") or "").splitlines()[0][:140]
                r[tc.get("name")] = ("Fallido", msg)
            elif tc.find("skipped") is not None:
                r[tc.get("name")] = ("Omitido", "")
            else:
                r[tc.get("name")] = ("Aprobado", "")
        salida[version] = (fecha, r)
    return salida


def main():
    orden = {"CUP": 0, "PRE": 1, "HOR": 2, "BLO": 3, "LIM": 4}
    lista = sorted(casos(), key=lambda c: (orden.get(c["id"].split("-")[1], 9), c["id"]))
    res = resultados()
    versiones = sorted(res)
    md = ["# Casos de prueba de API · MatriculaRef", "",
          f"Generado el {datetime.now():%d/%m/%Y %H:%M} con `python tests/api/catalogo.py`. "
          "Cada caso es una prueba automatizada en `tests/api`; los resultados salen de las corridas "
          "guardadas en `evidencias/` (informe HTML y JUnit de cada versión).", "",
          f"**Responsable de la automatización:** {RESPONSABLE}  ",
          "**Precondición común:** ambiente levantado con `docker compose` y base reiniciada al estado inicial "
          "antes de cada caso (lo hace la propia suite).", ""]
    if versiones:
        md += ["| Versión | Fecha de ejecución | Aprobados | Fallidos | Evidencia |", "|---|---|---|---|---|"]
        for v in versiones:
            fecha, r = res[v]
            ok = sum(1 for e, _ in r.values() if e == "Aprobado")
            md.append(f"| {v} | {fecha} | {ok} | {len(r) - ok} | `evidencias/pytest_{v}.html` |")
        md.append("")
    cab = "| ID | Historia | Regla | Resultado esperado | " + " | ".join(f"Obtenido {v}" for v in versiones) + " |"
    md += ["## Resumen", "", cab, "|" + "---|" * (4 + len(versiones))]
    for c in lista:
        fila = f"| {c['id']} | {c['historia']} | {c['regla']} | {c['entonces']} |"
        for v in versiones:
            fila += f" {res[v][1].get(c['prueba'], ('Sin ejecutar', ''))[0]} |"
        md.append(fila)
    md += ["", "## Detalle de cada caso", ""]
    for c in lista:
        md += [f"### {c['id']} · {c['objetivo']}", "",
               "| Campo | Detalle |", "|---|---|",
               f"| Historia relacionada | {c['historia']} |",
               f"| Regla de negocio | {c['regla']} |",
               f"| Precondiciones y datos | Dado que {c['dado']} |",
               f"| Pasos | Cuando {c['cuando']} |",
               f"| Resultado esperado | Entonces {c['entonces']} |"]
        for v in versiones:
            fecha, r = res[v]
            estado, det = r.get(c["prueba"], ("Sin ejecutar", ""))
            md.append(f"| Resultado obtenido {v} | {estado}{' — ' + det.replace('|', '/') if det else ''} ({fecha}) |")
        md += [f"| Evidencia | `tests/api/{c['archivo']}::{c['prueba']}` y `evidencias/pytest_<versión>.html` |",
               f"| Responsable | {RESPONSABLE} |", ""]
    (RAIZ / "docs" / "casos_de_prueba.md").write_text("\n".join(md), encoding="utf-8")
    print(f"docs/casos_de_prueba.md: {len(lista)} casos, versiones {', '.join(versiones) or 'sin corridas'}")


if __name__ == "__main__":
    main()
