/* Apéndice: modelo torso() y apéndice de vidrio del reel «qué pasa por dentro en una apendicitis» (voz-clon/reel-apendice, serie/mundos.js).
 * El lado derecho del paciente queda a la IZQUIERDA de la pantalla. */
const VISTA = { d: 12.5, dMovil: 14, mx: 0, my: -0.3 };
const DUR = 16, ALERTA = -1, QUIETO = 7.6;
const PASOS = __PASOS__;
const TR = (() => {
  const CUERPO = [[0.0, 4.6], [1.8, 4.6], [3.25, 4.5], [3.05, 2.4], [3.3, 0.6], [3.75, -1.2], [3.85, -3.2], [3.6, -5.6], [3.35, -7.6], [1.9, -7.7], [0.0, -7.7]];
  const pts = [...CUERPO.map(([x, y]) => new THREE.Vector2(x, y)), ...CUERPO.slice().reverse().filter(([x]) => x > 0.001).map(([x, y]) => new THREE.Vector2(-x, y))];
  const s = new THREE.Shape(); s.moveTo(pts[0].x, pts[0].y); s.splineThru(pts.slice(1)); s.closePath();
  const ex = (fondo, bisel) => new THREE.ExtrudeGeometry(s, { depth: fondo, bevelEnabled: true, bevelSize: bisel, bevelThickness: bisel, bevelSegments: 3, curveSegments: 24 });
  const pielMat = new THREE.MeshStandardMaterial({ color: 0xf0c4a1, roughness: 0.6, transparent: true }), pielM = new THREE.Mesh(ex(0.22, 0.08), pielMat); pielM.position.z = 0.9; pielM.renderOrder = 6; scene.add(pielM);
  const borde = new THREE.Mesh(ex(0.1, 0.16), plano(0x9a6a4a)); borde.position.z = -2.2; scene.add(borde);
  const fondo = new THREE.Mesh(ex(0.05, 0.02), plano(0xf9e3d6)); fondo.position.z = -1.7; scene.add(fondo);
  const linMat = plano(0xb98562, { transparent: true }), ombligo = new THREE.Mesh(new THREE.SphereGeometry(0.16, 20, 14), plano(0xa8704c, { transparent: true })); ombligo.scale.set(1, 1.5, 0.4); ombligo.position.set(0, 1.5, 1.22); ombligo.renderOrder = 7; scene.add(ombligo);
  for (const k of [1, -1]) { const p = new THREE.Mesh(new THREE.BoxGeometry(3.9, 0.07, 0.04), linMat); p.position.set(k * 1.95, -2.35, 1.24); p.rotation.z = k * 0.78; p.renderOrder = 7; scene.add(p); }
  { const p = new THREE.Mesh(new THREE.BoxGeometry(0.05, 3.5, 0.04), linMat); p.position.set(0, -5.8, 1.24); p.renderOrder = 7; scene.add(p); }
  const cDel = curva([[2.0, 2.45, -0.95], [0.6, 2.2, -0.62], [-0.9, 2.05, -0.6], [-1.5, 1.45, -0.6], [-0.3, 1.1, -0.6], [1.2, 1.3, -0.6], [1.5, 0.65, -0.6], [0.2, 0.3, -0.6], [-1.25, 0.5, -0.6], [-1.15, -0.3, -0.6], [0.2, -0.55, -0.6], [1.35, -0.35, -0.6], [1.4, -1.15, -0.6], [0.3, -1.45, -0.6], [-0.65, -1.3, -0.68], [-1.35, -0.9, -0.8], [-2.05, -0.38, -0.45]]);
  scene.add(new THREE.Mesh(new THREE.TubeGeometry(cDel, 280, 0.26, 14, false), solido(0xf3c6c2)));
  const CP = [[-2.3, -0.35, -0.2], [-2.4, 0.9, -0.2], [-2.4, 2.3, -0.25], [-2.0, 3.25, -0.3], [-0.9, 3.0, -0.3], [0.2, 2.75, -0.3], [1.3, 3.05, -0.3], [2.15, 3.4, -0.3], [2.45, 2.4, -0.25], [2.4, 0.9, -0.2], [2.35, -0.6, -0.2], [1.7, -1.6, -0.25], [0.7, -1.9, -0.3], [0.3, -2.7, -0.35], [0.0, -3.4, -0.4]];
  const cCol = curva(CP), colMat = solido(0xd98a86); scene.add(new THREE.Mesh(new THREE.TubeGeometry(cCol, 240, 0.52, 22, false), colMat));
  const ciego = new THREE.Mesh(new THREE.SphereGeometry(0.535, 28, 20), colMat); ciego.position.set(CP[0][0], CP[0][1], CP[0][2]); scene.add(ciego);
  const surco = plano(0xb8645f, { transparent: true, opacity: 0.55 });
  for (let i = 2; i < 46; i++) { const u = i / 48, p = cCol.getPoint(u), tg = cCol.getTangent(u), a = new THREE.Mesh(new THREE.TorusGeometry(0.535, 0.025, 8, 28), surco); a.position.copy(p); a.lookAt(p.clone().add(tg)); scene.add(a); }
  const piel = (k) => { const op = lerp(0.07, 1, k); pielMat.opacity = op; pielMat.depthWrite = op > 0.97; ombligo.material.opacity = 0.3 + 0.7 * op; linMat.opacity = 0.25 + 0.75 * op; };
  colMat.emissive.setHex(0xff9a8a);
  return { piel, colMat };
})();

/* apéndice de vidrio, para ver lo que queda atrapado dentro; todo lo suyo va en un grupo que sale por la incisión del ombligo */
const BASE = V(-2.12, -0.72, 0), MED = V(-1.8, -1.5, 0.1), PUNTA = V(-1.3, -2.1, 0.1);
const eje = new THREE.CatmullRomCurve3([BASE, MED, PUNTA]), camino = new THREE.CatmullRomCurve3([V(-2.3, -0.2, 0.1), BASE, V(-1.98, -1.1, 0.06), MED, PUNTA]);
const APG = new THREE.Group(); scene.add(APG);
const apMat = vidrio(0xf2b4ac, 0.42), apBM = plano(0x9c4b4b, { side: THREE.BackSide, transparent: true, opacity: 0.7, depthWrite: false });
const ap = new THREE.Mesh(new THREE.BufferGeometry(), apMat), apB = new THREE.Mesh(new THREE.BufferGeometry(), apBM);
const pun = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 18), apMat), punB = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 18), apBM);
apB.renderOrder = punB.renderOrder = 3; ap.renderOrder = pun.renderOrder = 4; APG.add(apB, punB, ap, pun);
pun.position.copy(PUNTA); punB.position.copy(PUNTA);
let rAnt = -1;
function grosor(r) {
  if (Math.abs(r - rAnt) < 0.003) return; rAnt = r;
  ap.geometry.dispose(); apB.geometry.dispose(); ap.geometry = new THREE.TubeGeometry(eje, 40, r, 22, false); apB.geometry = new THREE.TubeGeometry(eje, 40, r + 0.03, 22, false);
  pun.scale.setScalar(r); punB.scale.setScalar(r + 0.03);
}
/* el tapón: un pedacito de excremento endurecido */
const tapon = (() => {
  const g = new THREE.IcosahedronGeometry(0.14, 1), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const k = 1 + 0.12 * Math.sin(p.getX(i) * 40 + p.getY(i) * 33 + p.getZ(i) * 27); p.setXYZ(i, p.getX(i) * k, p.getY(i) * k, p.getZ(i) * k); }
  g.computeVertexNormals();
  const grp = new THREE.Group(), m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: 0x8a5a2e, roughness: 0.8, flatShading: true })), o = new THREE.Mesh(g, plano(0x3a2412, { side: THREE.BackSide }));
  m.renderOrder = 6; o.scale.setScalar(1.07); o.renderOrder = 5; grp.add(o, m); APG.add(grp); return grp;
})();
/* bacterias: se duplican una y otra vez cuando la entrada se tapa */
const rnd = azar(23), NB = 48;
const bact = Array.from({ length: NB }, (_, j) => ({ u: 0.3 + rnd() * 0.68, a: rnd() * 6.28, rr: Math.sqrt(rnd()), nace: j < 4 ? -1 : Math.log2(j / 4 + 1) * 0.55, fase: rnd() * 6.28 }));
const B = bolitas(NB, 0.06, 0x7cc242, { emissive: 0x1d4a00, emissiveIntensity: 0.5 }); scene.remove(B.m); APG.add(B.m); B.m.renderOrder = 5;
/* incisiones de la laparoscopia: ombligo, abajo al centro y abajo del lado izquierdo del paciente */
const PUERTOS = [V(0, 1.12, 1.25), V(0, -3.55, 1.25), V(1.95, -2.15, 1.25)];
const puertos = PUERTOS.map((p) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.34, 0.08), plano(0x6b3b2b, { transparent: true, depthTest: false })); m.position.copy(p); m.renderOrder = 11; scene.add(m); return m; });
/* el dolor: nace alrededor del ombligo y baja a la derecha del paciente */
const DA = V(0, 1.35, 1.3), DB = V(-2.0, -0.3, 1.3), pDolor = dolor();
const rastro = Array.from({ length: 9 }, (_, i) => { const m = new THREE.Mesh(new THREE.CircleGeometry(0.07, 16), plano(0xe5484d, { transparent: true, depthTest: false })); m.renderOrder = 9; m.position.copy(DA).lerp(DB, (i + 1) / 10); scene.add(m); return m; });
const c1 = new THREE.Color(), c2 = new THREE.Color(), p = V(0, 0), tg = V(0, 0), n1 = V(0, 0), pd = V(0, 0);

function escena(t) {
  /* 0–3.4 el apéndice · 3.4–8 se tapa y se inflama · 8–12 el dolor · 12–15 se retira por laparoscopia · 15.2–16 todo vuelve al inicio con la piel cerrada */
  const vuelve = ss(15.6, 15.8, t), ini = 1 - vuelve;
  const cubre = Math.max(1 - ss(0.2, 1.0, t), ss(15.0, 15.55, t));
  const fuera = ss(8.0, 8.8, t) * (1 - ss(11.6, 12.3, t)), lapa = ss(12.0, 12.6, t) * (1 - ss(15.0, 15.4, t));
  TR.piel(Math.max(cubre, 0.73 * fuera, 0.3 * lapa));
  TR.colMat.emissiveIntensity = 0.4 * tramo(t, 0.8, 2.8, 0.5);

  const infl = ss(5.0, 7.8, t) * ini, sale = ss(13.0, 14.6, t) * ini;
  grosor((0.125 + 0.2 * infl) * (1 + (infl > 0.6 && sale < 0.05 ? 0.03 * Math.sin(t * 10) : 0)));
  APG.position.set(1.8 * sale, 2.6 * sale, 1.2 * sale); APG.visible = sale < 0.985;
  apMat.color.set(0xf2b4ac).lerp(c1.set(0xdd4f45), infl * 0.9); const desv = 1 - ss(0.55, 1, sale); apMat.opacity = (0.42 + 0.14 * infl) * desv;
  apBM.color.set(0x9c4b4b).lerp(c2.set(0x7a1d1d), infl); apBM.opacity = 0.7 * desv;

  const llega = ss(3.6, 4.7, t);
  camino.getPoint(lerp(0.02, 0.45, llega), tapon.position); tapon.position.z += 0.05;
  tapon.rotation.set(t * 1.5 * (1 - llega), t * (1 - llega), 0); tapon.scale.setScalar(Math.max(1e-4, ss(3.4, 3.8, t) * ini * (1 - sale)));

  const r = 0.125 + 0.2 * infl, apaga = (1 - ss(13.0, 13.8, t)) * ini;
  bact.forEach((b, j) => {
    const edad = t - 4.8 - Math.max(0, b.nace), u = clamp(b.u, 0, 0.999);
    eje.getPoint(u, p); eje.getTangent(u, tg); n1.set(-tg.y, tg.x, 0).normalize();
    const rad = r * 0.72 * b.rr; p.addScaledVector(n1, Math.cos(b.a) * rad); p.z += Math.sin(b.a) * rad;
    p.x += 0.012 * Math.sin(t * 9 + b.fase); p.y += 0.012 * Math.cos(t * 8 + b.fase);
    B.pon(j, p, (edad > 0 ? Math.min(1, edad / 0.3) : 0) * apaga);
  });
  B.listo();

  const viaje = ss(9.2, 10.8, t), vDolor = ss(8.2, 8.6, t) * (1 - ss(11.6, 12.0, t));
  pd.copy(DA).lerp(DB, viaje); pDolor.pon(pd, vDolor, t);
  rastro.forEach((m, i) => { m.material.opacity = vDolor * ss((i + 0.5) / 10, (i + 1.5) / 10, viaje) * 0.75; });
  puertos.forEach((m, i) => { m.material.opacity = ss(12.2 + 0.2 * i, 12.6 + 0.2 * i, t) * (1 - ss(15.0, 15.4, t)); });

  tag("colon", V(-2.4, 1.4, 0.4), ss(0.8, 1.2, t) - ss(3.0, 3.4, t));
  tag("apendice", V(-1.25, -2.3, 0.3), ss(1.4, 1.8, t) - ss(4.1, 4.4, t));
  tag("tapon", V(tapon.position.x, tapon.position.y + 0.15, 0.3), ss(4.5, 4.8, t) - ss(6.0, 6.3, t));
  tag("inflamado", V(-1.25, -2.4, 0.3), ss(7.0, 7.4, t) - ss(9.3, 9.6, t));
  tag("dolor", V(pd.x, pd.y + 0.35, 1.3), ss(8.5, 8.9, t) - ss(11.4, 11.8, t));
  tag("lapa", V(1.95, -1.95, 1.3), ss(12.5, 12.9, t) - ss(14.4, 14.8, t));
  tag("retira", V(MED.x + APG.position.x, MED.y + APG.position.y + 0.5, 0.6), ss(13.4, 13.8, t) - ss(14.6, 14.9, t));
}
