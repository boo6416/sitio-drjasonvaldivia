/* Reflujo y hernia hiatal: modelo estomago() del reel «¿por qué se regresa el ácido?» (voz-clon/reel-reflujo, serie/mundos.js).
 * Al final, la funduplicatura: una parte del estómago envuelve el final del esófago. */
const VISTA = { d: 13.5, dMovil: 15, mx: 0.3, my: 0.1 };
const DUR = 16, ALERTA = -1, QUIETO = 8.6;
const PASOS = __PASOS__;
const E = (() => {
  const rnd = azar(11), grupo = new THREE.Group(); scene.add(grupo);
  const OSC = { colorBorde: 0x7a3a3a, borde: 0.05 };
  const cEso = curva([[0, 6.4, 0], [0, 4, 0], [0, 2, 0], [0, 0.9, 0]]);
  const ROSA = solido(0xf0b0a8); tubo(cEso, 0.36, 0, { mat: solido(0xeaa49c), ...OSC });
  const cEst = curva([[0.45, -0.15, 0], [1.1, -0.3, 0], [1.7, -0.9, 0], [1.5, -2.0, 0], [0.4, -2.9, 0], [-0.9, -2.9, 0], [-1.9, -2.3, 0]]);
  const est = tubo(cEst, 1.0, 0, { mat: ROSA, ...OSC, seg: 100 });
  const fundus = new THREE.Mesh(new THREE.SphereGeometry(1.15, 32, 24), ROSA); fundus.position.set(1.35, 0.25, 0);
  const fB = new THREE.Mesh(new THREE.SphereGeometry(1.2, 32, 24), plano(0x7a3a3a, { side: THREE.BackSide })); fB.position.copy(fundus.position);
  const tapa = new THREE.Mesh(new THREE.SphereGeometry(1.0, 32, 24), ROSA); tapa.position.set(0.45, -0.15, 0);
  const tB = new THREE.Mesh(new THREE.SphereGeometry(1.05, 32, 24), plano(0x7a3a3a, { side: THREE.BackSide })); tB.position.copy(tapa.position);
  for (const m of [est.a, est.b]) scene.remove(m);
  grupo.add(est.a, est.b, fB, fundus, tB, tapa);
  const diaMat = solido(0xb5524e);
  [-1, 1].forEach((k) => { const m = new THREE.Mesh(new THREE.BoxGeometry(5.6, 0.36, 1.6), diaMat); m.position.set(k * 3.3, 1.0, -0.2); m.rotation.z = -k * 0.07; scene.add(m); });
  const val = [-1, 1].map((k) => { const m = new THREE.Mesh(new THREE.SphereGeometry(0.2, 18, 14), solido(0xc0504a)); m.k = k; scene.add(m); return m; });
  const valvula = (c, dy = 0) => val.forEach((m) => { m.position.set(m.k * lerp(0.4, 0.16, c), 0.95 + dy, 0.45); m.scale.set(1.2, 1.5, 1); });
  const N = 46, jugo = bolitas(N, 0.11, 0xe6d94a, { emissive: 0x6b6500, emissiveIntensity: 0.4 });
  const base = Array.from({ length: N }, () => { const u = 0.3 + 0.62 * rnd(), p = cEst.getPoint(u); return V(p.x + (rnd() - 0.5) * 1.2, p.y + (rnd() - 0.5) * 0.9 - 0.2, 1.25); });
  /* la envoltura de la funduplicatura: un collar del mismo tejido del estómago alrededor del final del esófago */
  const collar = new THREE.Group(); collar.position.set(0, 0.5, 0.4); scene.add(collar);
  const cG = new THREE.TorusGeometry(0.66, 0.32, 20, 48), cM = new THREE.Mesh(cG, ROSA), cB = new THREE.Mesh(cG, plano(0x7a3a3a, { side: THREE.BackSide }));
  cB.scale.set(1.04, 1.04, 1.12); cM.rotation.x = cB.rotation.x = Math.PI / 2 - 0.42; collar.add(cB, cM);
  for (const y of [-0.12, 0.12]) { const l = new THREE.Mesh(new THREE.TorusGeometry(0.7, 0.018, 6, 48), plano(0xc77a72)); l.rotation.x = Math.PI / 2 - 0.42; l.position.y = y; l.position.z = 0.02; collar.add(l); }
  return { grupo, fundus, fB, cEso, cEst, valvula, jugo, base, N, collar };
})();
const comida = bolitas(5, 0.2, 0xf5a742), p = V(0, 0);

function escena(t) {
  /* 0–3.6 la válvula normal · 3.6–7.2 válvula floja, sube el ácido · 7.2–10.6 hernia hiatal · 10.6–15 funduplicatura · 15.1–15.8 el collar se va y vuelve a empezar */
  const sube = ss(7.2, 8.2, t) * (1 - ss(10.6, 11.4, t)), dy = 0.95 * sube;
  const floja = ss(3.6, 4.2, t) * (1 - ss(10.8, 11.6, t));
  const envuelve = ss(11.4, 12.8, t) * (1 - ss(15.1, 15.8, t));
  const pasa = tramo(t, 0.9, 2.6, 0.3);
  E.grupo.position.y = dy; E.valvula(1 - Math.max(pasa, 0.65 * floja), dy);
  E.collar.scale.setScalar(Math.max(1e-4, envuelve)); E.collar.visible = envuelve > 0.01;
  const kf = 1 - 0.18 * envuelve; E.fundus.scale.setScalar(kf); E.fB.scale.setScalar(kf);
  for (let i = 0; i < 5; i++) {
    const u = ss(0.4 + i * 0.22, 3.0 + i * 0.22, t);
    if (u < 0.7) E.cEso.getPoint(u / 0.7, p); else E.cEst.getPoint((u - 0.7) / 0.3 * 0.4, p);
    p.z = u < 0.7 ? 0.55 : 1.25; comida.pon(i, p, tramo(t, 0.2 + i * 0.22, 3.1 + i * 0.22, 0.2));
  }
  comida.listo();
  const fuga = floja * (0.7 + 0.35 * sube);
  for (let i = 0; i < E.N; i++) {
    const b = E.base[i]; p.set(b.x + 0.06 * Math.sin(t * 2 + i), b.y + dy + 0.05 * Math.cos(t * 2.3 + i), b.z);
    if (i % 3 === 0 && fuga > 0.05) { const f = (((t * 0.45 + i * 0.13) % 1) + 1) % 1, alto = fuga * 0.75; if (f < alto) { E.cEso.getPoint(1 - f, p); p.y += dy * (1 - f); p.x += 0.12 * Math.sin(i * 7 + t * 3); p.z = 0.55; } }
    E.jugo.pon(i, p, 1);
  }
  E.jugo.listo();
  tag("esofago", V(0, 3.4, 0.5), ss(0.3, 0.7, t) - ss(3.2, 3.5, t));
  tag("estomago", V(0.9, -1.4, 1.3), ss(0.5, 0.9, t) - ss(3.2, 3.5, t));
  tag("valvula", V(0.0, 1.35, 0.5), ss(1.0, 1.4, t) - ss(3.4, 3.7, t));
  tag("floja", V(0.0, 1.35, 0.5), ss(4.0, 4.4, t) - ss(7.0, 7.3, t));
  tag("acido", V(0, 3.4, 0.5), ss(4.8, 5.2, t) - ss(7.0, 7.3, t));
  tag("hiatal", V(1.4, 2.6, 1.3), ss(8.0, 8.4, t) - ss(10.4, 10.7, t));
  tag("refuerzo", V(0, 1.45, 0.8), ss(12.4, 12.8, t) - ss(14.8, 15.1, t));
}
