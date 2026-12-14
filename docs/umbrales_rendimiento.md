# Umbrales de rendimiento · RNF-01 a RNF-03 (SCRUM-14 · EDT 5.3.1)

Grupo 7 · versión 1.0 del 14/12/2026

Estos son los umbrales con los que se aprueba o rechaza la carga y el estrés. Salen de la sección A.5 del Avance II v2.0 y están escritos como umbrales de k6 en `tests/k6/carga_pico.js`, de modo que cada corrida los evalúa sola.

## Volumen del pico

| Parámetro | Valor |
|---|---|
| Usuarios simultáneos del pico | 300 |
| Rampa | De 0 a 300 usuarios en 5 minutos |
| Duración sostenida | 10 minutos con 300 usuarios |
| Mezcla de operaciones | 60 % consulta de oferta, 30 % inscripción, 10 % retiro y confirmación |
| Pausa entre acciones de un mismo usuario | 1 a 3 segundos, al azar |
| Repeticiones | 3 corridas con la base reiniciada antes de cada una |

## Umbrales por operación

| Código | Operación | Métrica | Umbral |
|---|---|---|---|
| RNF-01 | Consultar oferta | Percentil 95 | ≤ 1 s |
| RNF-01 | Inscribir | Percentil 95 | ≤ 2 s |
| RNF-01 | Retirar | Percentil 95 | ≤ 2 s |
| RNF-01 | Confirmar | Percentil 95 | ≤ 2 s |
| RNF-01 | Todas | Percentil 99 | ≤ 4 s |
| RNF-02 | Todas | Errores del servidor, HTTP 5xx o espera agotada de 10 s | < 1 % de las solicitudes |
| RNF-03 | Estrés | Comportamiento por encima de la capacidad | Rechazo controlado, 0 sobrecupos y 0 registros inconsistentes |

Los rechazos por reglas de negocio, como 409 por falta de cupo o 404 por inscripción inexistente, son respuestas correctas del sistema y no cuentan como error.

## Estrés

| Parámetro | Valor |
|---|---|
| Escalones | +100 usuarios cada 2 minutos: 30 segundos de subida y 90 sostenidos |
| Corte | La primera etapa con más de 5 % de errores del servidor es el punto de quiebre y detiene la corrida |
| Verificación posterior | `sql/verificar_cupos.sql` y `sql/verificar_coherencia.sql` deben devolver 0 filas |

## Aprobación

El líder de QA propuso estos umbrales en el Avance II v2.0, que el docente revisó como patrocinador del caso de estudio. No se firmó un acta aparte; la versión vigente del acuerdo es este archivo, versionado en Git, y queda sujeta a la aceptación del patrocinador en la presentación final.
