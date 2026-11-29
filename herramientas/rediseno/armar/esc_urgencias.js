/* Urgencias: modelo digestivo() del reel «dolor de abdomen: cuándo no esperar» (voz-clon/reel-dolor-urgencias, serie/digestivo.js), sin cabeza ni brazos.
 * Se marcan, una por una, cuatro causas que pueden necesitar cirugía en horas. El lado derecho del paciente queda a la IZQUIERDA. */
const VISTA = { d: 15.5, dMovil: 17, mx: 0, my: -1.25 };
const DUR = 16.5, ALERTA = -1, QUIETO = 2.6;
const PASOS = __PASOS__;
const D = (() => {
  function forma(mitad) { const pts = [...mitad.map(([x, y]) => new THREE.Vector2(x, y)), ...mitad.slice().reverse().filter(([x]) => x > 0.001).map(([x, y]) => new THREE.Vector2(-x, y))];
    const s = new THREE.Shape(); s.moveTo(pts[0].x, pts[0].y); s.splineThru(pts.slice(1)); s.closePath(); return s; }
  const extruye = (s, fondo, bisel) => new THREE.ExtrudeGeometry(s, { depth: fondo, bevelEnabled: true, bevelSize: bisel, bevelThickness: bisel, bevelSegments: 3, curveSegments: 28 });
  const mat = new THREE.MeshStandardMaterial({ color: 0xf0c4a1, roughness: 0.6, transparent: true });
  const torsoS = forma([[0, 7.75], [0.85, 7.7], [0.95, 7.0], [2.4, 6.6], [3.4, 6.0], [3.35, 3.6], [3.0, 1.0], [3.05, -1.4], [3.45, -4.0], [3.55, -6.2], [3.2, -8.2], [0, -8.2]]);
  const torso = new THREE.Mesh(extruye(torsoS, 0.3, 0.12), mat); torso.position.z = 1.3; torso.renderOrder = 6; scene.add(torso);
  const tB = new THREE.Mesh(extruye(torsoS, 0.05, 0.2), plano(0x9a6a4a)); tB.position.z = -1.6; scene.add(tB);
  const tF = new THREE.Mesh(extruye(torsoS, 0.05, 0.02), plano(0xf8e6da)); tF.position.z = -1.2; scene.add(tF);
  const ombligo = new THREE.Mesh(new THREE.SphereGeometry(0.12, 16, 12), plano(0xa8704c, { transparent: true })); ombligo.scale.set(1, 1.4, 0.4); ombligo.position.set(0, -2.2, 1.75); scene.add(ombligo);
  const O = { colorBorde: 0x7a3a3a, borde: 0.04 };
  tubo(curva([[0, 8.6, 0.2], [0, 7.4, 0], [0.05, 5.0, -0.2], [0.25, 3.2, -0.1], [0.65, 2.45, 0]]), 0.2, 0xe9a39b, O);
  const cEst = curva([[0.65, 2.45, 0], [1.35, 2.75, 0.05], [2.0, 2.3, 0.1], [2.05, 1.3, 0.15], [1.55, 0.55, 0.15], [0.7, 0.3, 0.15], [-0.05, 0.4, 0.1]]);
  const est = tubo(cEst, 0.62, 0xeaa49c, { ...O, seg: 100, tapa: [0, 1] });
  const fundus = new THREE.Mesh(new THREE.SphereGeometry(0.7, 28, 20), est.mat); fundus.position.set(1.45, 2.65, 0.02); scene.add(fundus);
  const fundusB = new THREE.Mesh(new THREE.SphereGeometry(0.74, 28, 20), plano(0x7a3a3a, { side: THREE.BackSide })); fundusB.position.copy(fundus.position); scene.add(fundusB);
  const higS = new THREE.Shape(), HP = [[-3.0, 1.6], [-2.6, 3.2], [-1.0, 3.55], [0.6, 3.2], [1.4, 2.95], [0.6, 2.35], [-0.4, 1.4], [-1.6, 0.85], [-2.7, 0.9]];
  higS.moveTo(...HP[0]); higS.splineThru(HP.slice(1).map((p) => new THREE.Vector2(...p))); higS.closePath();
  const hGeo = extruye(higS, 0.5, 0.14), higado = new THREE.Mesh(hGeo, solido(0xa5503f)); higado.position.z = -0.25; scene.add(higado);
  const higB = new THREE.Mesh(hGeo, plano(0x4d1f18, { side: THREE.BackSide })); higB.scale.set(1.02, 1.025, 1); higB.position.z = -0.3; scene.add(higB);
  const vesMat = solido(0x6fae5c), vesBM = plano(0x234a22, { side: THREE.BackSide });
  const vesicula = new THREE.Mesh(new THREE.SphereGeometry(0.32, 22, 16), vesMat); vesicula.scale.set(0.8, 1.35, 0.8); vesicula.position.set(-1.25, 0.95, 0.45); vesicula.rotation.z = -0.5; scene.add(vesicula);
  const vesB = new THREE.Mesh(new THREE.SphereGeometry(0.35, 22, 16), vesBM); vesB.scale.copy(vesicula.scale); vesB.position.copy(vesicula.position); vesB.rotation.z = -0.5; scene.add(vesB);
  tubo(curva([[-0.05, 0.4, 0.1], [-0.65, 0.3, 0], [-0.85, -0.4, 0], [-0.55, -1.0, 0], [0.3, -1.05, 0], [0.75, -0.75, 0]]), 0.3, 0xeab0a6, { ...O, tapa: [0, 1] });
  const CP = [[-2.35, -4.0, -0.3], [-2.45, -2.6, -0.3], [-2.45, -1.0, -0.3], [-2.1, -0.15, -0.3], [-1.0, -0.55, -0.15], [0.3, -0.45, -0.15], [1.4, -0.35, -0.15], [2.3, 0.05, -0.3], [2.5, -1.2, -0.3], [2.45, -3.0, -0.3], [2.2, -4.4, -0.3], [1.2, -5.0, -0.3], [0.35, -5.4, -0.35], [0.0, -6.2, -0.4]];
  const cCol = curva(CP), grueso = tubo(cCol, 0.42, 0xd98a86, { colorBorde: 0x7a3a3a, borde: 0.05, seg: 200, tapa: [1] });
  const ciego = new THREE.Mesh(new THREE.SphereGeometry(0.46, 24, 18), grueso.mat); ciego.position.set(-2.35, -4.05, -0.3); scene.add(ciego);
  const surco = plano(0xb8645f, { transparent: true, opacity: 0.55 });
  for (let i = 2; i < 44; i++) { const u = i / 46, p = cCol.getPoint(u), tg = cCol.getTangent(u), a = new THREE.Mesh(new THREE.TorusGeometry(0.43, 0.02, 6, 24), surco); a.position.copy(p); a.lookAt(p.clone().add(tg)); scene.add(a); }
  const cApe = curva([[-2.25, -4.4, -0.2], [-2.05, -4.95, -0.1], [-1.75, -5.35, 0], [-1.45, -5.45, 0.05]]);
  const apMat = solido(0xd98a86), apendice = tubo(cApe, 0.12, 0, { mat: apMat, colorBorde: 0x7a3a3a, borde: 0.035 });
  const apPunta = new THREE.Mesh(new THREE.SphereGeometry(1, 18, 12), apMat); apPunta.position.copy(cApe.getPoint(1)); scene.add(apPunta);
  const cDel = curva([[0.75, -0.75, 0.1], [1.4, -1.25, 0.15], [0.3, -1.45, 0.2], [-1.2, -1.4, 0.2], [-1.55, -2.0, 0.2], [-0.2, -2.15, 0.2], [1.35, -2.05, 0.2], [1.6, -2.75, 0.2], [0.2, -2.9, 0.2], [-1.4, -2.85, 0.2], [-1.6, -3.55, 0.2], [-0.1, -3.65, 0.2], [1.4, -3.6, 0.2], [1.55, -4.3, 0.2], [0.2, -4.45, 0.2], [-1.0, -4.35, 0.15], [-1.75, -4.0, 0.0], [-2.0, -3.75, -0.2]]);
  const delMat = solido(0xf3c6c2), delgado = tubo(cDel, 0.24, 0, { mat: delMat, colorBorde: 0x9a5a5a, borde: 0.035, seg: 320 });
  const piel = (k) => { const op = lerp(0.07, 1, k); mat.opacity = op; mat.depthWrite = op > 0.97; ombligo.material.opacity = 0.3 + 0.7 * op; };
  return { piel, vesicula, vesB, vesMat, apendice, apPunta, apMat, cApe, delgado, delMat, cDel };
})();
/* hernia en el ombligo que se atasca: una bolita bajo la piel que crece y se pone morada */
const herMat = solido(0xe8a88a), hernia = new THREE.Mesh(new THREE.SphereGeometry(0.5, 28, 20), herMat), herB = new THREE.Mesh(new THREE.SphereGeometry(0.54, 28, 20), plano(0x7a3a3a, { side: THREE.BackSide }));
for (const m of [herB, hernia]) { m.position.set(0, -2.2, 1.75); m.scale.set(1, 1, 0.55); m.renderOrder = 8; scene.add(m); }
/* el tapón del intestino */
const tapon = new THREE.Mesh(new THREE.SphereGeometry(0.2, 16, 12), solido(0x8a5a2e)); tapon.position.copy(D.cDel.getPoint(0.86)); tapon.position.z += 0.1; scene.add(tapon);
const pDolor = dolor(), pd = V(0, 0), c1 = new THREE.Color();
const SITIOS = [V(-2.0, -4.9, 1.9), V(-1.25, 0.95, 1.9), V(0.2, -2.9, 1.9), V(0, -2.2, 2.2)];
let rAp = -1, rDel = -1;

function escena(t) {
  /* 0.8–4 apéndice · 4–7.2 vesícula · 7.2–10.4 intestino tapado · 10.4–13.4 hernia atascada · 13.4–16 todo se calma, la piel se cierra */
  const cubre = Math.max(1 - ss(0.1, 0.8, t), ss(15.4, 16.0, t));
  D.piel(cubre);
  const fin = 1 - ss(13.4, 14.2, t);
  const fA = ss(0.9, 2.2, t) * fin, fV = ss(4.1, 5.3, t) * fin, fI = ss(7.3, 8.6, t) * fin, fH = ss(10.5, 11.8, t) * fin;
  const r = 0.12 + 0.09 * fA; if (Math.abs(r - rAp) > 0.003) { rAp = r; D.apendice.pon(D.cApe, r); } D.apPunta.scale.setScalar(r);
  D.apMat.color.set(0xd98a86).lerp(c1.set(0xd2372f), fA);
  const kv = 1 + 0.4 * fV; D.vesicula.scale.set(0.8 * kv, 1.35 * kv, 0.8 * kv); D.vesB.scale.copy(D.vesicula.scale); D.vesMat.color.set(0x6fae5c).lerp(c1.set(0xc25a3a), fV);
  const rd = 0.24 + 0.1 * fI; if (Math.abs(rd - rDel) > 0.004) { rDel = rd; D.delgado.pon(D.cDel, rd); } D.delMat.color.set(0xf3c6c2).lerp(c1.set(0xe58a80), fI);
  tapon.scale.setScalar(Math.max(1e-4, fI)); tapon.visible = fI > 0.01;
  const kh = Math.max(1e-4, fH * (1 + 0.04 * Math.sin(t * 6) * fH)); hernia.scale.set(kh, kh, 0.55 * kh); herB.scale.copy(hernia.scale); hernia.visible = herB.visible = fH > 0.01;
  herMat.color.set(0xe8a88a).lerp(c1.set(0x8e4a7a), ss(11.6, 12.8, t));
  /* el punto de dolor salta de un sitio al siguiente */
  const k = t < 4 ? 0 : t < 7.2 ? 1 : t < 10.4 ? 2 : 3, ini = [0.8, 4.0, 7.2, 10.4][k], sig = [4.0, 7.2, 10.4, 13.4][k];
  pd.copy(SITIOS[k]); pDolor.pon(pd, ss(ini + 0.2, ini + 0.6, t) * (1 - ss(sig - 0.4, sig - 0.1, t)), t);
  tag("apendice", V(-1.0, -4.75, 1.9), ss(1.6, 2.0, t) - ss(3.6, 3.9, t));
  tag("vesicula", V(-1.25, 1.75, 1.9), ss(4.8, 5.2, t) - ss(6.8, 7.1, t));
  tag("intestino", V(0.6, -1.0, 1.9), ss(8.0, 8.4, t) - ss(10.0, 10.3, t));
  tag("hernia", V(0, -1.45, 2.2), ss(11.2, 11.6, t) - ss(13.0, 13.3, t));
  tag("hoy", V(0, 0.2, 1.9), ss(14.0, 14.4, t) - ss(15.9, 16.2, t));
}
