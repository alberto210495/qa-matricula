# Estrés hasta el punto de quiebre · CP-REN-04 (SCRUM-36)

Ejecutado el 14/12/2026 sobre v1.0.1 con `tests/k6/estres.js`. 7 tramos de 4 etapas y uno de 1, sin reiniciar la base entre tramos; k6 y el sistema en la misma máquina de 2 núcleos.

| Etapa | Usuarios | Errores del servidor | p95 | p99 |
|---|---|---|---|---|
| 1 | 100 | 0 % | 6 ms | 9 ms |
| 2 | 200 | 0 % | 7 ms | 11 ms |
| 3 | 300 | 0 % | 7 ms | 11 ms |
| 4 | 400 | 0 % | 9 ms | 15 ms |
| 5 | 500 | 0 % | 16 ms | 222 ms |
| 6 | 600 | 0 % | 20 ms | 44 ms |
| 7 | 700 | 0 % | 28 ms | 54 ms |
| 8 | 800 | 0 % | 66 ms | 192 ms |
| 9 | 900 | 0 % | 388 ms | 696 ms |
| 10 | 1000 | 0 % | 623 ms | 746 ms |
| 11 | 1100 | 0 % | 876 ms | 1035 ms |
| 12 | 1200 | 0 % | 1214 ms | 1368 ms |
| 13 | 1300 | 0 % | 1655 ms | 1974 ms |
| 14 | 1400 | 0 % | 1666 ms | 1810 ms |
| 15 | 1500 | 0 % | 2003 ms | 2187 ms |
| 16 | 1600 | 0 % | 2300 ms | 2493 ms |
| 17 | 1700 | 0 % | 2845 ms | 3144 ms |
| 18 | 1800 | 0 % | 3057 ms | 3256 ms |
| 19 | 1900 | 0 % | 3185 ms | 3374 ms |
| 20 | 2000 | 0 % | 3498 ms | 3745 ms |
| 21 | 2100 | 0 % | 3550 ms | 3765 ms |
| 22 | 2200 | 0 % | 4219 ms | 4408 ms |
| 23 | 2300 | 0 % | 4542 ms | 4698 ms |
| 24 | 2400 | 0 % | 4799 ms | 4958 ms |
| 25 | 2500 | 0 % | 5938 ms | 6746 ms |

- Punto de quiebre: no se alcanzó: 0 % de errores del servidor en las 25 etapas, hasta 2 500 usuarios.
- Capacidad dentro de RNF-01: 1100 usuarios con p95 global ≤ 1 s; 2100 usuarios con p99 ≤ 4 s.
- Degradación: el sistema no falla: se vuelve más lento de forma gradual, de p95 9 ms con 400 usuarios a 5 938 ms con 2 500.
- Integridad después del estrés: sql/verificar_cupos.sql: 0 secciones con sobrecupo; sql/verificar_coherencia.sql: 0 filas.

Los informes HTML de cada tramo están en `evidencias/estres_v1.0.1_etapas<inicio>-<fin>.html`.
