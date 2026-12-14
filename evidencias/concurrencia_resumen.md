# Concurrencia sobre el último cupo · CP-CUP-01 a 04 con k6 (SCRUM-22, SCRUM-40)

Sección 1, cupo 1. Base reiniciada antes de cada corrida. Ejecutado el 14/12/2026 con `tests/k6/concurrencia_ultimo_cupo.js`.

| Versión | Solicitudes simultáneas | Corridas | Aceptadas por corrida | Inscritos en la base | Resultado |
|---|---|---|---|---|---|
| v1.0.0 | 2 | 1 | 2 | 2 | Fallido |
| v1.0.0 | 10 | 1 | 10 | 10 | Fallido |
| v1.0.0 | 50 | 1 | 20 | 20 | Fallido |
| v1.0.0 | 200 | 1 | 20 | 20 | Fallido |
| v1.0.1 | 2 | 5 | 1 | 1 | Aprobado |
| v1.0.1 | 10 | 5 | 1 | 1 | Aprobado |
| v1.0.1 | 50 | 5 | 1 | 1 | Aprobado |
| v1.0.1 | 200 | 5 | 1 | 1 | Aprobado |

En v1.0.0 el sobrecupo crece con la concurrencia y se detiene en 20 porque la API atiende como máximo 20 conexiones a la base a la vez. En v1.0.1 las 20 corridas terminan con exactamente 1 inscrito.

Informes HTML: `cup_<N>u_seccion1.html` es la última corrida de v1.0.1 y `cup_v1.0.0_<N>u_seccion1.html` la de v1.0.0.
