# Plan de pruebas · MatriculaRef (E2 · SCRUM-16)

Grupo 7 · Pruebas de aseguramiento de la calidad del software · versión 1.0 del 14/12/2026

Este plan formaliza lo que el Avance II v2.0 dejó repartido entre las secciones A.3 a A.5, el acta y los anexos. Sigue la estructura de ISO/IEC/IEEE 29119-3 y no cambia los objetivos ni los umbrales ya acordados.

## 1. Alcance

| Dentro del alcance | Fuera del alcance |
|---|---|
| Integridad de cupos con accesos simultáneos · RN-CUP-01 a 03 | Interfaz gráfica del estudiante: el ambiente expone solo la API |
| Prerrequisitos, incluidas cadenas de hasta 3 niveles · RN-PRE-01 a 03 | Expiración de sesión: la API del ambiente no maneja sesiones |
| Choques de horario · RN-HOR-01 y 02 | Infraestructura de producción, red real y balanceo de carga |
| Bloqueos financieros y académicos · RN-BLO-01 a 03 | Seguridad, autenticación y pruebas de penetración |
| Límites del proceso: créditos, sección cerrada o sin cupo, cancelación · RN-LIM-01 a 03 | Integración real con el sistema de Tesorería de la universidad |
| Rendimiento bajo carga y estrés · RNF-01 a 03 | |

## 2. Niveles y tipos de prueba

| Nivel | Tipo | Técnica | Herramienta | Casos |
|---|---|---|---|---|
| Componente | Análisis estático | Errores de sintaxis, nombres indefinidos e imports sin usar | ruff en CI | Cada push |
| Integración de API | Funcional de caja negra | Partición de equivalencia, valores límite y tablas de decisión | pytest | CP-CUP, CP-PRE, CP-HOR, CP-BLO, CP-LIM: 37 casos |
| Integración de API | Concurrencia | Solicitudes simultáneas sobre un mismo recurso | pytest con hilos y k6 | CP-CUP-02, 06 y 07; k6 con 2, 10, 50 y 200 usuarios |
| Sistema | Humo | Disponibilidad de API, oferta y Tesorería | k6 | Antes de cada sesión |
| Sistema | Carga | Rampa al volumen del pico con mezcla de operaciones | k6 | CP-REN-01 a 03 |
| Sistema | Estrés | Aumento escalonado hasta el punto de quiebre | k6 | CP-REN-04 |
| Sistema | Regresión | Repetición automática de toda la suite | GitHub Actions | Cada push y cada pull request |
| Datos | Integridad | Consultas que deben devolver 0 filas | SQL | `sql/verificar_coherencia.sql` y `sql/verificar_cupos.sql` |

## 3. Entorno y datos

| Elemento | Detalle |
|---|---|
| Sistema bajo prueba | MatriculaRef: API FastAPI, PostgreSQL 16 y Tesorería simulada, en Docker Compose |
| Versiones | v1.0.0 con los defectos del acta, `MODO_DEFECTOS=1`; v1.0.1 corregida, `MODO_DEFECTOS=0` |
| Datos fijos | `data/seed/FIXTURES.md`: un estudiante o sección diseñado para cada caso |
| Datos masivos | 2 000 estudiantes y 120 secciones generados con Faker, semilla 42 |
| Reinicio | `data/reset.ps1` o `data/reset.sh` antes de cada caso o corrida; la suite de API lo hace sola |
| Diferencias con producción | `docs/diferencias_produccion.md` |

## 4. Herramientas

| Herramienta | Uso |
|---|---|
| Jira | Backlog, sprints, defectos y su ciclo de vida |
| GitHub y GitHub Actions | Control de versiones, pull requests y pipeline de CI |
| Docker Compose | Ambiente reproducible en cualquier equipo |
| pytest, pytest-html | Suite de API e informes HTML y JUnit |
| k6 | Humo, concurrencia, carga y estrés |
| PostgreSQL y psql | Consultas de verificación |
| Python y Faker | Generación de datos |

## 5. Roles

| Integrante | Rol | Responsabilidad en las pruebas |
|---|---|---|
| Antonio Pacheco Acosta | Líder de QA | Plan, umbrales, informe final y aprobación de cierre |
| Fabricio Solis Redondo | Analista de pruebas | Diseño de casos funcionales, prerrequisitos, límites y recomendaciones |
| Alberto León Rojas | Automatización y rendimiento | Suite de API, scripts de k6, pipeline de CI y ambiente |
| Marco Gomez Pavon | Ejecución y defectos | Ejecución, registro de defectos en Jira y reprueba |

## 6. Calendario

| Sprint | Fechas | Foco de pruebas |
|---|---|---|
| Sprint 1 | 11/10 a 25/10/2026 | Ambiente, repositorio y backlog |
| Sprint 2 | 26/10 a 08/11/2026 | Plan, matriz, umbrales y casos de concurrencia |
| Sprint 3 | 09/11 a 22/11/2026 | Ejecución funcional, carga y estrés |
| Sprint 4 | 23/11 a 06/12/2026 | Regresión, informe y recomendaciones |
| Cierre | 13/12 y 14/12/2026 | Entrega final y presentación |

## 7. Criterios

**Entrada a una sesión de pruebas**

- El ambiente levanta con `docker compose up` y la prueba de humo pasa completa.
- La base está reiniciada al estado inicial.
- Los casos a ejecutar están en `docs/casos_de_prueba.md` y tienen su fila en la matriz de trazabilidad.

**Salida del ciclo de pruebas**

- 100 % de los casos planificados ejecutados sobre la versión final.
- 0 defectos críticos o altos abiertos.
- 0 sobrecupos y 0 filas en `sql/verificar_coherencia.sql` al final de cada corrida.
- Percentiles y tasa de errores dentro de RNF-01 y RNF-02 en las 3 corridas de carga.
- Pipeline de CI en verde para v1.0.1.

**Suspensión y reanudación**

| Se suspende si | Se reanuda cuando |
|---|---|
| La prueba de humo falla | El ambiente vuelve a responder y el humo pasa |
| Aparece un defecto que bloquea más de un grupo de casos | Desarrollo entrega la corrección y se reprueba |
| La verificación de integridad devuelve filas por una causa ajena al caso | Se reinicia la base y se identifica la causa |
| Más de 5 % de errores del servidor en una prueba funcional | Se revisa el registro de la API y se corrige el ambiente |

## 8. Riesgos y respuesta

| Riesgo | Respuesta planificada | Cómo se aplicó |
|---|---|---|
| R1 · El ambiente no reproduce producción | Documentar diferencias y ajustar la interpretación | `docs/diferencias_produccion.md`; los tiempos se comparan entre versiones, no se trasladan a producción |
| R2 · Reglas académicas poco claras | Validar reglas antes de diseñar casos | Catálogo de 14 reglas en el Anexo B; cada caso cita su regla |
| R3 · Difícil simular alta concurrencia | Herramientas de carga y rampa gradual | k6 con rampa de 5 minutos y estrés escalonado de 100 en 100 usuarios |
| R4 · Retrasos en correcciones | Tiempos de respuesta por severidad | Los 4 defectos se corrigieron y reprobaron antes del cierre |
| R5 · Datos poco representativos | Datos sintéticos con casos límite | Datos fijos por caso y 2 000 estudiantes con Faker |
| R6 · Cambios de requisitos | Control de cambios formal | Versiones del documento etiquetadas en Git y cambios por pull request |

## 9. Entregables de prueba

Casos de prueba, matriz de trazabilidad, informes HTML de cada corrida, defectos en Jira, informe de resultados en `docs/informe_resultados.md` y recomendaciones en `docs/recomendaciones.md`.
