# Automatización, pirámide de pruebas y CI/CD

**Historias:** SCRUM-23, 24, 25, 26, 28, 29, 31, 33, 34, 37 (ejecución automatizada) · SCRUM-39 y 40 (regresión)
**Pipeline:** `.github/workflows/ci.yml` · resultados en la pestaña *Actions* del repositorio

## Pirámide de pruebas del proyecto

El equipo prueba un sistema que no desarrolla (MatriculaRef lo suministra TI), así que la base de la pirámide está en la API y no en pruebas unitarias del código.

| Nivel | Qué se prueba | Herramienta | Cantidad | Cuándo corre |
|---|---|---|---|---|
| Rendimiento y concurrencia | Último cupo con 2, 10, 50 y 200 usuarios simultáneos; carga del pico con 300 usuarios; estrés hasta el punto de quiebre | k6 | Concurrencia y carga corta en CI; carga completa y estrés a mano | Cada push y antes de cada informe |
| Sistema (humo) | Que API, oferta y Tesorería respondan antes de probar | k6 | 5 verificaciones | Cada push y antes de cada sesión |
| API e integración | Cada regla de negocio: cupos, prerrequisitos, horario, bloqueos, límites; integración API–base–Tesorería | pytest | 37 casos con escenarios Dado / Cuando / Entonces | Cada push |
| Aceptación | Recorrido de los flujos con el patrocinador | Swagger UI (`/docs`) | Sesión de Review | Por Sprint |

**Justificación:** los riesgos del acta son de reglas de negocio y de concurrencia sobre la base de datos. Las pruebas de API son rápidas (37 casos en unos 5 segundos), no dependen de una interfaz y verifican cada regla con su código de rechazo, por eso son la capa más ancha. La concurrencia necesita generar carga real, por eso va con k6 en una capa aparte. Unitarias e interfaz web quedan fuera: no hay código propio que probar a ese nivel ni portal web en el ambiente (ver `docs/diferencias_produccion.md`).

## Pipeline de CI

| Etapa | Qué hace | Si falla |
|---|---|---|
| Evento disparador | Push a cualquier rama, pull request hacia `main` o ejecución manual | — |
| Análisis | `ruff` revisa errores de sintaxis, nombres indefinidos e imports sin usar en `sut/`, `tests/` y `data/` | Se detiene el pipeline |
| Compilación y despliegue | `docker compose up --build --wait` construye las imágenes y levanta API, base y Tesorería | Se detiene la versión |
| Prueba de humo | k6 `smoke.js` | Se detiene la versión |
| Pruebas automatizadas | pytest, 37 casos de API | Falla la versión |
| Validación de concurrencia | k6 `concurrencia_ultimo_cupo.js` con 2, 10, 50 y 200 usuarios sobre 1 cupo; el umbral falla si hay sobrecupo | Falla la versión |
| Integridad | `sql/verificar_coherencia.sql` al final de la corrida; guarda `evidencias/integridad_<versión>.txt` | Falla la versión si devuelve filas |
| Carga corta | k6 `carga_pico.js` con 50 usuarios por 1,5 minutos y los umbrales RNF-01 y RNF-02; solo v1.0.1 | Falla v1.0.1 |
| Artefactos | Informes HTML, JSON y JUnit en `evidencias/` y el catálogo `docs/casos_de_prueba.md` con los resultados | Siempre se publican |

Corre dos versiones del sistema en paralelo:

- **v1.0.1 · regresión.** Reglas corregidas. Es la compuerta: un pull request hacia `main` solo se integra si esta versión pasa completa.
- **v1.0.0 · detección.** Sistema con las fallas del acta. Se espera que falle; muestra qué defectos detecta la suite y no bloquea la integración.

## Ejecución local (Windows)

```powershell
cd docker; docker compose up -d --build; cd ..
py -m pip install -r tests/api/requirements.txt
py -m pytest --html=evidencias/pytest_v1.0.0.html --self-contained-html --junitxml=evidencias/pytest_v1.0.0.xml

# Versión corregida (v1.0.1)
$env:MODO_DEFECTOS="0"; cd docker; docker compose up -d; cd ..
py -m pytest --html=evidencias/pytest_v1.0.1.html --self-contained-html --junitxml=evidencias/pytest_v1.0.1.xml
Remove-Item Env:MODO_DEFECTOS; cd docker; docker compose up -d; cd ..

py tests/api/catalogo.py    # genera docs/casos_de_prueba.md con los resultados de ambas versiones
```

La suite reinicia la base antes de cada caso, así que no hace falta correr `data/reset.ps1` entre casos.
