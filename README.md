# QA Matrícula Universitaria · Grupo 7

[![CI](https://github.com/alberto210495/qa-matricula/actions/workflows/ci.yml/badge.svg)](https://github.com/alberto210495/qa-matricula/actions/workflows/ci.yml)

Proyecto final del curso **Pruebas de aseguramiento de la calidad del software** (ULACIT).
Estrategia de pruebas para el sistema de matrícula de la Universidad de Referencia (caso de estudio): integridad de cupos bajo concurrencia, prerrequisitos, choques de horario, bloqueos financieros y académicos, y rendimiento.

- **Documento vigente:** [`docs/Avance_II_Grupo7_v2.0.docx`](docs/Avance_II_Grupo7_v2.0.docx)
- **Tablero de Jira:** https://albertoleon2104-1791760045786.atlassian.net/jira/software/projects/SCRUM/boards/1
- **Profesor:** Clarence Ricketts Torres

## Equipo

| Integrante | Rol |
|---|---|
| Antonio Pacheco Acosta | Gerente del proyecto / Líder de QA |
| Fabricio Solis Redondo | Analista de pruebas |
| Alberto León Rojas | Automatización y rendimiento |
| Marco Gomez Pavon | Ejecución y registro de defectos |

## Estructura

| Carpeta | Contenido |
|---|---|
| `docs/` | Avance II, plan de pruebas, umbrales, informe de resultados, recomendaciones, casos y matriz de trazabilidad |
| `sut/` | Sistema bajo prueba MatriculaRef (una etiqueta de Git por versión) |
| `tests/api/` | Suite de pruebas de API (pytest): 37 casos con escenarios Dado / Cuando / Entonces |
| `tests/k6/` | Scripts de concurrencia, carga y estrés |
| `.github/workflows/` | Pipeline de CI: análisis, despliegue, humo, API, concurrencia y evidencias |
| `sql/` | Consultas de verificación (inscritos ≤ cupo, coherencia) |
| `data/` | Generador de datos sintéticos (Python + Faker) y datos base |
| `docker/` | `docker-compose.yml` del ambiente de pruebas |
| `evidencias/` | Resultados de k6, capturas y pruebas de humo |

## Control de versiones del documento

Solo el líder de QA publica versiones nuevas del documento en `docs/`, cada una con una etiqueta de Git (`doc-v2.0`, `doc-v2.1`…). Cada integrante entrega el archivo descargado de esa etiqueta, de modo que todos los envíos sean idénticos.

## Ejecución

Requisitos: Docker Desktop, k6 y Python 3.12 (solo para regenerar datos).

```powershell
cd docker
docker compose up -d --build      # API (8000), Tesorería simulada (8001) y PostgreSQL (5432)
cd ..
k6 run tests/k6/smoke.js          # prueba de humo: deja evidencias/smoke_v1.0.0.json y .html
.\data\reset.ps1                 # reiniciar los datos antes de cada corrida
k6 run -e USUARIOS=50 tests/k6/concurrencia_ultimo_cupo.js
```

Pruebas de API (requieren Python):

```powershell
py -m pip install -r tests/api/requirements.txt
py -m pytest --html=evidencias/pytest_v1.0.0.html --self-contained-html --junitxml=evidencias/pytest_v1.0.0.xml
py tests/api/catalogo.py          # catálogo de casos con resultados en docs/casos_de_prueba.md
```

Carga y estrés (requieren la base reiniciada; la carga dura 15 minutos y el estrés hasta 50):

```powershell
.\data\reset.ps1; k6 run -e VERSION=1.0.1 -e CORRIDA=1 tests/k6/carga_pico.js
.\data\reset.ps1; k6 run -e VERSION=1.0.1 tests/k6/estres.js
```

Pirámide de pruebas, pipeline y ejecución de la versión corregida: [`docs/automatizacion_ci.md`](docs/automatizacion_ci.md).

## Resultados del cierre · 14/12/2026

| Documento | Contenido |
|---|---|
| [`docs/informe_resultados.md`](docs/informe_resultados.md) | Estado de O1 a O6, métricas, defectos, rendimiento y cobertura |
| [`docs/plan_de_pruebas.md`](docs/plan_de_pruebas.md) | Alcance, niveles, criterios de entrada, salida y suspensión, riesgos |
| [`docs/umbrales_rendimiento.md`](docs/umbrales_rendimiento.md) | RNF-01 a RNF-03 |
| [`docs/recomendaciones.md`](docs/recomendaciones.md) | Mejoras priorizadas por impacto |
| [`evidencias/concurrencia_resumen.md`](evidencias/concurrencia_resumen.md) | 2 a 200 solicitudes sobre un cupo, v1.0.0 frente a v1.0.1 |

- Documentación interactiva de la API (ejecución manual): http://localhost:8000/docs
- Diferencias entre este ambiente y producción (riesgo R1): [`docs/diferencias_produccion.md`](docs/diferencias_produccion.md)
- Cada script de k6 exporta su resultado en JSON y en HTML a `evidencias/` (informe generado por `tests/k6/lib/reporte_html.js`, sin dependencias externas)
- Datos fijos para cada caso: [`data/seed/FIXTURES.md`](data/seed/FIXTURES.md)
- Verificaciones SQL: `docker compose -f docker/docker-compose.yml exec db psql -U matricula -d matricula -f /sql/verificar_coherencia.sql`

> Todos los datos son ficticios. No se usan datos reales de estudiantes.
