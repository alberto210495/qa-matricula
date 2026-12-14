# Recomendaciones de mejora (E8 · SCRUM-42)

Grupo 7 · versión 1.0 del 14/12/2026

Cada recomendación sale de un defecto o de un hallazgo concreto del proyecto y está ordenada por impacto: primero lo que protege la integridad de la matrícula, después lo que reduce el riesgo de repetir los defectos y al final el proceso del equipo.

## Producto: sistema de matrícula

| Prioridad | Recomendación | Se basa en | Impacto |
|---|---|---|---|
| 1 · Crítica | Tomar un bloqueo de fila sobre la sección, `SELECT … FOR UPDATE`, o usar una restricción en la base antes de contar los cupos, y nunca validar fuera de la transacción que escribe la inscripción | SCRUM-45 · DEF-01: 20 solicitudes simultáneas obtenían el último cupo; cinco porqués en el Bug | Evita el sobrecupo, la falla de mayor impacto del acta |
| 2 · Crítica | Mantener en producción una prueba de concurrencia automática sobre el último cupo con 2, 10, 50 y 200 solicitudes, que falle el despliegue si hay sobrecupo | CP-CUP-02 y el script de k6: fue la única forma confiable de reproducir DEF-01 | Detecta regresiones de concurrencia antes de un periodo de matrícula |
| 3 · Alta | Aceptar como prerrequisito solo el estado «aprobado» y escribir la regla como lista de estados válidos, no de estados excluidos | SCRUM-46 · DEF-02: un curso «en curso» contaba como aprobado | Evita matrículas indebidas en cursos de niveles superiores |
| 4 · Alta | Detectar choques con la condición completa de traslape, inicio nuevo < fin existente y fin nuevo > inicio existente, y probarla con las 7 combinaciones de `FIXTURES.md` | SCRUM-47 · DEF-03: solo se detectaba el choque cuando el curso nuevo empezaba dentro del existente | Elimina reprocesos por horarios incompatibles |
| 5 · Alta | Volver a consultar Tesorería y el bloqueo académico al confirmar, no solo al inscribir, y liberar los cupos apartados si hay bloqueo | SCRUM-48 · DEF-04: un bloqueo aplicado a mitad de la matrícula no impedía confirmar | Protege el control financiero de la institución |
| 6 · Media | Ejecutar `sql/verificar_coherencia.sql` después de cada cierre de matrícula en producción como control de integridad | SCRUM-24: la consulta encontró 0 fallas en todas las corridas finales y es barata de ejecutar | Detecta datos inconsistentes aunque falle otra defensa |
| 7 · Media | Agregar expiración de sesión a la API y probarla con los casos que quedaron fuera del alcance | SCRUM-37: la sesión expirada no se pudo probar porque la API del ambiente no maneja sesiones | Cierra el único criterio de límites que quedó sin evidencia |
| 8 · Media | Repetir la carga y el estrés en un ambiente con la capacidad de producción antes del primer periodo real | Riesgo R1: los tiempos medidos en el ambiente de pruebas no se trasladan a producción | Confirma RNF-01 a RNF-03 con datos de la infraestructura real |

## Proceso del equipo

| Prioridad | Recomendación | Se basa en | Impacto |
|---|---|---|---|
| 1 · Alta | Revisar el tablero de Jira cada semana con un responsable fijo y mover una historia a Done solo con evidencia enlazada | Retrospectiva del 2/11: el tablero no se movió del 3/11 al 13/12 | Permite detectar el atraso cuando todavía se puede corregir |
| 2 · Alta | Invitar a todo el equipo a Jira y GitHub desde el primer sprint | Lección «Trabajo en equipo»: el registro quedó en una sola cuenta | Hace visible el aporte de cada integrante |
| 3 · Media | Automatizar desde el Sprint 2, no al cierre | La reprueba de los 4 defectos tomó unos 15 segundos con la suite | Reduce el costo de cada regresión a casi cero |
| 4 · Media | Grabar cada Daily Scrum y Sprint Review y guardar el enlace en OneDrive el mismo día | No se grabaron las sesiones | Deja evidencia de las decisiones |
| 5 · Media | Tener un ambiente que otro grupo pueda levantar antes de la primera review | En la review del 2/11 no había producto funcionando | Permite una evaluación externa real del producto |
