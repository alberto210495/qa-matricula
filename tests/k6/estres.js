// CP-REN-04 · RNF-03: estrés hasta el punto de quiebre (SCRUM-36).
// +100 usuarios cada 2 minutos hasta superar 5 % de errores del servidor (Avance II, sección A.4).
// La corrida se detiene sola en la primera etapa que supera el 5 %; esa etapa es el punto de quiebre.
// Uso (desde la raíz, con la base reiniciada):  k6 run -e VERSION=1.0.1 tests/k6/estres.js
// Por tramos, sin reiniciar la base entre uno y otro, si el equipo no puede sostener una corrida larga:
//   k6 run -e INICIO=1 -e ETAPAS=4 tests/k6/estres.js   luego  -e INICIO=5 -e ETAPAS=4, y así sucesivamente
// Después: psql ... -f sql/verificar_cupos.sql y sql/verificar_coherencia.sql (RNF-03: 0 filas)
// Genera evidencias/estres_v<versión>.json y .html
import { accionDelPico, BASE } from './lib/operaciones.js';
import { reporteHtml } from './lib/reporte_html.js';

const PASO = parseInt(__ENV.PASO || '100');
const ETAPAS = parseInt(__ENV.ETAPAS || '25');
const INICIO = parseInt(__ENV.INICIO || '1');   // primera etapa de este tramo
const FIN = INICIO + ETAPAS - 1;
const DURACION_S = 120;   // 30 s de subida y 90 s sostenidos por etapa
const VERSION = __ENV.VERSION || '1.0.1';

const stages = [];
const thresholds = {};
for (let i = INICIO; i <= FIN; i++) {
  stages.push({ duration: '30s', target: PASO * i }, { duration: '90s', target: PASO * i });
  thresholds[`errores_servidor{etapa:${i}}`] = [{ threshold: 'rate<0.05', abortOnFail: true, delayAbortEval: '30s' }];
  thresholds[`http_req_duration{etapa:${i}}`] = ['p(95)<600000'];   // solo para que k6 reporte cada etapa
}

export const options = {
  scenarios: { estres: { executor: 'ramping-vus', startVUs: PASO * (INICIO - 1), stages, gracefulRampDown: '10s' } },
  thresholds,
  summaryTrendStats: ['avg', 'med', 'p(95)', 'p(99)', 'max'],
};

export function setup() {
  return { inicio: Date.now() };
}

export default function (d) {
  const etapa = Math.min(Math.floor((Date.now() - d.inicio) / (DURACION_S * 1000)) + INICIO, FIN);
  accionDelPico({ etapa: String(etapa) });
}

export function handleSummary(data) {
  const etapas = [];
  for (let i = INICIO; i <= FIN; i++) {
    const e = data.metrics[`errores_servidor{etapa:${i}}`];
    const t = data.metrics[`http_req_duration{etapa:${i}}`];
    if (!e || !t || t.values.count === 0) continue;
    etapas.push({
      etapa: i,
      usuarios: PASO * i,
      tasa_errores_pct: Number((e.values.rate * 100).toFixed(2)),
      p95_ms: Math.round(t.values['p(95)']),
      p99_ms: Math.round(t.values['p(99)']),
    });
  }
  const quiebre = etapas.find((x) => x.tasa_errores_pct > 5);
  const ultimaSana = [...etapas].reverse().find((x) => x.tasa_errores_pct < 1);
  const resumen = {
    caso: `CP-REN-04 · estrés, +${PASO} usuarios cada 2 minutos hasta superar 5 % de errores`,
    version: VERSION,
    api: BASE,
    etapas,
    tramo: `etapas ${INICIO} a ${FIN}`,
    punto_de_quiebre: quiebre ? `${quiebre.usuarios} usuarios (${quiebre.tasa_errores_pct} % de errores)` : `no se alcanzó hasta ${etapas.length ? etapas[etapas.length - 1].usuarios : 0} usuarios`,
    capacidad_con_menos_de_1pct_errores: ultimaSana ? `${ultimaSana.usuarios} usuarios` : 'ninguna etapa',
  };
  const extra = { 'Punto de quiebre': resumen.punto_de_quiebre, 'Capacidad con < 1 % de errores': resumen.capacidad_con_menos_de_1pct_errores };
  for (const x of etapas) extra[`Etapa ${x.etapa} · ${x.usuarios} usuarios`] = `${x.tasa_errores_pct} % errores · p95 ${x.p95_ms} ms`;
  const base = INICIO === 1 && FIN >= 25 ? `evidencias/estres_v${VERSION}` : `evidencias/estres_v${VERSION}_etapas${INICIO}-${FIN}`;
  return {
    stdout: `\n${JSON.stringify(resumen, null, 2)}\n`,
    [`${base}.json`]: JSON.stringify(resumen, null, 2),
    [`${base}.html`]: reporteHtml(data, { titulo: 'Estrés hasta el punto de quiebre', caso: resumen.caso, version: `v${VERSION}`, extra }),
  };
}
