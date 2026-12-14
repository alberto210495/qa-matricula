// CP-REN-01 a 03 · RNF-01 y RNF-02: carga del pico de matrícula (SCRUM-35).
// Rampa de 0 a 300 usuarios en 5 minutos y 10 minutos sostenidos (Avance II, sección A.4).
// Uso (desde la raíz del repositorio, con la base reiniciada):
//   k6 run -e VERSION=1.0.1 -e CORRIDA=1 tests/k6/carga_pico.js
// Prueba corta para ensayar:  k6 run -e RAMPA=30s -e SOSTENIDO=1m -e USUARIOS=50 tests/k6/carga_pico.js
// Genera evidencias/carga_v<versión>_corrida<N>.json y .html
import { accionDelPico, porOperacion, BASE } from './lib/operaciones.js';
import { reporteHtml } from './lib/reporte_html.js';

const USUARIOS = parseInt(__ENV.USUARIOS || '300');
const RAMPA = __ENV.RAMPA || '5m';
const SOSTENIDO = __ENV.SOSTENIDO || '10m';
const VERSION = __ENV.VERSION || '1.0.1';
const CORRIDA = __ENV.CORRIDA || '1';

export const options = {
  scenarios: {
    pico: {
      executor: 'ramping-vus',
      startVUs: 0,
      stages: [
        { duration: RAMPA, target: USUARIOS },
        { duration: SOSTENIDO, target: USUARIOS },
        { duration: '20s', target: 0 },
      ],
      gracefulRampDown: '15s',
    },
  },
  // Umbrales RNF-01 y RNF-02 (Avance II, sección A.5)
  thresholds: {
    'http_req_duration{op:oferta}': ['p(95)<1000', 'p(99)<4000'],
    'http_req_duration{op:inscribir}': ['p(95)<2000', 'p(99)<4000'],
    'http_req_duration{op:retirar}': ['p(95)<2000', 'p(99)<4000'],
    'http_req_duration{op:confirmar}': ['p(95)<2000', 'p(99)<4000'],
    'http_reqs{op:oferta}': ['count>=0'],
    'http_reqs{op:inscribir}': ['count>=0'],
    'http_reqs{op:retirar}': ['count>=0'],
    'http_reqs{op:confirmar}': ['count>=0'],
    errores_servidor: ['rate<0.01'],
  },
  summaryTrendStats: ['avg', 'med', 'p(90)', 'p(95)', 'p(99)', 'max'],
};

export default function () {
  accionDelPico();
}

export function handleSummary(data) {
  const ops = porOperacion(data);
  const err = data.metrics.errores_servidor ? data.metrics.errores_servidor.values.rate : 0;
  const umbralesOk = Object.values(data.metrics).every((m) => Object.values(m.thresholds || {}).every((t) => t.ok));
  const resumen = {
    caso: `CP-REN-01 a 03 · carga del pico, ${USUARIOS} usuarios (rampa ${RAMPA}, sostenido ${SOSTENIDO})`,
    version: VERSION,
    corrida: CORRIDA,
    api: BASE,
    solicitudes_totales: data.metrics.http_reqs.values.count,
    solicitudes_por_segundo: Number(data.metrics.http_reqs.values.rate.toFixed(1)),
    tasa_errores_servidor_pct: Number((err * 100).toFixed(3)),
    por_operacion: ops,
    resultado: umbralesOk ? 'APROBADO' : 'FALLIDO',
  };
  const base = `evidencias/carga_v${VERSION}_corrida${CORRIDA}`;
  const extra = { 'Resultado': resumen.resultado, 'Errores del servidor': `${resumen.tasa_errores_servidor_pct} %` };
  for (const [op, f] of Object.entries(ops)) extra[`p95 / p99 ${op}`] = `${f.p95_ms} ms / ${f.p99_ms} ms (${f.solicitudes} solicitudes)`;
  return {
    stdout: `\n${JSON.stringify(resumen, null, 2)}\n`,
    [`${base}.json`]: JSON.stringify(resumen, null, 2),
    [`${base}.html`]: reporteHtml(data, { titulo: 'Carga del pico de matrícula', caso: resumen.caso, version: `v${VERSION}`, extra }),
  };
}
