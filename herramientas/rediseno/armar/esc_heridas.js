/* Heridas complejas y terapia VAC: corte de piel con las mismas capas que el modelo piel() de los reels (voz-clon/serie/mundos.js).
 * Herida abierta con tejido muerto → desbridamiento → esponja, película y bomba → se rellena desde el fondo → cierra. */
const VISTA = { d: 11, dMovil: 12.5, mx: 0.9, my: 1.6 };
const DUR = 16, ALERTA = -1, QUIETO = 10.2;
const PASOS = __PASOS__;
const Y0 = 2.0, EPI = 0.22, DER = 0.75, FT = Y0 - EPI - DER, FB = -1.6, X0 = -9, X1 = 9;
let W = 1.3, H = 1.55;
const prof = (x) => Math.exp(-(((x / W) ** 2) ** 3)), F = (x) => Y0 - H * prof(x);
const cont = capa(plano(0x9a6a4a)), epi = capa(solido(0xe6ae88)), der = capa(solido(0xf6c9b8)), fat = capa(solido(0xfcecbc));
const mus = new THREE.Mesh(new THREE.BoxGeometry(X1 - X0, 7, 3), solido(0xcc615c)); mus.position.set(0, FB - 3.5, -1.5); scene.add(mus);
const fas = new THREE.Mesh(new THREE.BoxGeometry(X1 - X0, 0.1, 3.02), plano(0xfdf3e3)); fas.position.set(0, FB - 0.03, -1.5); scene.add(fas);
for (let k = 1; k < 18; k++) { const l = new THREE.Mesh(new THREE.BoxGeometry(X1 - X0, 0.04, 0.02), plano(0xa9423f)); l.position.set(0, FB - 0.1 - 0.36 * k, 0.01); scene.add(l); }
/* el fondo de la herida: amarillo con manchas negras (tejido muerto) → rojo granuloso (tejido sano) */
const fondoMat = solido(0xd9c47a), fondo = capa(fondoMat); fondo.position.z = 0.005; fondo.scale.z = 0.002;
const esponjaMat = solido(0x2f3338, { transparent: true }), esponja = capa(esponjaMat); esponja.position.z = 0.01; esponja.scale.z = 0.002;
const rnd = azar(31), cel = [];
for (let j = 0, y = FB + 0.24; y < FT - 0.15; y += 0.31, j++) for (let x = X0 + (j % 2) * 0.18; x < X1; x += 0.36) cel.push({ x: x + (rnd() - 0.5) * 0.07, y: y + (rnd() - 0.5) * 0.07, k: 0.9 + rnd() * 0.2 });
const celulas = bolitas(cel.length, 0.165, 0xf6d06a), p = V(0, 0);
const NM = 6, manchas = bolitas(NM, 0.17, 0x2a1d17), NG = 16, granos = bolitas(NG, 0.1, 0xd9534d), NP = 26, poros = bolitas(NP, 0.05, 0x6b7680);
const mX = Array.from({ length: NM }, (_, i) => -0.75 + (1.5 * i) / (NM - 1) + (rnd() - 0.5) * 0.15), gX = Array.from({ length: NG }, (_, i) => -0.85 + (1.7 * i) / (NG - 1));
const pP = Array.from({ length: NP }, () => [rnd() * 2 - 1, rnd()]);
const tope = (x) => Math.min(Y0, F(x));
let clave = "";
function actualiza() {
  const k = W.toFixed(3) + "," + H.toFixed(3); if (k === clave) return; clave = k;
  const mn = (f) => (x) => Math.min(f(x), F(x));
  pon(cont, franja(X0, X1, mn(() => Y0 + 0.07), mn(() => Y0), 400)); pon(epi, franja(X0, X1, mn(() => Y0), mn(() => Y0 - EPI), 400));
  pon(der, franja(X0, X1, mn(() => Y0 - EPI), mn(() => FT), 400)); pon(fat, franja(X0, X1, mn(() => FT), () => FB, 400));
  pon(fondo, franja(-1.6 * W, 1.6 * W, (x) => F(x), (x) => F(x) - 0.32 * prof(x) ** 4, 160));
  pon(esponja, franja(-1.05 * W, 1.05 * W, () => Y0 - 0.01, (x) => Math.min(Y0 - 0.01, F(x) + 0.01), 160));
  cel.forEach((c, i) => { const vis = (1 - ss(FT - 0.24, FT - 0.1, c.y)) * ss(FB + 0.05, FB + 0.2, c.y) * (1 - ss(F(c.x) - 0.32, F(c.x) - 0.12, c.y)) * c.k; p.set(c.x, c.y, 0.02); celulas.pon(i, p, vis, vis * 0.45); });
  celulas.listo();
}
/* película, tubo y bomba portátil */
const pelMat = plano(0x9fd3ea, { transparent: true, opacity: 0.6, depthWrite: false }), pelicula = new THREE.Mesh(new THREE.BoxGeometry(1, 0.07, 0.4), pelMat); pelicula.renderOrder = 5; scene.add(pelicula);
const cTubo = curva([[0, Y0 + 0.1, 0.1], [0.2, Y0 + 0.9, 0.1], [1.0, Y0 + 1.55, 0.1], [2.5, Y0 + 1.85, 0.1]]), tub = tubo(cTubo, 0.12, 0xe6ecef, { colorBorde: 0x5b6b73 });
tub.mat.transparent = true; tub.b.material.transparent = true;
const bomba = new THREE.Group(); bomba.position.set(3.15, Y0 + 1.85, 0); scene.add(bomba);
const bM = solido(0xf2f5f7, { transparent: true }), bB = plano(0x5b6b73, { transparent: true });
{ const g = new THREE.BoxGeometry(1.1, 1.3, 0.5), a = new THREE.Mesh(g, bM), b = new THREE.Mesh(new THREE.BoxGeometry(1.18, 1.38, 0.46), bB); b.position.z = -0.03; bomba.add(b, a);
  const pan = new THREE.Mesh(new THREE.PlaneGeometry(0.7, 0.42), plano(0x4cc38a, { transparent: true })); pan.position.set(0, 0.2, 0.26); bomba.add(pan);
  const dep = new THREE.Mesh(new THREE.PlaneGeometry(0.7, 0.32), plano(0xe2c25a, { transparent: true, opacity: 0.8 })); dep.position.set(0, -0.3, 0.26); bomba.add(dep); }
const cGota = curva([[-0.3, Y0 - 0.75, 0.1], [0, Y0 - 0.25, 0.1], [0, Y0 + 0.1, 0.1], [0.2, Y0 + 0.9, 0.1], [1.0, Y0 + 1.55, 0.1], [2.5, Y0 + 1.85, 0.1]]);
const NGO = 12, gotas = bolitas(NGO, 0.075, 0xe2c25a, { emissive: 0x4a3a00, emissiveIntensity: 0.3 });
const cicMat = plano(0xd98f86, { transparent: true }), cicatriz = new THREE.Mesh(new THREE.PlaneGeometry(1, 0.06), cicMat); cicatriz.position.set(0, Y0 + 0.075, 0.12); cicatriz.renderOrder = 6; scene.add(cicatriz);
const c1 = new THREE.Color();
const opac = (o) => { esponjaMat.opacity = o; esponja.visible = o > 0.01; };

function escena(t) {
  /* 0–3.3 tejido muerto · 3.3–6 desbridamiento · 6–9.4 se coloca el VAC · 9.4–13 succión, se rellena · 13.2–15 se retira y cierra · 15–16 fundido al inicio */
  const R = t < 15.5 ? 1 : 0;
  cv.style.opacity = (t < 15.5 ? 1 - ss(15.0, 15.5, t) : ss(15.5, 16, t)).toFixed(3);
  const limpia = ss(3.3, 5.2, t) * R, fill = ss(9.6, 12.8, t) * R, cierra = ss(13.4, 14.8, t) * R;
  const vac = ss(6.0, 6.8, t) * (1 - ss(13.0, 13.6, t)) * R, pel = ss(6.6, 7.2, t) * (1 - ss(13.0, 13.4, t)) * R, eq = ss(7.0, 7.6, t) * (1 - ss(13.0, 13.4, t)) * R;
  const suc = ss(9.4, 9.8, t) * (1 - ss(12.8, 13.1, t)) * R;
  W = lerp(1.3 + 0.15 * limpia, 0.85, fill) * lerp(1, 0.45, cierra);
  H = Math.max(0.001, lerp(1.55 + 0.1 * limpia, 0.4, fill) * (1 - cierra));
  actualiza();
  fondoMat.color.set(0xd9c47a).lerp(c1.set(0xc8443e), limpia);
  fondo.visible = H > 0.03;
  opac(vac);
  for (let i = 0; i < NM; i++) { const x = mX[i] * W / 1.3; p.set(x, F(x) - 0.03, 0.06); manchas.pon(i, p, (1 - limpia) * (H > 0.05 ? 1 : 0), 0.3); }
  manchas.listo();
  for (let i = 0; i < NG; i++) { const x = gX[i] * W; p.set(x, F(x) + 0.01, 0.06); granos.pon(i, p, limpia * (1 - cierra) * (1 - 0.7 * vac) * (1 - ss(0.75, 1, Math.abs(gX[i]))), 0.6); }
  granos.listo();
  for (let i = 0; i < NP; i++) { const x = pP[i][0] * W * 0.8, y = lerp(F(x) + 0.08, Y0 - 0.08, pP[i][1]); p.set(x, y, 0.06); poros.pon(i, p, vac * (y < Y0 - 0.05 && y > F(x) ? 1 : 0)); }
  poros.listo();
  pelicula.scale.set(2 * W + 2.2, 1, 1); pelicula.position.set(0, Y0 + 0.1, 0.05); pelMat.opacity = 0.6 * pel; pelicula.visible = pel > 0.01;
  tub.mat.opacity = eq; tub.b.material.opacity = eq; tub.a.visible = tub.b.visible = eq > 0.01;
  bomba.visible = eq > 0.01; bomba.traverse((m) => { if (m.material) m.material.opacity = m.material === bB || m.material === bM ? eq : eq * 0.9; });
  for (let i = 0; i < NGO; i++) { const u = (((t * 0.35 + i / NGO) % 1) + 1) % 1; cGota.getPoint(u, p); p.z = 0.25; gotas.pon(i, p, suc * Math.sin(Math.PI * Math.min(1, u * 1.15))); }
  gotas.listo();
  const cic = ss(14.2, 14.8, t) * R; cicatriz.scale.x = Math.max(1e-3, 1.1 * cic); cicMat.opacity = cic; cicatriz.visible = cic > 0.01;
  tag("abierta", V(0, Y0 + 0.3, 0.3), ss(0.3, 0.7, t) - ss(3.0, 3.3, t));
  tag("muerto", V(0.35, F(0.35) + 0.3, 0.3), ss(0.9, 1.3, t) - ss(3.2, 3.5, t));
  tag("limpia", V(0, F(0) + 0.35, 0.3), ss(4.4, 4.8, t) - ss(5.8, 6.1, t));
  tag("esponja", V(-0.35, Y0 - 0.45, 0.3), ss(6.6, 7.0, t) - ss(9.0, 9.3, t));
  tag("pelicula", V(W + 1.0, Y0 + 0.25, 0.3), ss(7.2, 7.6, t) - ss(9.0, 9.3, t));
  tag("succion", V(1.1, Y0 + 1.85, 0.3), ss(9.6, 10.0, t) - ss(12.4, 12.7, t));
  tag("fondo", V(-1.2, FT - 0.75, 0.3), ss(10.4, 10.8, t) - ss(12.6, 12.9, t));
  tag("cierra", V(0, Y0 + 0.3, 0.3), ss(14.2, 14.6, t) - ss(14.9, 15.1, t));
}
