# Casos de prueba de API · MatriculaRef

Generado el 14/12/2026 13:30 con `python tests/api/catalogo.py`. Cada caso es una prueba automatizada en `tests/api`; los resultados salen de las corridas guardadas en `evidencias/` (informe HTML y JUnit de cada versión).

**Responsable de la automatización:** Alberto León Rojas (automatización)  
**Precondición común:** ambiente levantado con `docker compose` y base reiniciada al estado inicial antes de cada caso (lo hace la propia suite).

| Versión | Fecha de ejecución | Aprobados | Fallidos | Evidencia |
|---|---|---|---|---|
| v1.0.0 | 2026-12-14 13:30 | 29 | 8 | `evidencias/pytest_v1.0.0.html` |
| v1.0.1 | 2026-12-14 13:30 | 37 | 0 | `evidencias/pytest_v1.0.1.html` |

## Resumen

| ID | Historia | Regla | Resultado esperado | Obtenido v1.0.0 | Obtenido v1.0.1 |
|---|---|---|---|---|---|
| CP-CUP-01 | SCRUM-23 | RN-CUP-01 | el 1001 obtiene el cupo (201) y el 1002 es rechazado con RN-CUP-01 | Aprobado | Aprobado |
| CP-CUP-02 | SCRUM-23 / SCRUM-24 | RN-CUP-01 | exactamente una solicitud es aceptada, 19 son rechazadas con RN-CUP-01 y la base registra 1 inscrito (sin sobrecupo) | Fallido | Aprobado |
| CP-CUP-03 | SCRUM-25 | RN-CUP-01 | el retiro libera el cupo y el 1001 lo obtiene (201) | Aprobado | Aprobado |
| CP-CUP-04 | SCRUM-37 | RN-CUP-01 | es rechazado con RN-CUP-01 | Aprobado | Aprobado |
| CP-CUP-05 | SCRUM-26 | RN-CUP-01 | la sección 1 muestra 0 disponibles y 1 inscrito, igual que la base | Aprobado | Aprobado |
| CP-CUP-06 | SCRUM-22 | RN-CUP-01 | cada sección acepta exactamente 3, rechaza 12 con RN-CUP-01 y ninguna queda con sobrecupo en la base | Fallido | Aprobado |
| CP-CUP-07 | SCRUM-25 | RN-CUP-02 | el cupo liberado lo toma un solo estudiante: a lo sumo 1 aceptado en la ráfaga, y si la ráfaga llegó antes del retiro, el siguiente intento lo toma y el posterior se rechaza | Fallido | Aprobado |
| CP-CUP-08 | SCRUM-26 | RN-CUP-03 | ve las dos inscripciones confirmadas y sus créditos, igual que en la base | Aprobado | Aprobado |
| CP-PRE-01 | SCRUM-28 | RN-PRE-01 | la inscripción es aceptada (201) | Aprobado | Aprobado |
| CP-PRE-02 | SCRUM-28 | RN-PRE-01 | es rechazado con RN-PRE-01 | Aprobado | Aprobado |
| CP-PRE-03 | SCRUM-28 | RN-PRE-01 | es rechazado con RN-PRE-01 | Aprobado | Aprobado |
| CP-PRE-04 | SCRUM-28 | RN-PRE-01 | es rechazado con RN-PRE-01, porque solo cuenta un curso aprobado | Fallido | Aprobado |
| CP-PRE-05 | SCRUM-29 | RN-PRE-01 | es rechazado con RN-PRE-01 | Aprobado | Aprobado |
| CP-PRE-06 | SCRUM-29 | RN-PRE-01 | la inscripción es aceptada (201) | Aprobado | Aprobado |
| CP-PRE-07 | SCRUM-29 | RN-PRE-01 | es rechazado con RN-PRE-01 | Fallido | Aprobado |
| CP-PRE-08 | SCRUM-29 | RN-PRE-01 | la inscripción es aceptada (201) | Aprobado | Aprobado |
| CP-PRE-09 | SCRUM-29 | RN-PRE-02 | es rechazado con RN-PRE-01 porque le falta el eslabón INF102 | Aprobado | Aprobado |
| CP-PRE-10 | SCRUM-29 | RN-PRE-02 | la inscripción es aceptada (201) | Aprobado | Aprobado |
| CP-HOR-01 | SCRUM-31 | RN-HOR-01 | rechazo 409 RN-HOR-01 | Aprobado | Aprobado |
| CP-HOR-02 | SCRUM-31 | RN-HOR-01 | rechazo 409 RN-HOR-01 | Aprobado | Aprobado |
| CP-HOR-03 | SCRUM-31 | RN-HOR-01 | rechazo 409 RN-HOR-01 | Fallido | Aprobado |
| CP-HOR-04 | SCRUM-31 | RN-HOR-01 | rechazo 409 RN-HOR-01 | Aprobado | Aprobado |
| CP-HOR-05 | SCRUM-31 | RN-HOR-01 | rechazo 409 RN-HOR-01 | Fallido | Aprobado |
| CP-HOR-06 | SCRUM-31 | RN-HOR-01 | inscripción aceptada (201) | Aprobado | Aprobado |
| CP-HOR-07 | SCRUM-31 | RN-HOR-01 | inscripción aceptada (201) | Aprobado | Aprobado |
| CP-BLO-01 | SCRUM-33 | RN-BLO-01 | es rechazado con RN-BLO-01 | Aprobado | Aprobado |
| CP-BLO-02 | SCRUM-33 | RN-BLO-02 | es rechazado con RN-BLO-02 | Aprobado | Aprobado |
| CP-BLO-03 | SCRUM-33 | RN-BLO-01/02 | es rechazado por un bloqueo (RN-BLO-01 o RN-BLO-02) | Aprobado | Aprobado |
| CP-BLO-04 | SCRUM-33 | RN-BLO-01 | la inscripción y la confirmación son aceptadas | Aprobado | Aprobado |
| CP-BLO-05 | SCRUM-34 | RN-BLO-03 | la confirmación es rechazada con RN-BLO-03 y el cupo apartado se libera | Fallido | Aprobado |
| CP-LIM-01 | SCRUM-37 | RN-LIM-01 | la inscripción es aceptada: 18 créditos no supera el máximo | Aprobado | Aprobado |
| CP-LIM-02 | SCRUM-37 | RN-LIM-01 | es rechazado con RN-LIM-01: 20 créditos supera el máximo | Aprobado | Aprobado |
| CP-LIM-03 | SCRUM-37 | RN-LIM-02 | es rechazado con RN-LIM-02 | Aprobado | Aprobado |
| CP-LIM-04 | SCRUM-37 | DUPLICADA | es rechazado con DUPLICADA | Aprobado | Aprobado |
| CP-LIM-05 | SCRUM-37 | RN-LIM-03 | el cupo se libera y el estudiante 1002 puede tomarlo | Aprobado | Aprobado |
| CP-LIM-06 | SCRUM-37 | ESTUDIANTE_NO_EXISTE | la API responde 404 ESTUDIANTE_NO_EXISTE | Aprobado | Aprobado |
| CP-LIM-07 | SCRUM-37 | RN-LIM-01 | es rechazado con RN-LIM-01: 19 créditos supera el máximo por uno | Aprobado | Aprobado |

## Detalle de cada caso

### CP-CUP-01 · Último cupo secuencial (escenario exitoso y de error)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-23 |
| Regla de negocio | RN-CUP-01 |
| Precondiciones y datos | Dado que la sección 1 tiene cupo 1 y ningún inscrito |
| Pasos | Cuando el estudiante 1001 se inscribe y luego el 1002 intenta inscribirse |
| Resultado esperado | Entonces el 1001 obtiene el cupo (201) y el 1002 es rechazado con RN-CUP-01 |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_cupos.py::test_cp_cup_01_ultimo_cupo_secuencial` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-CUP-02 · Último cupo 20 simultáneos (escenario de concurrencia)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-23 / SCRUM-24 |
| Regla de negocio | RN-CUP-01 |
| Precondiciones y datos | Dado que la sección 1 tiene cupo 1 y ningún inscrito |
| Pasos | Cuando 20 estudiantes distintos (1001–1020) solicitan el cupo al mismo tiempo |
| Resultado esperado | Entonces exactamente una solicitud es aceptada, 19 son rechazadas con RN-CUP-01 y la base registra 1 inscrito (sin sobrecupo) |
| Resultado obtenido v1.0.0 | Fallido — AssertionError: Sobrecupo: 20 aceptadas para 1 cupo; la base registra 20 inscritos (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_cupos.py::test_cp_cup_02_ultimo_cupo_20_simultaneos` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-CUP-03 · Retiro libera cupo (escenario alternativo)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-25 |
| Regla de negocio | RN-CUP-01 |
| Precondiciones y datos | Dado que la sección 2 está llena (el estudiante 1500 tiene su único cupo) |
| Pasos | Cuando el 1500 se retira y luego el 1001 se inscribe |
| Resultado esperado | Entonces el retiro libera el cupo y el 1001 lo obtiene (201) |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_cupos.py::test_cp_cup_03_retiro_libera_cupo` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-CUP-04 · Sección sin cupo (valor límite)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-37 |
| Regla de negocio | RN-CUP-01 |
| Precondiciones y datos | Dado que la sección 51 tiene cupo 0 |
| Pasos | Cuando el estudiante 1001 intenta inscribirse |
| Resultado esperado | Entonces es rechazado con RN-CUP-01 |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_cupos.py::test_cp_cup_04_seccion_sin_cupo` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-CUP-05 · Oferta coincide con base (coherencia de datos)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-26 |
| Regla de negocio | RN-CUP-01 |
| Precondiciones y datos | Dado que el estudiante 1001 tomó el único cupo de la sección 1 |
| Pasos | Cuando se consulta la oferta de INF101 |
| Resultado esperado | Entonces la sección 1 muestra 0 disponibles y 1 inscrito, igual que la base |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_cupos.py::test_cp_cup_05_oferta_coincide_con_base` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-CUP-06 · Varias secciones pocos cupos (escenario de concurrencia)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-22 |
| Regla de negocio | RN-CUP-01 |
| Precondiciones y datos | Dado que las secciones 3 a 22 tienen 3 cupos cada una y ningún inscrito |
| Pasos | Cuando 300 estudiantes (1001–1300) se inscriben al mismo tiempo, 15 por sección |
| Resultado esperado | Entonces cada sección acepta exactamente 3, rechaza 12 con RN-CUP-01 y ninguna queda con sobrecupo en la base |
| Resultado obtenido v1.0.0 | Fallido — AssertionError: Sección 3: 15 aceptadas, 15 en base (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_cupos.py::test_cp_cup_06_varias_secciones_pocos_cupos` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-CUP-07 · Retiro e inscripcion simultáneos (escenario de concurrencia)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-25 |
| Regla de negocio | RN-CUP-02 |
| Precondiciones y datos | Dado que la sección 2 está llena con el estudiante 1500 |
| Pasos | Cuando el 1500 se retira al mismo tiempo que 10 estudiantes (1001–1010) intentan inscribirse |
| Resultado esperado | Entonces el cupo liberado lo toma un solo estudiante: a lo sumo 1 aceptado en la ráfaga, y si la ráfaga llegó antes del retiro, el siguiente intento lo toma y el posterior se rechaza |
| Resultado obtenido v1.0.0 | Fallido — assert (10 <= 1) (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_cupos.py::test_cp_cup_07_retiro_e_inscripcion_simultaneos` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-CUP-08 · Matrícula mostrada coincide con base (coherencia de datos (requisito 5))

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-26 |
| Regla de negocio | RN-CUP-03 |
| Precondiciones y datos | Dado que el estudiante 1001 se inscribe en las secciones 1 y 40 y confirma |
| Pasos | Cuando consulta su matrícula |
| Resultado esperado | Entonces ve las dos inscripciones confirmadas y sus créditos, igual que en la base |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_cupos.py::test_cp_cup_08_matricula_mostrada_coincide_con_base` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-PRE-01 · Prerrequisito aprobado (escenario exitoso)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-28 |
| Regla de negocio | RN-PRE-01 |
| Precondiciones y datos | Dado que el estudiante 2001 aprobó INF101 |
| Pasos | Cuando se inscribe en INF102 (sección 30) |
| Resultado esperado | Entonces la inscripción es aceptada (201) |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_prerrequisitos.py::test_cp_pre_01_prerrequisito_aprobado` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-PRE-02 · Prerrequisito reprobado (escenario de error)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-28 |
| Regla de negocio | RN-PRE-01 |
| Precondiciones y datos | Dado que el estudiante 2002 reprobó INF101 |
| Pasos | Cuando intenta inscribirse en INF102 (sección 30) |
| Resultado esperado | Entonces es rechazado con RN-PRE-01 |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_prerrequisitos.py::test_cp_pre_02_prerrequisito_reprobado` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-PRE-03 · Sin historial (escenario de error)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-28 |
| Regla de negocio | RN-PRE-01 |
| Precondiciones y datos | Dado que el estudiante 2003 no tiene historial |
| Pasos | Cuando intenta inscribirse en INF102 (sección 30) |
| Resultado esperado | Entonces es rechazado con RN-PRE-01 |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_prerrequisitos.py::test_cp_pre_03_sin_historial` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-PRE-04 · Prerrequisito en curso (escenario alternativo)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-28 |
| Regla de negocio | RN-PRE-01 |
| Precondiciones y datos | Dado que el estudiante 2004 tiene INF101 en curso (no aprobado) |
| Pasos | Cuando intenta inscribirse en INF102 (sección 30) |
| Resultado esperado | Entonces es rechazado con RN-PRE-01, porque solo cuenta un curso aprobado |
| Resultado obtenido v1.0.0 | Fallido — AssertionError: assert (201, None) == (409, 'RN-PRE-01') (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_prerrequisitos.py::test_cp_pre_04_prerrequisito_en_curso` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-PRE-05 · Varios prerrequisitos incompletos (escenario de error)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-29 |
| Regla de negocio | RN-PRE-01 |
| Precondiciones y datos | Dado que el estudiante 2005 aprobó INF102 pero no MAT101 |
| Pasos | Cuando intenta inscribirse en INF202 (sección 32), que requiere ambos |
| Resultado esperado | Entonces es rechazado con RN-PRE-01 |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_prerrequisitos.py::test_cp_pre_05_varios_prerrequisitos_incompletos` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-PRE-06 · Varios prerrequisitos completos (escenario exitoso)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-29 |
| Regla de negocio | RN-PRE-01 |
| Precondiciones y datos | Dado que el estudiante 2006 aprobó INF102 y MAT101 |
| Pasos | Cuando se inscribe en INF202 (sección 32) |
| Resultado esperado | Entonces la inscripción es aceptada (201) |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_prerrequisitos.py::test_cp_pre_06_varios_prerrequisitos_completos` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-PRE-07 · Cadena con eslabón en curso (escenario alternativo)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-29 |
| Regla de negocio | RN-PRE-01 |
| Precondiciones y datos | Dado que el estudiante 2007 aprobó INF101 e INF102 y tiene INF201 en curso |
| Pasos | Cuando intenta inscribirse en INF301 (sección 33), que requiere INF201 |
| Resultado esperado | Entonces es rechazado con RN-PRE-01 |
| Resultado obtenido v1.0.0 | Fallido — AssertionError: assert (201, None) == (409, 'RN-PRE-01') (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_prerrequisitos.py::test_cp_pre_07_cadena_con_eslabon_en_curso` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-PRE-08 · Cadena completa (escenario exitoso)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-29 |
| Regla de negocio | RN-PRE-01 |
| Precondiciones y datos | Dado que el estudiante 2008 aprobó INF101, INF102 e INF201 |
| Pasos | Cuando se inscribe en INF301 (sección 33) |
| Resultado esperado | Entonces la inscripción es aceptada (201) |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_prerrequisitos.py::test_cp_pre_08_cadena_completa` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-PRE-09 · Nivel intermedio sin requisito (cadena, nivel intermedio, escenario de error)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-29 |
| Regla de negocio | RN-PRE-02 |
| Precondiciones y datos | Dado que INF201 requiere INF102 y el estudiante 2001 solo aprobó INF101 |
| Pasos | Cuando intenta inscribirse en INF201 (sección 31) |
| Resultado esperado | Entonces es rechazado con RN-PRE-01 porque le falta el eslabón INF102 |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_prerrequisitos.py::test_cp_pre_09_nivel_intermedio_sin_requisito` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-PRE-10 · Nivel intermedio con requisito (cadena, nivel intermedio, escenario exitoso)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-29 |
| Regla de negocio | RN-PRE-02 |
| Precondiciones y datos | Dado que INF201 requiere INF102 y el estudiante 2006 aprobó INF102 |
| Pasos | Cuando se inscribe en INF201 (sección 31) |
| Resultado esperado | Entonces la inscripción es aceptada (201) |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_prerrequisitos.py::test_cp_pre_10_nivel_intermedio_con_requisito` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-HOR-01 · Choque de horario: lunes 13:00–15:00, mismo horario

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-31 |
| Regla de negocio | RN-HOR-01 |
| Precondiciones y datos | Dado que el estudiante 3001 está inscrito en la sección 40 (lunes 13:00–15:00) |
| Pasos | Cuando intenta inscribirse en la sección 41 (lunes 13:00–15:00, mismo horario) |
| Resultado esperado | Entonces rechazo 409 RN-HOR-01 |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_horario.py::test_choque_de_horario[CP-HOR-01]` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-HOR-02 · Choque de horario: lunes 14:00–16:00, inicia dentro de la base

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-31 |
| Regla de negocio | RN-HOR-01 |
| Precondiciones y datos | Dado que el estudiante 3002 está inscrito en la sección 40 (lunes 13:00–15:00) |
| Pasos | Cuando intenta inscribirse en la sección 42 (lunes 14:00–16:00, inicia dentro de la base) |
| Resultado esperado | Entonces rechazo 409 RN-HOR-01 |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_horario.py::test_choque_de_horario[CP-HOR-02]` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-HOR-03 · Choque de horario: lunes 12:00–14:00, inicia antes y se traslapa

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-31 |
| Regla de negocio | RN-HOR-01 |
| Precondiciones y datos | Dado que el estudiante 3003 está inscrito en la sección 40 (lunes 13:00–15:00) |
| Pasos | Cuando intenta inscribirse en la sección 43 (lunes 12:00–14:00, inicia antes y se traslapa) |
| Resultado esperado | Entonces rechazo 409 RN-HOR-01 |
| Resultado obtenido v1.0.0 | Fallido — AssertionError: CP-HOR-03: lunes 12:00–14:00, inicia antes y se traslapa debería chocar (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_horario.py::test_choque_de_horario[CP-HOR-03]` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-HOR-04 · Choque de horario: lunes 13:30–14:30, contenida en la base

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-31 |
| Regla de negocio | RN-HOR-01 |
| Precondiciones y datos | Dado que el estudiante 3004 está inscrito en la sección 40 (lunes 13:00–15:00) |
| Pasos | Cuando intenta inscribirse en la sección 44 (lunes 13:30–14:30, contenida en la base) |
| Resultado esperado | Entonces rechazo 409 RN-HOR-01 |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_horario.py::test_choque_de_horario[CP-HOR-04]` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-HOR-05 · Choque de horario: lunes 11:00–17:00, contiene a la base

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-31 |
| Regla de negocio | RN-HOR-01 |
| Precondiciones y datos | Dado que el estudiante 3005 está inscrito en la sección 40 (lunes 13:00–15:00) |
| Pasos | Cuando intenta inscribirse en la sección 47 (lunes 11:00–17:00, contiene a la base) |
| Resultado esperado | Entonces rechazo 409 RN-HOR-01 |
| Resultado obtenido v1.0.0 | Fallido — AssertionError: CP-HOR-05: lunes 11:00–17:00, contiene a la base debería chocar (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_horario.py::test_choque_de_horario[CP-HOR-05]` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-HOR-06 · Choque de horario: lunes 15:00–17:00, contigua

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-31 |
| Regla de negocio | RN-HOR-01 |
| Precondiciones y datos | Dado que el estudiante 3006 está inscrito en la sección 40 (lunes 13:00–15:00) |
| Pasos | Cuando intenta inscribirse en la sección 45 (lunes 15:00–17:00, contigua) |
| Resultado esperado | Entonces inscripción aceptada (201) |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_horario.py::test_choque_de_horario[CP-HOR-06]` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-HOR-07 · Choque de horario: martes 13:00–15:00, otro día

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-31 |
| Regla de negocio | RN-HOR-01 |
| Precondiciones y datos | Dado que el estudiante 3007 está inscrito en la sección 40 (lunes 13:00–15:00) |
| Pasos | Cuando intenta inscribirse en la sección 46 (martes 13:00–15:00, otro día) |
| Resultado esperado | Entonces inscripción aceptada (201) |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_horario.py::test_choque_de_horario[CP-HOR-07]` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-BLO-01 · Bloqueo financiero (escenario de error)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-33 |
| Regla de negocio | RN-BLO-01 |
| Precondiciones y datos | Dado que el estudiante 4001 tiene un bloqueo financiero activo en Tesorería |
| Pasos | Cuando intenta inscribirse en la sección 40 |
| Resultado esperado | Entonces es rechazado con RN-BLO-01 |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_bloqueos.py::test_cp_blo_01_bloqueo_financiero` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-BLO-02 · Bloqueo académico (escenario de error)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-33 |
| Regla de negocio | RN-BLO-02 |
| Precondiciones y datos | Dado que el estudiante 4002 tiene un bloqueo académico activo |
| Pasos | Cuando intenta inscribirse en la sección 40 |
| Resultado esperado | Entonces es rechazado con RN-BLO-02 |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_bloqueos.py::test_cp_blo_02_bloqueo_academico` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-BLO-03 · Ambos bloqueos (escenario alternativo)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-33 |
| Regla de negocio | RN-BLO-01/02 |
| Precondiciones y datos | Dado que el estudiante 4003 tiene bloqueo académico y financiero |
| Pasos | Cuando intenta inscribirse en la sección 40 |
| Resultado esperado | Entonces es rechazado por un bloqueo (RN-BLO-01 o RN-BLO-02) |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_bloqueos.py::test_cp_blo_03_ambos_bloqueos` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-BLO-04 · Bloqueo levantado (escenario exitoso)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-33 |
| Regla de negocio | RN-BLO-01 |
| Precondiciones y datos | Dado que el bloqueo financiero del estudiante 4004 ya fue levantado |
| Pasos | Cuando se inscribe en la sección 40 y confirma |
| Resultado esperado | Entonces la inscripción y la confirmación son aceptadas |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_bloqueos.py::test_cp_blo_04_bloqueo_levantado` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-BLO-05 · Bloqueo a mitad de la matrícula (escenario de excepción)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-34 |
| Regla de negocio | RN-BLO-03 |
| Precondiciones y datos | Dado que el estudiante 4005 apartó un cupo en la sección 40 sin bloqueos |
| Pasos | Cuando Tesorería le aplica un bloqueo y luego intenta confirmar |
| Resultado esperado | Entonces la confirmación es rechazada con RN-BLO-03 y el cupo apartado se libera |
| Resultado obtenido v1.0.0 | Fallido — AssertionError: assert (200, None) == (409, 'RN-BLO-03') (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_bloqueos.py::test_cp_blo_05_bloqueo_a_mitad_de_la_matricula` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-LIM-01 · Créditos en el límite (valor límite exitoso)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-37 |
| Regla de negocio | RN-LIM-01 |
| Precondiciones y datos | Dado que el estudiante 5001 tiene 14 créditos y el máximo es 18 |
| Pasos | Cuando se inscribe en CRD206 (4 créditos, sección 65) |
| Resultado esperado | Entonces la inscripción es aceptada: 18 créditos no supera el máximo |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_limites.py::test_cp_lim_01_creditos_en_el_limite` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-LIM-02 · Créditos sobre el límite (valor límite de error)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-37 |
| Regla de negocio | RN-LIM-01 |
| Precondiciones y datos | Dado que el estudiante 5002 tiene 16 créditos y el máximo es 18 |
| Pasos | Cuando intenta inscribirse en CRD206 (4 créditos, sección 65) |
| Resultado esperado | Entonces es rechazado con RN-LIM-01: 20 créditos supera el máximo |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_limites.py::test_cp_lim_02_creditos_sobre_el_limite` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-LIM-03 · Sección cerrada (escenario de error)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-37 |
| Regla de negocio | RN-LIM-02 |
| Precondiciones y datos | Dado que la sección 50 está cerrada |
| Pasos | Cuando el estudiante 3008 intenta inscribirse |
| Resultado esperado | Entonces es rechazado con RN-LIM-02 |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_limites.py::test_cp_lim_03_seccion_cerrada` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-LIM-04 · Inscripcion duplicada (escenario de error)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-37 |
| Regla de negocio | DUPLICADA |
| Precondiciones y datos | Dado que el estudiante 3009 ya está inscrito en la sección 40 |
| Pasos | Cuando intenta inscribirse de nuevo en la misma sección |
| Resultado esperado | Entonces es rechazado con DUPLICADA |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_limites.py::test_cp_lim_04_inscripcion_duplicada` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-LIM-05 · Cancelar libera cupos (escenario alternativo)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-37 |
| Regla de negocio | RN-LIM-03 |
| Precondiciones y datos | Dado que el estudiante 1001 apartó el único cupo de la sección 1 |
| Pasos | Cuando cancela el proceso de matrícula |
| Resultado esperado | Entonces el cupo se libera y el estudiante 1002 puede tomarlo |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_limites.py::test_cp_lim_05_cancelar_libera_cupos` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-LIM-06 · Estudiante inexistente (escenario de error)

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-37 |
| Regla de negocio | ESTUDIANTE_NO_EXISTE |
| Precondiciones y datos | Dado que un identificador de estudiante que no existe (999999) |
| Pasos | Cuando intenta inscribirse en la sección 40 |
| Resultado esperado | Entonces la API responde 404 ESTUDIANTE_NO_EXISTE |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_limites.py::test_cp_lim_06_estudiante_inexistente` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |

### CP-LIM-07 · Un credito sobre el límite (valor límite exacto (máximo + 1))

| Campo | Detalle |
|---|---|
| Historia relacionada | SCRUM-37 |
| Regla de negocio | RN-LIM-01 |
| Precondiciones y datos | Dado que el estudiante 5002 tiene 16 créditos y el máximo es 18 |
| Pasos | Cuando intenta inscribirse en GEN095 (3 créditos, sección 45) |
| Resultado esperado | Entonces es rechazado con RN-LIM-01: 19 créditos supera el máximo por uno |
| Resultado obtenido v1.0.0 | Aprobado (2026-12-14 13:30) |
| Resultado obtenido v1.0.1 | Aprobado (2026-12-14 13:30) |
| Evidencia | `tests/api/test_limites.py::test_cp_lim_07_un_credito_sobre_el_limite` y `evidencias/pytest_<versión>.html` |
| Responsable | Alberto León Rojas (automatización) |
