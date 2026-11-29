/* Quistes y lipomas: modelo piel() de los reels «quiste sebáceo» y «lipoma». A la izquierda un quiste, a la derecha un lipoma. */
const VISTA = { d: 12, dMovil: 13, mx: 0, my: 0.5 };
const DUR = 15, ALERTA = -1, QUIETO = 6.5;
const PASOS = __PASOS__;
const XQ = -1.75, XL = 1.85;
const P = (() => {
  const Y0 = 2.0, EPI = 0.22, DER = 0.75, FT = Y0 - EPI - DER, FB = -1.6, X0 = -9, X1 = 9, rnd = azar(23);
  const b = [{ x: XQ, y: 0.5, R: 0.3 }, { x: XL, y: -0.25, R: 0.3 }].map((q) => ({ ...q, cx: q.x, A: 0, s: 1, ex: 1, ey: 1 }));
  const B = (x) => b.reduce((a, q) => a + q.A * Math.exp(-(((x - q.cx) / q.s) ** 2)), 0);
  const mapY = (x, y) => y + B(x) * clamp((y - FB) / (FT - FB));
  const cont = capa(plano(0x9a6a4a)), epi = capa(solido(0xe6ae88)), der = capa(solido(0xf6c9b8)), fat = capa(solido(0xfcecbc));
  const mus = new THREE.Mesh(new THREE.BoxGeometry(X1 - X0, 7, 3), solido(0xcc615c)); mus.position.set(0, FB - 3.5, -1.5); scene.add(mus);
  const fas = new THREE.Mesh(new THREE.BoxGeometry(X1 - X0, 0.1, 3.02), plano(0xfdf3e3)); fas.position.set(0, FB - 0.03, -1.5); scene.add(fas);
  for (let k = 1; k < 18; k++) { const l = new THREE.Mesh(new THREE.BoxGeometry(X1 - X0, 0.04, 0.02), plano(0xa9423f)); l.position.set(0, FB - 0.1 - 0.36 * k, 0.01); scene.add(l); }
  const cel = [];
  for (let j = 0, y = FB + 0.24; y < FT - 0.15; y += 0.31, j++) for (let x = X0 + (j % 2) * 0.18; x < X1; x += 0.36)
    cel.push({ x: x + (rnd() - 0.5) * 0.07, y: y + (rnd() - 0.5) * 0.07, k: 0.9 + rnd() * 0.2 });
  const inst = bolitas(cel.length, 0.165, 0xf6d06a), p = V(0, 0);
  function empuja(q) {
    const dx = p.x - q.cx, dy = p.y - q.y, r = Math.max(1e-4, Math.hypot(dx, dy) / q.R), r3 = r * r * r - 1;
    p.x = q.cx + dx * Math.cbrt(Math.max(0.001, r3 + q.ex ** 3)) / r; p.y = q.y + dy * Math.cbrt(Math.max(0.001, r3 + q.ey ** 3)) / r;
  }
  let clave = "";
  function actualiza() {
    const k0 = b.map((q) => q.A.toFixed(3) + "," + q.ex.toFixed(3)).join("|"); if (k0 === clave) return; clave = k0;
    pon(cont, franja(X0, X1, (x) => Y0 + B(x) + 0.07, (x) => Y0 + B(x))); pon(epi, franja(X0, X1, (x) => Y0 + B(x), (x) => Y0 + B(x) - EPI));
    pon(der, franja(X0, X1, (x) => Y0 + B(x) - EPI, (x) => FT + B(x))); pon(fat, franja(X0, X1, (x) => FT + B(x), () => FB));
    cel.forEach((c, i) => {
      p.set(c.x, c.y, 0.02); for (const q of b) empuja(q);
      const vis = (1 - ss(FT - 0.24, FT - 0.1, p.y)) * ss(FB + 0.05, FB + 0.2, p.y) * c.k; p.y = mapY(p.x, p.y); inst.pon(i, p, vis, vis * 0.45);
    });
    inst.listo();
  }
  return { Y0, FT, FB, b, mapY, actualiza, tope: (x) => Y0 + B(x) };
})();
const disco = new THREE.CircleGeometry(1, 64), mesh = (g, m, z, ro = 0) => { const k = new THREE.Mesh(g, m); k.position.z = z; k.renderOrder = ro; scene.add(k); return k; };
/* quiste: bolsita café con pasta blanca, canal y puntito negro */
const qBolsa = mesh(disco, plano(0xa9744f, { transparent: true }), 0.12, 3), qPasta = mesh(disco, plano(0xfbf6e6, { transparent: true }), 0.14, 4);
for (const [a, c] of [[0.5, 0.54], [0.76, 0.8]]) qPasta.add(new THREE.Mesh(new THREE.RingGeometry(a, c, 64), plano(0xe6dcc0, { transparent: true })));
const canal = mesh(new THREE.PlaneGeometry(1, 1), plano(0x4a3426), 0.1), poro = mesh(disco, plano(0x1d1512), 0.16);
/* lipoma: grasa amarilla en lóbulos, envuelta en una cápsula delgada */
const lCap = mesh(disco, plano(0xc99a3a, { transparent: true }), 0.12, 3), lGrasa = mesh(disco, plano(0xfbe08a, { transparent: true }), 0.14, 4);
for (const [x, y, r] of [[-0.35, 0.3, 0.42], [0.38, 0.28, 0.4], [0, -0.38, 0.45], [-0.45, -0.25, 0.3], [0.48, -0.3, 0.3]]) { const l = new THREE.Mesh(new THREE.RingGeometry(r - 0.035, r, 48), plano(0xe2bd5c, { transparent: true })); l.position.set(x, y, 0.005); lGrasa.add(l); }
const heridas = [XQ, XL].map(() => mesh(disco, plano(0x8e2a2a), 0.05));
const opac = (m, o) => { m.material.opacity = o; m.children.forEach((k) => (k.material.opacity = o)); };

function escena(t) {
  /* 0–4 quiste · 4–8 lipoma · 8–12.5 se retiran completos y la piel se cierra · 13.6–15 todo vuelve al inicio */
  const reinicia = ss(13.6, 14.8, t);
  const rQ = 0.75 * ss(0.4, 3.0, t), rL = 0.85 * ss(4.2, 6.8, t);
  const sale = ss(8.6, 10.2, t), desv = 1 - ss(10.0, 10.8, t), cierra = ss(8.8, 10.6, t);
  const eQ = rQ * (1 - cierra), eL = rL * (1 - cierra);
  const [bq, bl] = P.b;
  bq.A = 0.85 * eQ; bq.s = 0.8 + 0.7 * eQ; bq.ex = Math.max(1, eQ / 0.3); bq.ey = Math.max(1, 0.9 * eQ / 0.3);
  bl.A = 0.6 * eL; bl.s = 0.9 + 0.8 * eL; bl.ex = Math.max(1, eL / 0.3); bl.ey = Math.max(1, 0.85 * eL / 0.3);
  P.actualiza();
  const vis = desv * (1 - reinicia) + reinicia * 0;
  const tq = P.tope(XQ), cq = P.mapY(XQ, 0.5) + 3 * sale, rq = Math.max(1e-4, rQ * (1 - reinicia));
  qBolsa.visible = qPasta.visible = rq > 0.01 && desv > 0.01;
  qBolsa.position.set(XQ, cq, 0.12); qBolsa.scale.set(rq + 0.07, rq * 1.03 + 0.07, 1); opac(qBolsa, desv);
  qPasta.position.set(XQ, cq, 0.14); qPasta.scale.set(rq, rq * 1.03, 1); opac(qPasta, desv);
  const hay = rQ > 0.3 && sale < 0.03;
  canal.visible = poro.visible = hay; canal.position.set(XQ, (tq + cq + rq) / 2, 0.1); canal.scale.set(0.045, Math.max(0.01, tq - cq - rq), 1); poro.position.set(XQ, tq + 0.02, 0.16); poro.scale.set(0.11, 0.06, 1);
  const tl = P.tope(XL), cl = P.mapY(XL, -0.25) + 3.6 * sale, rl = Math.max(1e-4, rL);
  lCap.visible = lGrasa.visible = rl > 0.01 && desv > 0.01;
  lCap.position.set(XL, cl, 0.12); lCap.scale.set(rl * 1.25 + 0.06, rl + 0.06, 1); opac(lCap, desv);
  lGrasa.position.set(XL, cl, 0.14); lGrasa.scale.set(rl * 1.25, rl, 1); opac(lGrasa, desv);
  const abre = ss(8.2, 8.7, t) * (1 - 0.94 * ss(10.6, 11.2, t)) * (1 - reinicia);
  heridas.forEach((h, i) => { const x = i ? XL : XQ; h.visible = abre > 0.001; h.position.set(x, P.tope(x) - 0.45, 0.05); h.scale.set(0.3 * abre, 0.58, 1); });
  tag("piel", V(-3.1, P.Y0 + 0.05, 0.3), ss(0.2, 0.7, t) - ss(3.6, 4.0, t));
  tag("grasa", V(3.3, 0.2, 0.3), ss(0.5, 1.0, t) - ss(3.6, 4.0, t));
  tag("quiste", V(XQ, tq + 0.12, 0.3), ss(2.0, 2.6, t) - ss(8.3, 8.6, t));
  tag("lipoma", V(XL, tl + 0.12, 0.3), ss(5.6, 6.2, t) - ss(8.3, 8.6, t));
  tag("completo", V(0, Math.max(cq + rq, cl + rl) + 0.25, 0.3), ss(9.8, 10.2, t) - ss(10.6, 10.9, t));
}
