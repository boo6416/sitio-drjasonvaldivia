/* Hernia: modelo pared() de los reels «hernia umbilical» y «malla». Corte de la pared del abdomen visto de lado. */
const VISTA = { d: 11.5, dMovil: 12.5, mx: 0, my: -0.45 };
const DUR = 16, ALERTA = -1, QUIETO = 8.2;
const PASOS = __PASOS__;
const P = (() => {
  const Y0 = 2.0, X0 = -9, X1 = 9, rnd = azar(7);
  const e = { hueco: 0, saco: 0, sacoR: 1.05, cx: 0, bulto: 0.75 };
  const S = (x) => e.saco * e.bulto * Math.exp(-(((x - e.cx) / (0.9 + 0.5 * e.saco)) ** 2));
  const cont = capa(plano(0x9a6a4a)), pielM = capa(solido(0xeab592)), fat = capa(solido(0xfbe3a0));
  const mA = capa(solido(0xcc615c)), mB = capa(solido(0xcc615c)), fA = capa(plano(0xfdf3e3)), fB = capa(plano(0xfdf3e3)), pA = capa(plano(0xd98a94)), pB = capa(plano(0xd98a94));
  const fondo = new THREE.Mesh(new THREE.BoxGeometry(X1 - X0, 16, 0.1), plano(0xc98f8a)); fondo.position.set(0, -6, -3.1); scene.add(fondo);
  const asas = [];
  for (let j = 0, y = Y0 - 2.85; y > -9; y -= 1.02, j++) for (let x = X0 + (j % 2) * 0.6; x < X1 + 1; x += 1.2) asas.push(V(x + (rnd() - 0.5) * 0.15, y + (rnd() - 0.5) * 0.12, -1.2));
  const instA = bolitas(asas.length, 0.6, 0xeba9a1); asas.forEach((p, i) => instA.pon(i, p, 1)); instA.listo();
  const instO = bolitas(asas.length, 0.6, 0x9c5a5a, { side: THREE.BackSide }); asas.forEach((p, i) => instO.pon(i, p, 1.07)); instO.listo();
  const disco = new THREE.CircleGeometry(1, 64);
  const sB = new THREE.Mesh(disco, plano(0xc9707c)), sF = new THREE.Mesh(disco, plano(0xf9dfd9)), cB = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), plano(0xc9707c)), cF = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), plano(0xf9dfd9));
  scene.add(sB, sF, cB, cF);
  const yM = () => Y0 - 1.4, yP = () => Y0 - 2.2;
  let clave = "", ult = { cy: 0, rx: 0, ry: 0 };
  function actualiza() {
    const k0 = e.hueco.toFixed(3) + "|" + e.saco.toFixed(3); if (k0 === clave) return ult; clave = k0;
    const h = e.hueco / 2, a = e.cx - h, c = e.cx + h, top = (x) => Y0 + S(x);
    pon(cont, franja(X0, X1, (x) => top(x) + 0.07, top)); pon(pielM, franja(X0, X1, top, (x) => top(x) - 0.3)); pon(fat, franja(X0, X1, (x) => top(x) - 0.3, yM));
    pon(mA, franja(X0, a, yM, (x) => yM(x) - 0.7, 70)); pon(mB, franja(c, X1, yM, (x) => yM(x) - 0.7, 70));
    pon(fA, franja(X0, a, (x) => yM(x) + 0.05, (x) => yM(x) - 0.05, 70)); pon(fB, franja(c, X1, (x) => yM(x) + 0.05, (x) => yM(x) - 0.05, 70));
    const g = e.saco > 0.02 ? h * 0.8 : 0;
    pon(pA, franja(X0, e.cx - g, (x) => yM(x) - 0.7, yP, 70)); pon(pB, franja(e.cx + g, X1, (x) => yM(x) - 0.7, yP, 70));
    const k = e.saco, rx = Math.max(1e-4, e.sacoR * k), ry = Math.max(1e-4, (0.5 + 0.35 * k) * k), cy = yM(e.cx) + ry * 0.75;
    sB.position.set(e.cx, cy, 0.05); sB.scale.set(rx + 0.06, ry + 0.06, 1); sF.position.set(e.cx, cy, 0.07); sF.scale.set(rx, ry, 1);
    const alto = cy - yP(e.cx) + 0.1, an = Math.max(1e-4, e.hueco * 0.8 * Math.min(1, k * 4));
    cB.position.set(e.cx, cy - alto / 2, 0.05); cB.scale.set(an + 0.12, alto, 1); cF.position.set(e.cx, cy - alto / 2 - 0.05, 0.07); cF.scale.set(an, alto + 0.1, 1);
    sB.visible = sF.visible = cB.visible = cF.visible = k > 0.12;
    return (ult = { cy, rx, ry });
  }
  return { e, Y0, yM, yP, tope: (x) => Y0 + S(x), actualiza };
})(), e = P.e;
/* asa de intestino que sube al saco */
const asa = tubo(curva([[-1, -1], [0, 0], [1, -1]]), 0.26, 0xeba9a1, { colorBorde: 0x8a4a4a, seg: 60 }); asa.a.position.z = asa.b.position.z = 0.3;
/* malla: hilos azules bajo el músculo */
const N = 18, hilos = Array.from({ length: N }, (_, i) => { const g = new THREE.Group(); g.add(new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.13, 0.05), plano(0x1d4f9c)), new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.07, 0.06), plano(0xdff0ff))); g.x0 = -2.7 + 0.15 + i * 0.3; scene.add(g); return g; });
const flechas = Array.from({ length: 5 }, () => { const f = new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.6, 16), plano(0xffffff, { transparent: true })); scene.add(f); return f; });
const ombligo = new THREE.Mesh(new THREE.CircleGeometry(1, 32), plano(0x8a5a3c)); scene.add(ombligo);
let asaClave = "";

function escena(t) {
  /* 0–3.4 pared normal · 3.4–7.2 presión, se abre y sale · 7.2–10.6 sale al pujar, se mete al acostarse · 10.6–15.4 reparación con malla */
  const abre = ss(3.8, 5.0, t), repara = ss(10.8, 12.0, t), malla = ss(11.6, 13.4, t);
  const vaiven = tramo(t, 7.4, 10.4, 0.5) * (0.5 + 0.5 * Math.sin((t - 7.4) * 2.1 - Math.PI / 2));
  e.hueco = 0.85 * abre * (1 - 0.82 * malla);
  e.saco = ss(4.6, 6.4, t) * (1 - 0.75 * vaiven) * (1 - repara);
  const s = P.actualiza(), k = Math.min(1, e.saco), yb = P.yP() - 0.7;
  const kA = e.hueco.toFixed(3) + "|" + k.toFixed(3);
  if (kA !== asaClave) { asaClave = kA;
    asa.pon(curva([[-1.5, yb - 0.3, 0], [-e.hueco * 0.22, yb + 0.5, 0], [-s.rx * 0.5 * k, lerp(yb, s.cy + s.ry * 0.25, k), 0], [0, lerp(yb + 0.2, s.cy + s.ry * 0.62, k), 0], [s.rx * 0.5 * k, lerp(yb, s.cy + s.ry * 0.25, k), 0], [e.hueco * 0.22, yb + 0.5, 0], [1.5, yb - 0.3, 0]]), 0.2 + 0.05 * k); }
  asa.a.visible = asa.b.visible = e.hueco > 0.3 && e.saco > 0.05;
  ombligo.position.set(0, P.tope(0) + 0.02, 0.1); ombligo.scale.set(0.16 + 0.1 * k, 0.07, 1);
  const pres = tramo(t, 3.2, 6.2, 0.4) + tramo(t, 7.4, 10.2, 0.4) * vaiven;
  flechas.forEach((f, i) => { const u = (((t * 0.8 + i * 0.2) % 1) + 1) % 1; f.position.set(-2.4 + i * 1.2, -2.6 + u * 1.9, 0.5); f.material.opacity = Math.min(1, pres) * Math.sin(u * Math.PI); });
  const fuera = 1 - ss(15.2, 15.9, t);
  hilos.forEach((g, i) => { const q = ss(i / N * 0.6, i / N * 0.6 + 0.4, malla * fuera); g.visible = q > 0.01; g.scale.setScalar(Math.max(1e-4, q)); g.position.set(g.x0, P.yM() - 0.8, 0.35); });
  tag("piel", V(-2.3, 1.25, 0.3), (ss(0.3, 0.9, t) - ss(3.2, 3.6, t)));
  tag("musculo", V(2.2, P.yM() - 0.1, 0.3), (ss(0.8, 1.4, t) - ss(3.2, 3.6, t)));
  tag("debil", V(0, P.yM() - 0.1, 0.3), (ss(1.6, 2.2, t) - ss(4.4, 4.8, t)));
  tag("intestino", V(2.6, -1.9, 0.6), (ss(1.2, 1.8, t) - ss(3.2, 3.6, t)));
  tag("hernia", V(0, s.cy + s.ry + 0.35, 0.5), (ss(5.6, 6.2, t) - ss(10.4, 10.8, t)));
  tag("malla", V(1.8, P.yM() - 0.85, 0.5), ss(12.6, 13.2, t) * fuera);
}
