// Operaciones del periodo pico, compartidas por la prueba de carga y la de estrés.
// Mezcla definida en el Avance II, sección A.4 (O5): 60 % consulta de oferta, 30 % inscripción,
// 10 % retiro y confirmación. Usa los datos masivos: estudiantes 10001-12000 y secciones 100-219
// de los cursos GEN001 a GEN040 (data/generar_datos.py).
import http from 'k6/http';
import { sleep } from 'k6';
import { Rate } from 'k6/metrics';

export const BASE = __ENV.BASE_URL || 'http://localhost:8000';
export const errores = new Rate('errores_servidor');   // HTTP 5xx o tiempo de espera agotado (RNF-02)
export const rechazosNegocio = new Rate('rechazos_negocio'); // 409/404 esperados por las reglas: no cuentan como error

const JSON_H = { 'Content-Type': 'application/json' };
const PARAMS = (op, extra = {}) => ({ headers: JSON_H, timeout: '10s', tags: { op, ...extra } });

// Cada usuario virtual guarda sus inscripciones para poder retirarlas después.
const mias = [];

function registrar(r) {
  const fallo = r.status === 0 || r.status >= 500;
  errores.add(fallo);
  rechazosNegocio.add(r.status === 409 || r.status === 404);
  return r;
}

const azar = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;

export function estudianteDelUsuario() {
  return 10001 + ((__VU - 1) % 2000);
}

// Una iteración = una acción de un estudiante y una pausa de 1 a 3 s, como una persona real.
export function accionDelPico(tagsExtra = {}) {
  const estudiante = estudianteDelUsuario();
  const p = Math.random();
  if (p < 0.6) {
    const curso = `GEN${String(azar(1, 40)).padStart(3, '0')}`;
    registrar(http.get(`${BASE}/oferta?curso=${curso}`, PARAMS('oferta', tagsExtra)));
  } else if (p < 0.9) {
    const r = registrar(http.post(`${BASE}/inscripciones`,
      JSON.stringify({ estudiante_id: estudiante, seccion_id: azar(100, 219) }), PARAMS('inscribir', tagsExtra)));
    if (r.status === 201) mias.push(r.json('inscripcion_id'));
  } else if (mias.length > 0 && Math.random() < 0.5) {
    const id = mias.splice(azar(0, mias.length - 1), 1)[0];
    registrar(http.del(`${BASE}/inscripciones/${id}`, null, PARAMS('retirar', tagsExtra)));
  } else {
    registrar(http.post(`${BASE}/estudiantes/${estudiante}/confirmar`, null, PARAMS('confirmar', tagsExtra)));
  }
  sleep(1 + Math.random() * 2);
}

// Percentiles por operación a partir del resumen de k6.
export function porOperacion(data) {
  const filas = {};
  for (const op of ['oferta', 'inscribir', 'retirar', 'confirmar']) {
    const m = data.metrics[`http_req_duration{op:${op}}`];
    const c = data.metrics[`http_reqs{op:${op}}`];
    if (!m) continue;
    filas[op] = {
      solicitudes: c ? c.values.count : null,
      p95_ms: Math.round(m.values['p(95)']),
      p99_ms: Math.round(m.values['p(99)']),
      max_ms: Math.round(m.values.max),
    };
  }
  return filas;
}
