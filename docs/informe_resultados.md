# Informe de resultados (E7 · SCRUM-41)

Grupo 7 · Pruebas de aseguramiento de la calidad del software · versión 1.0 del 14/12/2026

MatriculaRef v1.0.1 cumple los seis objetivos del proyecto en el ambiente de pruebas: 37 de 37 casos de API aprobados, 0 sobrecupos en 20 corridas de concurrencia y en todas las corridas de carga y estrés, y los umbrales de rendimiento cumplidos con 300 usuarios. Los 4 defectos encontrados en v1.0.0 están corregidos y reprobados. El objetivo O6 queda pendiente solo de la aceptación del patrocinador en la presentación final.

## 1. Estado de cada objetivo

| Objetivo | Indicador | Resultado | Estado |
|---|---|---|---|
| O1 · Integridad de cupos | 0 sobrecupos en la ejecución final de los escenarios de concurrencia | 0 sobrecupos: 20 corridas de k6 con 2, 10, 50 y 200 usuarios; CP-CUP-02, 06 y 07 en 5 corridas; verificación SQL después de cada carga y del estrés | Cumplido |
| O2 · Prerrequisitos | 100 % de los casos ejecutados y 0 defectos críticos abiertos | 10 de 10 casos aprobados en v1.0.1; SCRUM-46 cerrado | Cumplido |
| O3 · Choques de horario | 100 % de las combinaciones de traslape detectadas | 7 de 7 combinaciones correctas en v1.0.1; SCRUM-47 cerrado | Cumplido |
| O4 · Bloqueos | 0 matrículas completadas con bloqueo activo | 5 de 5 casos aprobados; 0 filas `confirmada_con_bloqueo` en la verificación SQL; SCRUM-48 cerrado | Cumplido |
| O5 · Rendimiento y límites | Tiempo de respuesta y errores dentro de RNF-01 a RNF-03 | 3 corridas de carga aprobadas; estrés hasta 2 500 usuarios con 0 % de errores y 0 sobrecupos; 7 de 7 casos de límites aprobados | Cumplido |
| O6 · Documentación y cierre | Defectos en Jira, regresión ejecutada e informe entregado y aprobado | 4 Bugs con ciclo completo, regresión automática en cada push, este informe entregado | Pendiente de aceptación del patrocinador |

## 2. Métricas de ejecución

| Métrica | v1.0.0 | v1.0.1 |
|---|---|---|
| Casos de API ejecutados | 37 | 37 |
| Casos de API aprobados | 29 | 37 |
| Casos de API fallidos | 8 | 0 |
| Corridas de concurrencia con k6 | 4 | 20 |
| Inscritos para 1 cupo con 200 solicitudes | 20 | 1 |
| Corridas de carga con 300 usuarios | No aplica | 3 aprobadas de 3 |
| Corridas de estrés | No aplica | 1 |

Los 8 fallos de v1.0.0 son CP-CUP-02, 06 y 07, CP-PRE-04 y 07, CP-HOR-03 y 05 y CP-BLO-05, y todos corresponden a uno de los 4 defectos.

## 3. Defectos por severidad

| Severidad | Registrados | Corregidos y reprobados | Abiertos |
|---|---|---|---|
| Crítica | 1 · SCRUM-45 | 1 | 0 |
| Alta | 3 · SCRUM-46, 47 y 48 | 3 | 0 |
| Media y baja | 0 | 0 | 0 |

La causa raíz de cada defecto está en su Bug de Jira; la de SCRUM-45 se analizó con cinco porqués y la de SCRUM-48 con un Ishikawa resumido.

## 4. Rendimiento

**Carga del pico, CP-REN-01 a 03.** Rampa de 0 a 300 usuarios en 5 minutos y 10 minutos sostenidos, con 60 % de consultas, 30 % de inscripciones y 10 % de retiros y confirmaciones.

| Corrida | Solicitudes | Errores del servidor | p95 oferta | p95 inscribir | p95 retirar | p95 confirmar | p99 más alto | Resultado |
|---|---|---|---|---|---|---|---|---|
| 1 | 114 031 | 0 % | 6 ms | 13 ms | 5 ms | 10 ms | 21 ms | Aprobado |
| 2 | 113 678 | 0 % | 6 ms | 12 ms | 5 ms | 9 ms | 18 ms | Aprobado |
| 3 | 113 770 | 0 % | 6 ms | 13 ms | 5 ms | 10 ms | 21 ms | Aprobado |
| Umbral | | < 1 % | ≤ 1 000 ms | ≤ 2 000 ms | ≤ 2 000 ms | ≤ 2 000 ms | ≤ 4 000 ms | |

**Estrés, CP-REN-04.** +100 usuarios cada 2 minutos hasta superar 5 % de errores.

| Usuarios | Errores del servidor | p95 | p99 |
|---|---|---|---|
| 100 | 0 % | 6 ms | 9 ms |
| 300 | 0 % | 7 ms | 11 ms |
| 500 | 0 % | 16 ms | 222 ms |
| 800 | 0 % | 66 ms | 192 ms |
| 1 000 | 0 % | 623 ms | 746 ms |
| 1 100 | 0 % | 876 ms | 1 035 ms |
| 1 200 | 0 % | 1 214 ms | 1 368 ms |
| 1 500 | 0 % | 2 003 ms | 2 187 ms |
| 2 000 | 0 % | 3 498 ms | 3 745 ms |
| 2 500 | 0 % | 5 938 ms | 6 746 ms |

El sistema no llegó al punto de quiebre definido en el plan: las 25 etapas, hasta 2 500 usuarios, terminaron con 0 % de errores del servidor. En lugar de fallar, se vuelve más lento de forma gradual. El percentil 95 global se mantiene bajo 1 s hasta 1 100 usuarios, unas 3,7 veces el pico de 300, y el percentil 99 bajo 4 s hasta 2 100. Después del estrés, `sql/verificar_cupos.sql` y `sql/verificar_coherencia.sql` devolvieron 0 filas: ningún sobrecupo ni registro inconsistente. RNF-03 se cumple en lo que pide sobre los datos; el rechazo controlado por encima de la capacidad no se llegó a observar porque el sistema no falló. El estrés se ejecutó en tramos de 4 etapas sin reiniciar la base, y k6 compartía procesador con el sistema, así que la lentitud final mezcla la saturación del sistema con la del generador de carga. La tabla completa está en `evidencias/estres_resumen.md`.

## 5. Cobertura

| Elemento | Cubierto | Total |
|---|---|---|
| Reglas de negocio con al menos un caso | 14 | 14 |
| Requisitos no funcionales medidos | 3 | 3 |
| Requisitos del producto con cobertura total | 5 | 5 |
| Historias de usuario terminadas | 29 | 31 |
| Puntos de historia terminados | 90 | 97 |

La matriz completa, con las fórmulas de cobertura, está en `docs/matriz_trazabilidad.xlsx`.

## 6. Limitaciones

- Los tiempos se midieron en un ambiente de una sola computadora, con k6 y el sistema compartiendo procesador. Sirven para comparar versiones y para verificar los umbrales en el ambiente de pruebas; no se trasladan a producción.
- La expiración de sesión no se probó porque la API del ambiente no maneja sesiones.
- Las historias SCRUM-41 y SCRUM-43 quedan en revisión hasta la aceptación del patrocinador y el ensayo con todo el equipo.

## 7. Evidencias

| Evidencia | Archivo |
|---|---|
| Suite de API por versión | `evidencias/pytest_v1.0.0.html` y `pytest_v1.0.1.html` |
| Concurrencia | `evidencias/concurrencia_resumen.md` y `cup_*.html` |
| Carga | `evidencias/carga_v1.0.1_corrida1.html` a `corrida3.html` |
| Estrés | `evidencias/estres_resumen.md`, `estres_v1.0.1.json` y `estres_v1.0.1_etapas*.html` |
| Integridad después de cada corrida | `evidencias/integridad_v1.0.1.txt` |
| Casos y trazabilidad | `docs/casos_de_prueba.md` y `docs/matriz_trazabilidad.xlsx` |
| Defectos | Jira, SCRUM-45 a SCRUM-48 |
