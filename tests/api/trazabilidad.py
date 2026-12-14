"""Genera docs/matriz_trazabilidad.xlsx (SCRUM-17): requisito → regla → historia → caso → resultado → defecto.

La cobertura se calcula con fórmulas en la hoja, así que se actualiza sola si se edita.
Lee los casos de tests/api y los resultados reales de evidencias/pytest_v*.xml.
Uso (desde la raíz del repositorio):  python tests/api/trazabilidad.py
"""

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from catalogo import RAIZ, casos, resultados

REQUISITOS = [
    ("R1", "Cada cupo se asigna a un único estudiante", "RN-CUP-01, RN-CUP-02, RN-LIM-02"),
    ("R2", "Impedir la matrícula de cursos con prerrequisitos no cumplidos", "RN-PRE-01, RN-PRE-02, RN-PRE-03"),
    ("R3", "Rechazar cursos con horarios que se traslapen", "RN-HOR-01, RN-HOR-02"),
    ("R4", "Bloquear la matrícula con restricciones financieras o académicas", "RN-BLO-01, RN-BLO-02, RN-BLO-03"),
    ("R5", "Coherencia entre lo que ve el estudiante y la base de datos", "RN-CUP-03, RN-LIM-01, RN-LIM-03"),
]

REGLAS = [
    ("RN-CUP-01", "Una sección no puede tener más inscritos que su cupo", "R1", "SCRUM-22, 23, 24", ""),
    ("RN-CUP-02", "Un cupo liberado por un retiro se asigna a una sola solicitud", "R1", "SCRUM-25",
     "Cubierto en forma secuencial y simultánea"),
    ("RN-CUP-03", "Lo que ve el estudiante coincide con lo registrado", "R5", "SCRUM-26",
     "Se verifican la oferta y la matrícula confirmada contra la base"),
    ("RN-PRE-01", "Cada prerrequisito debe estar aprobado", "R2", "SCRUM-27, 28", ""),
    ("RN-PRE-02", "Con varios prerrequisitos deben cumplirse todos", "R2", "SCRUM-29", ""),
    ("RN-PRE-03", "Un prerrequisito reprobado o en curso no habilita", "R2", "SCRUM-27, 28, 29", ""),
    ("RN-HOR-01", "No se inscriben secciones traslapadas el mismo día", "R3", "SCRUM-30, 31", ""),
    ("RN-HOR-02", "Secciones contiguas no son choque", "R3", "SCRUM-30, 31", ""),
    ("RN-BLO-01", "Bloqueo financiero activo impide la matrícula", "R4", "SCRUM-32, 33", ""),
    ("RN-BLO-02", "Bloqueo académico activo impide la matrícula", "R4", "SCRUM-32, 33", ""),
    ("RN-BLO-03", "Los bloqueos se revalidan al confirmar y se liberan los cupos", "R4", "SCRUM-34", ""),
    ("RN-LIM-01", "La carga no supera el máximo de créditos", "R5", "SCRUM-37", ""),
    ("RN-LIM-02", "No se inscribe en sección cerrada o sin cupo", "R1", "SCRUM-37", ""),
    ("RN-LIM-03", "Cancelar o que expire la sesión libera los cupos", "R5", "SCRUM-37",
     "Cubierta la cancelación; la expiración de sesión no aplica a la API sin sesiones"),
    ("RNF-01", "Tiempo de respuesta p95 bajo carga", "R1–R5", "SCRUM-35, 40", "3 corridas de carga con 300 usuarios en k6"),
    ("RNF-02", "Tasa de error < 1 % bajo carga", "R1–R5", "SCRUM-35, 40", "3 corridas de carga con 300 usuarios en k6"),
    ("RNF-03", "Degradación controlada por encima de la capacidad", "R1–R5", "SCRUM-36", "Estrés en k6 y verificación SQL posterior"),
]

# Reglas que verifica cada caso automatizado
REGLAS_POR_CASO = {
    "CP-CUP-01": "RN-CUP-01", "CP-CUP-02": "RN-CUP-01", "CP-CUP-03": "RN-CUP-02",
    "CP-CUP-04": "RN-CUP-01, RN-LIM-02", "CP-CUP-05": "RN-CUP-03",
    "CP-PRE-01": "RN-PRE-01", "CP-PRE-02": "RN-PRE-01, RN-PRE-03", "CP-PRE-03": "RN-PRE-01",
    "CP-PRE-04": "RN-PRE-03", "CP-PRE-05": "RN-PRE-02", "CP-PRE-06": "RN-PRE-02",
    "CP-PRE-07": "RN-PRE-03", "CP-PRE-08": "RN-PRE-01",
    "CP-HOR-01": "RN-HOR-01", "CP-HOR-02": "RN-HOR-01", "CP-HOR-03": "RN-HOR-01", "CP-HOR-04": "RN-HOR-01",
    "CP-HOR-05": "RN-HOR-01", "CP-HOR-06": "RN-HOR-02", "CP-HOR-07": "RN-HOR-01",
    "CP-BLO-01": "RN-BLO-01", "CP-BLO-02": "RN-BLO-02", "CP-BLO-03": "RN-BLO-01, RN-BLO-02",
    "CP-BLO-04": "RN-BLO-01", "CP-BLO-05": "RN-BLO-03",
    "CP-LIM-01": "RN-LIM-01", "CP-LIM-02": "RN-LIM-01", "CP-LIM-03": "RN-LIM-02",
    "CP-LIM-04": "Validación de entrada", "CP-LIM-05": "RN-LIM-03", "CP-LIM-06": "Validación de entrada",
    "CP-CUP-06": "RN-CUP-01", "CP-CUP-07": "RN-CUP-02", "CP-CUP-08": "RN-CUP-03",
    "CP-PRE-09": "RN-PRE-01, RN-PRE-02", "CP-PRE-10": "RN-PRE-02", "CP-LIM-07": "RN-LIM-01",
}


def casos_k6():
    """CP-REN-01 a 04: resultados de k6 en evidencias/carga_v*_corrida*.json y estres_v*.json."""
    import json
    ev = RAIZ / "evidencias"
    cargas = sorted(ev.glob("carga_v1.0.1_corrida[0-9].json"))
    estres = ev / "estres_v1.0.1.json"
    datos = [json.loads(f.read_text(encoding="utf-8")) for f in cargas]

    def todas(cond):
        return "Aprobado" if datos and all(cond(d) for d in datos) else ("Fallido" if datos else "Sin ejecutar")

    ops = lambda d, nombres: [d["por_operacion"][o] for o in nombres if o in d["por_operacion"]]
    filas = [
        ("CP-REN-01", "Consulta de oferta con 300 usuarios: p95 ≤ 1 s y p99 ≤ 4 s", "RNF-01",
         todas(lambda d: all(x["p95_ms"] <= 1000 and x["p99_ms"] <= 4000 for x in ops(d, ["oferta"])))),
        ("CP-REN-02", "Inscribir, retirar y confirmar con 300 usuarios: p95 ≤ 2 s y p99 ≤ 4 s", "RNF-01",
         todas(lambda d: all(x["p95_ms"] <= 2000 and x["p99_ms"] <= 4000 for x in ops(d, ["inscribir", "retirar", "confirmar"])))),
        ("CP-REN-03", "Errores del servidor < 1 % con 300 usuarios", "RNF-02",
         todas(lambda d: d["tasa_errores_servidor_pct"] < 1)),
    ]
    if estres.exists():
        e = json.loads(estres.read_text(encoding="utf-8"))
        filas.append(("CP-REN-04", "Estrés hasta el punto de quiebre sin sobrecupo ni datos inconsistentes", "RNF-03",
                      "Aprobado" if e.get("integridad_despues") == "0 fallas" else "Fallido"))
    else:
        filas.append(("CP-REN-04", "Estrés hasta el punto de quiebre sin sobrecupo ni datos inconsistentes", "RNF-03", "Sin ejecutar"))
    return filas

DEFECTOS = [
    ("SCRUM-45", "DEF-01 · Sobrecupo con solicitudes simultáneas", "RN-CUP-01", "CP-CUP-02, CP-CUP-06, CP-CUP-07", "Crítica", "Highest"),
    ("SCRUM-46", "DEF-02 · Prerrequisito en curso aceptado como aprobado", "RN-PRE-03", "CP-PRE-04, CP-PRE-07", "Alta", "High"),
    ("SCRUM-47", "DEF-03 · Choques de horario no detectados", "RN-HOR-01", "CP-HOR-03, CP-HOR-05", "Alta", "High"),
    ("SCRUM-48", "DEF-04 · Bloqueo a mitad de la matrícula no revalidado", "RN-BLO-03", "CP-BLO-05", "Alta", "High"),
]
JIRA = "https://albertoleon2104-1791760045786.atlassian.net/browse/"

MORADO, LILA, VERDE, ROJO = "4B2569", "EFE9F4", "C6EFCE", "FFC7CE"
borde = Border(*(Side(style="thin", color="BBBBBB"),) * 4)


def hoja(wb, titulo, encabezados, filas, anchos):
    ws = wb.create_sheet(titulo)
    ws.append(encabezados)
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=MORADO)
        c.alignment = Alignment(vertical="center", wrap_text=True)
    for f in filas:
        ws.append(f)
    for fila in ws.iter_rows(min_row=1, max_row=ws.max_row, max_col=len(encabezados)):
        for c in fila:
            c.border = borde
            if c.row > 1:
                c.alignment = Alignment(vertical="top", wrap_text=True)
    for i, a in enumerate(anchos, 1):
        ws.column_dimensions[get_column_letter(i)].width = a
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    return ws


def colorear(ws, rango):
    ws.conditional_formatting.add(rango, CellIsRule(operator="equal", formula=['"Aprobado"'], fill=PatternFill("solid", fgColor=VERDE)))
    ws.conditional_formatting.add(rango, CellIsRule(operator="equal", formula=['"Fallido"'], fill=PatternFill("solid", fgColor=ROJO)))
    ws.conditional_formatting.add(rango, CellIsRule(operator="equal", formula=['"Sí"'], fill=PatternFill("solid", fgColor=VERDE)))
    ws.conditional_formatting.add(rango, CellIsRule(operator="equal", formula=['"No"'], fill=PatternFill("solid", fgColor=ROJO)))


def main():
    lista = sorted(casos(), key=lambda c: ({"CUP": 0, "PRE": 1, "HOR": 2, "BLO": 3, "LIM": 4}[c["id"].split("-")[1]], c["id"]))
    res = resultados()
    versiones = sorted(res)
    defecto_de = {cp.strip(): k for k, _, _, cps, _, _ in DEFECTOS for cp in cps.split(",")}

    wb = Workbook()
    wb.remove(wb.active)

    # Casos
    enc = ["Caso", "Objetivo", "Historia", "Reglas verificadas", "Resultado esperado"] + \
          [f"Obtenido {v}" for v in versiones] + ["Defecto", "Prueba automatizada"]
    filas = []
    for c in lista:
        filas.append([c["id"], c["objetivo"], c["historia"], REGLAS_POR_CASO.get(c["id"], c["regla"]), c["entonces"]]
                     + [res[v][1].get(c["prueba"], ("Sin ejecutar", ""))[0] for v in versiones]
                     + [defecto_de.get(c["id"], "—"), f"tests/api/{c['archivo']}::{c['prueba']}"])
    for cp, esperado, regla, resultado in casos_k6():
        historia = "SCRUM-36" if cp == "CP-REN-04" else "SCRUM-35, 40"
        filas.append([cp, "O5 · Rendimiento bajo carga", historia, regla, esperado]
                     + [resultado if v == "v1.0.1" else "Sin ejecutar" for v in versiones]
                     + ["—", "tests/k6/estres.js" if cp == "CP-REN-04" else "tests/k6/carga_pico.js"])
    ws_c = hoja(wb, "Casos", enc, filas, [11, 38, 18, 22, 46] + [14] * len(versiones) + [11, 60])
    if versiones:
        colorear(ws_c, f"F2:{get_column_letter(5 + len(versiones))}{ws_c.max_row}")
    n_casos = ws_c.max_row
    col_reglas = f"Casos!$D$2:$D${n_casos}"

    # Reglas (cobertura con fórmulas)
    enc = ["Regla", "Descripción", "Requisito", "Historias", "Casos que la verifican", "Cubierta", "Defectos", "Observación"]
    filas = []
    for i, (cod, desc, req, hist, obs) in enumerate(REGLAS, start=2):
        defs = ", ".join(k for k, _, r, _, _, _ in DEFECTOS if r == cod) or "—"
        filas.append([cod, desc, req, hist, f'=COUNTIF({col_reglas},"*"&A{i}&"*")', f'=IF(E{i}>0,"Sí","No")', defs, obs])
    ws_r = hoja(wb, "Reglas", enc, filas, [12, 50, 10, 18, 12, 10, 12, 52])
    colorear(ws_r, f"F2:F{ws_r.max_row}")
    n_reglas = ws_r.max_row

    # Requisitos
    enc = ["Requisito", "Descripción", "Reglas", "Reglas cubiertas", "Reglas totales", "Cobertura"]
    filas = []
    for i, (cod, desc, reglas) in enumerate(REQUISITOS, start=2):
        filas.append([cod, desc, reglas,
                      f'=COUNTIFS(Reglas!$C$2:$C${n_reglas},A{i},Reglas!$F$2:$F${n_reglas},"Sí")',
                      f'=COUNTIF(Reglas!$C$2:$C${n_reglas},A{i})', f"=IF(E{i}=0,0,D{i}/E{i})"])
    ws_q = hoja(wb, "Requisitos", enc, filas, [10, 56, 36, 14, 12, 11])
    for r in range(2, ws_q.max_row + 1):
        ws_q[f"F{r}"].number_format = "0%"

    # Defectos
    enc = ["Bug", "Defecto", "Regla", "Casos que lo detectaron", "Severidad", "Prioridad", "Detectado en", "Reprueba", "Enlace"]
    filas = []
    for k, t, r, cps, sev, pri in DEFECTOS:
        filas.append([k, t, r, cps, sev, pri, "v1.0.0 · 13/12/2026", "v1.0.1 · Aprobado · 13/12/2026", JIRA + k])
    hoja(wb, "Defectos", enc, filas, [11, 50, 12, 22, 10, 10, 20, 28, 60])

    # Resumen
    ws = wb.create_sheet("Resumen", 0)
    ws["A1"] = "Matriz de trazabilidad · QA Matrícula Universitaria (Grupo 7)"
    ws["A1"].font = Font(bold=True, size=14, color=MORADO)
    ws["A2"] = "Requisito → regla de negocio → historia → caso automatizado → resultado → defecto. Generada con tests/api/trazabilidad.py."
    datos = [
        ("Reglas y requisitos no funcionales", f"=COUNTA(Reglas!A2:A{n_reglas})", None),
        ("Con al menos un caso", f'=COUNTIF(Reglas!F2:F{n_reglas},"Sí")', None),
        ("Cobertura de reglas", "=B5/B4", "0%"),
        ("Cobertura de reglas de negocio (sin RNF)", f'=COUNTIFS(Reglas!A2:A{n_reglas},"RN-*",Reglas!F2:F{n_reglas},"Sí")/COUNTIF(Reglas!A2:A{n_reglas},"RN-*")', "0%"),
        ("Requisitos del producto con cobertura total", f"=COUNTIF(Requisitos!F2:F{ws_q.max_row},1)&\" de \"&COUNTA(Requisitos!A2:A{ws_q.max_row})", None),
        ("Casos automatizados, API y rendimiento", f"=COUNTA(Casos!A2:A{n_casos})", None),
    ]
    for v_i, v in enumerate(versiones):
        col = get_column_letter(6 + v_i)
        datos.append((f"Aprobados en {v}", f'=COUNTIF(Casos!{col}2:{col}{n_casos},"Aprobado")', None))
    datos.append(("Defectos registrados y cerrados", len(DEFECTOS), None))
    for i, (k, f, fmt) in enumerate(datos, start=4):
        ws[f"A{i}"], ws[f"B{i}"] = k, f
        ws[f"A{i}"].font = Font(bold=True)
        if fmt:
            ws[f"B{i}"].number_format = fmt
    ws.column_dimensions["A"].width = 44
    ws.column_dimensions["B"].width = 16

    destino = RAIZ / "docs" / "matriz_trazabilidad.xlsx"
    wb.save(destino)
    print(f"{destino.relative_to(RAIZ)}: {len(lista)} casos, {len(REGLAS)} reglas, versiones {', '.join(versiones) or 'sin corridas'}")


if __name__ == "__main__":
    main()
