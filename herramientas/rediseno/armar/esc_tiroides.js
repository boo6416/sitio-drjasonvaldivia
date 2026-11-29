/* Tiroides: modelo cuello() del reel «cómo se opera la tiroides» (voz-clon/serie/mundos2.js). Cuello de frente; el lado derecho del paciente queda a la izquierda. */
const VISTA = { d: 11.5, dMovil: 12.5, mx: 0, my: 0.4 };
const DUR = 16, ALERTA = -1, QUIETO = 6;
const PASOS = __PASOS__;
const N = (() => {
  const contorno = (geo, color, k = 1.05) => { const m = new THREE.Mesh(geo, plano(color, { side: THREE.BackSide })); m.scale.setScalar(k); return m; };
  function forma(pm) { const pts = [...pm.map(([x, y]) => new THREE.Vector2(x, y)), ...pm.slice().reverse().filter(([x]) => x > 0.001).map(([x, y]) => new THREE.Vector2(-x, y))];
    const s = new THREE.Shape(); s.moveTo(pts[0].x, pts[0].y); s.splineThru(pts.slice(1)); s.closePath(); return s; }
  const extruye = (s, fondo, bisel) => new THREE.ExtrudeGeometry(s, { depth: fondo, bevelEnabled: true, bevelSize: bisel, bevelThickness: bisel, bevelSegments: 3, curveSegments: 28 });
  const G = new THREE.Group(); scene.add(G);
  const mat = new THREE.MeshStandardMaterial({ color: 0xf0c4a1, roughness: 0.6, transparent: true }), borde = plano(0x9a6a4a, { transparent: true });
  const cuerpoS = forma([[0, 3.2], [2.1, 3.0], [2.3, 1.6], [2.45, 0.3], [2.85, -0.45], [3.7, -1.1], [5.3, -1.75], [7.0, -2.4], [7.8, -6], [7.8, -11], [0, -11]]);
  const cuerpo = new THREE.Mesh(extruye(cuerpoS, 0.3, 0.1), mat); cuerpo.position.z = 0.9; cuerpo.renderOrder = 6; G.add(cuerpo);
  const cuerpoB = new THREE.Mesh(extruye(cuerpoS, 0.05, 0.16), plano(0x9a6a4a)); cuerpoB.position.z = -2.4; G.add(cuerpoB);
  const fondo = new THREE.Mesh(extruye(cuerpoS, 0.05, 0.02), plano(0xf6dccd)); fondo.position.z = -2.0; G.add(fondo);
  const HS = 1.45, Hd = new THREE.Group(); Hd.scale.setScalar(HS); Hd.position.set(0, 2.05 - 3.42 * HS, -0.45); G.add(Hd);
  const cabS = forma([[0, 9.4], [1.5, 9.1], [2.25, 7.8], [2.3, 6.3], [2.05, 5.0], [1.45, 4.0], [0.6, 3.5], [0, 3.42]]);
  const cab = new THREE.Mesh(extruye(cabS, 0.4, 0.14), mat); cab.position.z = 1.15; cab.renderOrder = 7; Hd.add(cab);
  const cabB = new THREE.Mesh(extruye(cabS, 0.05, 0.2), borde); cabB.position.z = 1.0; Hd.add(cabB);
  const sombra = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 0.08), plano(0xc6957a, { transparent: true })); sombra.visible = false;
  const boca = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.07), plano(0xa8604f, { transparent: true })); boca.position.set(0, 4.75, 1.72); Hd.add(boca);
  const cara = [boca.material];
  const YP = -1.15, plS = []; for (let i = 0; i <= 20; i++) { const x = lerp(-1.25, 1.25, i / 20); plS.push(V(x, YP + 0.12 * (x / 1.25) ** 2, 1.42)); }
  const pliegue = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(plS), 40, 0.025, 6), plano(0xc99a7a, { transparent: true })); G.add(pliegue);
  const Gi = new THREE.Group(); G.add(Gi);
  const tb = (...a) => { const o = tubo(...a); scene.remove(o.a, o.b); Gi.add(o.a, o.b); return o; };
  const traq = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.55, 7, 28), solido(0xbfe3f2)); traq.position.set(0, -1.0, -0.1); Gi.add(traq);
  Gi.add(contorno(new THREE.CylinderGeometry(0.55, 0.55, 7, 28), 0x3a6a80, 1.0).translateY(-1.0).translateZ(-0.2));
  const anM = solido(0x9fcfe3); for (let y = 2.0; y > -4.4; y -= 0.36) { const a = new THREE.Mesh(new THREE.TorusGeometry(0.56, 0.06, 8, 32), anM); a.rotation.x = Math.PI / 2; a.position.set(0, y, -0.1); Gi.add(a); }
  const larS = new THREE.Shape(); larS.moveTo(-1.0, 0.55); larS.lineTo(-0.2, 0.62); larS.lineTo(0, 0.38); larS.lineTo(0.2, 0.62); larS.lineTo(1.0, 0.55); larS.quadraticCurveTo(0.9, -0.3, 0.55, -0.65); larS.lineTo(-0.55, -0.65); larS.quadraticCurveTo(-0.9, -0.3, -1.0, 0.55);
  const lar = new THREE.Mesh(extruye(larS, 0.35, 0.08), solido(0xd7ecf3)); lar.position.set(0, 2.15, 0.15); Gi.add(lar);
  const larB = new THREE.Mesh(extruye(larS, 0.05, 0.14), plano(0x3a6a80)); larB.position.set(0, 2.15, 0.05); Gi.add(larB);
  const cric = new THREE.Mesh(new THREE.TorusGeometry(0.62, 0.11, 10, 32), solido(0xd7ecf3)); cric.rotation.x = Math.PI / 2; cric.position.set(0, 1.4, -0.05); Gi.add(cric);
  const carM = solido(0xc8423c);
  for (const k of [-1, 1]) tb(curva([[k * 1.25, -4.5, -0.55], [k * 1.3, 0, -0.55], [k * 1.35, 3.5, -0.6]]), 0.14, 0, { mat: carM, colorBorde: 0x6a1d1a, borde: 0.03, seg: 30 });
  const nervios = [-1, 1].map((k) => tb(curva([[k * 0.62, -4.5, 0.15], [k * 0.66, -1, 0.2], [k * 0.62, 1.5, 0.22], [k * 0.45, 2.3, 0.2]]), 0.055, 0, { mat: solido(0xf2d24b, { emissive: 0x6b5a00, emissiveIntensity: 0.25 }), colorBorde: 0x7a6410, borde: 0.02, seg: 40 }));
  const T = new THREE.Group(); T.position.set(0, 0.75, 0); Gi.add(T);
  const esf = new THREE.SphereGeometry(1, 36, 26);
  const lob = [-1, 1].map((k) => { const g = new THREE.Group(); g.position.set(k * 0.98, 0.1, 0.55); g.rotation.z = -k * 0.16; T.add(g);
    const m = new THREE.Mesh(esf, solido(0xb5473f, { roughness: 0.45 })); m.scale.set(0.56, 1.18, 0.42); const b = new THREE.Mesh(esf, plano(0x6a2a26, { side: THREE.BackSide })); b.scale.set(0.6, 1.22, 0.44); g.add(b, m); g.userData.m = m; return g; });
  const tirM = solido(0xb5473f, { roughness: 0.45 });
  const istmo = new THREE.Mesh(new THREE.CapsuleGeometry(0.3, 1.0, 8, 20), tirM); istmo.rotation.z = Math.PI / 2; istmo.position.set(0, -0.35, 0.78); istmo.scale.z = 0.7; T.add(istmo);
  const istmoB = new THREE.Mesh(new THREE.CapsuleGeometry(0.34, 1.0, 8, 20), plano(0x6a2a26, { side: THREE.BackSide })); istmoB.rotation.z = Math.PI / 2; istmoB.position.copy(istmo.position); istmoB.scale.z = 0.7; T.add(istmoB);
  const para = [[-1.48, 1.35], [1.48, 1.35], [-1.42, -0.15], [1.42, -0.15]].map(([x, y]) => { const m = new THREE.Mesh(new THREE.SphereGeometry(0.15, 16, 12), solido(0xe0a83c, { emissive: 0x5a3a00, emissiveIntensity: 0.2 })); m.scale.set(1, 1.3, 0.8); m.position.set(x, y + 0.75, 0.25); m.material.depthTest = false; m.renderOrder = 9; Gi.add(m); return m; });
  const hueso = solido(0xf1e6cf);
  for (const k of [-1, 1]) tb(curva([[k * 0.55, -2.15, 0.7], [k * 1.8, -2.4, 0.75], [k * 3.2, -2.15, 0.7], [k * 4.6, -2.35, 0.6]]), 0.24, 0, { mat: hueso, colorBorde: 0x8a7a5a, borde: 0.03, seg: 30 });
  const est = new THREE.Mesh(extruye(forma([[0, -2.15], [0.6, -2.2], [0.75, -2.75], [0.55, -4.35], [0, -4.45]]), 0.25, 0.06), hueso); est.position.z = 0.6; G.add(est);
  const piel = (k) => { const op = lerp(0.08, 1, k); mat.opacity = op; mat.depthWrite = op > 0.97; borde.opacity = op; sombra.material.opacity = op; cara.forEach((m) => (m.opacity = op)); pliegue.material.opacity = 0.25 + 0.75 * op; };
  return { piel, lob, istmo, istmoB, para, nervios, pliegue, YP };
})();
const YP = N.YP, LOB0 = N.lob.map((g) => g.position.clone());
/* incisión en el pliegue y cicatriz fina */
const pts = []; for (let i = 0; i <= 20; i++) { const x = lerp(-1.25, 1.25, i / 20); pts.push(V(x, YP + 0.12 * (x / 1.25) ** 2, 1.46)); }
const CV = new THREE.CatmullRomCurve3(pts), SEG = 60, RAD = 6;
const incGeo = new THREE.TubeGeometry(CV, SEG, 0.04, RAD, false), incM = plano(0xb3262d, { transparent: true }), inc = new THREE.Mesh(incGeo, incM); inc.renderOrder = 8; scene.add(inc);
const cicM = plano(0xe8a3a0, { transparent: true }), cic = new THREE.Mesh(new THREE.TubeGeometry(CV, 40, 0.032, 6, false), cicM); cic.renderOrder = 8; scene.add(cic);
/* halos verdes: «se cuidan» */
const verde = 0x37c46e;
const halosN = [-1, 1].map((k) => { const h = tubo(curva([[k * 0.62, -4.5, 0.15], [k * 0.66, -1, 0.2], [k * 0.62, 1.5, 0.22], [k * 0.45, 2.3, 0.2]]), 0.16, 0, { mat: vidrio(verde, 0), colorBorde: verde, borde: 0.01, seg: 40 }); h.b.visible = false; h.a.renderOrder = 9; return h; });
const halosP = N.para.map((m) => { const r = new THREE.Mesh(new THREE.RingGeometry(0.28, 0.36, 32), plano(verde, { transparent: true, opacity: 0, depthTest: false, depthWrite: false })); r.renderOrder = 10; r.position.copy(m.position); r.position.z += 0.5; scene.add(r); return r; });

function escena(t) {
  /* 0–4 la tiroides · 4–8 nervios y glándulas del calcio · 8–12 herida y se retira un lóbulo · 12–16 piel cerrada, cicatriz fina; la glándula vuelve con la piel opaca */
  const ver = ss(0.6, 1.6, t) * (1 - ss(12.0, 12.8, t));
  N.piel(1 - ver);
  const dr = ss(8.1, 9.0, t);
  incGeo.setDrawRange(0, Math.floor(dr * SEG) * RAD * 6); incM.opacity = dr > 0 ? 1 - ss(11.9, 12.5, t) : 0; inc.visible = incM.opacity > 0.01;
  const cv = ss(12.6, 13.2, t) * (1 - ss(15.3, 15.9, t)); cic.visible = cv > 0.01; cicM.opacity = cv;
  const sale = ss(9.2, 10.4, t) * (1 - ss(13.4, 14.2, t)); /* regresa mientras la piel está opaca */
  N.lob.forEach((g, k) => { const s = k === 0 ? sale : 0; g.scale.setScalar(Math.max(1e-4, 1 - s)); g.position.set(LOB0[k].x * (1 + 0.4 * s), LOB0[k].y + 1.6 * s, LOB0[k].z + 1.4 * s); g.visible = s < 0.995;
    g.userData.m.material.emissive.setHex(0xff6a3a).multiplyScalar(k === 0 ? tramo(t, 8.6, 9.6, 0.2) * (0.5 + 0.2 * Math.sin(t * 14)) : 0); });
  const sy = Math.max(1e-4, 1 - 0.5 * sale), px = 0.4 * sale;
  for (const m of [N.istmo, N.istmoB]) { m.scale.y = sy; m.position.x = px; }
  const gn = tramo(t, 4.2, 6.4, 0.3) * (0.7 + 0.3 * Math.sin(t * 9));
  N.nervios.forEach((n) => { n.mat.emissive.setHex(0xffe14a); n.mat.emissiveIntensity = 0.25 + 1.3 * gn; });
  const gp = tramo(t, 6.0, 7.9, 0.3) * (0.7 + 0.3 * Math.sin(t * 9));
  N.para.forEach((m) => { m.material.emissive.setHex(0xffb020); m.material.emissiveIntensity = 0.2 + 1.8 * gp; m.scale.set(1 + 0.35 * gp, 1.3 * (1 + 0.35 * gp), 0.8); });
  const cu = tramo(t, 9.6, 11.8, 0.4);
  halosN.forEach((h) => { h.a.visible = cu > 0.01; h.mat.opacity = 0.35 * cu * (0.8 + 0.2 * Math.sin(t * 5)); });
  halosP.forEach((r, i) => { const f = ((t * 0.9 + i * 0.25) % 1 + 1) % 1; r.material.opacity = 0.9 * cu; r.scale.setScalar((1 + 0.25 * f) * (0.4 + 0.6 * clamp(cu * 3))); });
  tag("tiroides", V(-1.0, 2.2, 1.2), ss(1.6, 2.2, t) - ss(4.0, 4.4, t));
  tag("nervios", V(-0.66, -1.4, 0.4), ss(4.3, 4.8, t) - ss(7.6, 8.0, t));
  tag("calcio", V(1.5, 2.35, 0.6), ss(6.1, 6.6, t) - ss(7.8, 8.1, t));
  tag("herida", V(0, YP + 0.45, 1.46), ss(8.3, 8.8, t) - ss(9.8, 10.2, t));
  tag("cuidan", V(1.55, -0.6, 0.6), ss(10.0, 10.5, t) - ss(11.6, 12.0, t));
  tag("cicatriz", V(0, YP + 0.25, 1.5), ss(13.0, 13.5, t) - ss(15.2, 15.6, t));
}
