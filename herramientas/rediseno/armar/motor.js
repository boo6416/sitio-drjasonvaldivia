import * as THREE from "https://cdnjs.cloudflare.com/ajax/libs/three.js/0.160.0/three.module.min.js";
/* Motor común de las animaciones: misma luz, mismos materiales y mismas piezas que los reels «cómo funciona» (voz-clon/serie). */
const fig = document.getElementById("anim"), cv = document.getElementById("anim-c");
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ss = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const lerp = (a, b, t) => a + (b - a) * t;
const tramo = (t, a, b, r = 0.4) => ss(a, a + r, t) * (1 - ss(b, b + r, t));
const azar = (s = 23) => () => (s = (s * 16807) % 2147483647) / 2147483647;
const V = (x, y, z = 0) => new THREE.Vector3(x, y, z);
const solido = (c, e = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.55, ...e });
const plano = (c, e = {}) => new THREE.MeshBasicMaterial({ color: c, ...e });
const vidrio = (c, op) => new THREE.MeshStandardMaterial({ color: c, transparent: true, opacity: op, roughness: 0.35, depthWrite: false, side: THREE.DoubleSide });

const renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); renderer.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(35, 1, 0.1, 200);
scene.add(new THREE.HemisphereLight(0xffffff, 0xd4dde2, 1.5));
const sol = new THREE.DirectionalLight(0xffffff, 1.4); sol.position.set(3, 6, 10); scene.add(sol);

const curva = (pts) => new THREE.CatmullRomCurve3(pts.map((p) => V(p[0], p[1], p[2] ?? 0)), false, "catmullrom", 0.5);
function tubo(c, r, color, o = {}) {
  const mat = o.mat ?? solido(color), a = new THREE.Mesh(new THREE.TubeGeometry(c, o.seg ?? 80, r, 16, false), mat);
  const b = new THREE.Mesh(new THREE.TubeGeometry(c, o.seg ?? 80, r + (o.borde ?? 0.035), 16, false), plano(o.colorBorde ?? 0x3d2a2a, { side: THREE.BackSide }));
  scene.add(a, b); for (const u of o.tapa ?? []) { const s = new THREE.Mesh(new THREE.SphereGeometry(r, 22, 16), mat); s.position.copy(c.getPoint(u)); scene.add(s); }
  return { a, b, mat, pon(c2, r2) { a.geometry.dispose(); b.geometry.dispose(); a.geometry = new THREE.TubeGeometry(c2, o.seg ?? 80, r2, 16, false); b.geometry = new THREE.TubeGeometry(c2, o.seg ?? 80, r2 + (o.borde ?? 0.035), 16, false); } };
}
function bolitas(n, r, color, extra = {}) {
  const m = new THREE.InstancedMesh(new THREE.SphereGeometry(r, 12, 8), new THREE.MeshStandardMaterial({ color, roughness: 0.4, ...extra }), n);
  m.frustumCulled = false; scene.add(m); const mT = new THREE.Matrix4(), q = new THREE.Quaternion(), s = V(1, 1, 1);
  for (let i = 0; i < n; i++) { s.setScalar(1e-4); mT.compose(V(0, 0), q, s); m.setMatrixAt(i, mT); }
  return { m, pon(i, p, k = 1, kz = k) { s.set(Math.max(1e-4, k), Math.max(1e-4, k), Math.max(1e-4, kz)); mT.compose(p, q, s); m.setMatrixAt(i, mT); }, listo() { m.instanceMatrix.needsUpdate = true; } };
}
function dolor(color = 0xe5484d) {
  const c = new THREE.Mesh(new THREE.CircleGeometry(0.2, 32), plano(color, { transparent: true, depthTest: false })); c.renderOrder = 10; scene.add(c);
  const on = [0, 0.5].map(() => { const h = new THREE.Mesh(new THREE.RingGeometry(0.5, 0.6, 48), plano(color, { transparent: true, opacity: 0, depthWrite: false, depthTest: false })); h.renderOrder = 9; scene.add(h); return h; });
  return { pon(p, vis, t, k = 0.8) { c.position.copy(p); c.material.opacity = vis; c.scale.setScalar(k * (1 + 0.15 * Math.sin(t * 8)));
    on.forEach((o, i) => { const f = ((t * 0.9 + i * 0.5) % 1 + 1) % 1; o.position.copy(p); o.scale.setScalar(k * (0.6 + f * 1.6)); o.material.opacity = vis * 0.6 * (1 - f); }); } };
}
function franja(X0, X1, fTop, fBot, N = 150) {
  const s = new THREE.Shape();
  for (let i = 0; i <= N; i++) { const x = lerp(X0, X1, i / N), y = fTop(x); i ? s.lineTo(x, y) : s.moveTo(x, y); }
  for (let i = N; i >= 0; i--) { const x = lerp(X0, X1, i / N); s.lineTo(x, fBot(x)); }
  return new THREE.ExtrudeGeometry(s, { depth: 3, bevelEnabled: false });
}
function capa(mat) { const m = new THREE.Mesh(new THREE.BufferGeometry(), mat); m.position.z = -3; scene.add(m); return m; }
const pon = (m, g) => { m.geometry.dispose(); m.geometry = g; };

const tags = {}; fig.querySelectorAll(".tag-a").forEach((el) => (tags[el.dataset.k] = el));
const tmp = V(0, 0);
function tag(k, mundo, vis) {
  const el = tags[k]; vis = clamp(vis); el.style.opacity = vis.toFixed(2); if (vis <= 0.01) return;
  tmp.copy(mundo).project(cam); el.style.left = ((tmp.x * 0.5 + 0.5) * 100).toFixed(2) + "%"; el.style.top = ((-tmp.y * 0.5 + 0.5) * 100).toFixed(2) + "%";
}

/* ======== escena propia de esta página: define VISTA, DUR, PASOS, ALERTA, QUIETO y escena(t) ======== */
__ESCENA__
/* ======== fin de la escena ======== */

const nEl = document.getElementById("anim-n"), tEl = document.getElementById("anim-t"); let pasoAct = -1;
function dibuja(t) {
  const giro = 0.06 * Math.sin(t * 0.45), d = cam.aspect < 0.95 ? VISTA.dMovil : VISTA.d;
  cam.position.set(VISTA.mx + Math.sin(giro) * d, VISTA.my + 0.3, Math.cos(giro) * d); cam.lookAt(VISTA.mx, VISTA.my, 0); cam.updateMatrixWorld();
  escena(t);
  renderer.render(scene, cam);
  let n = 0; while (n < PASOS.length - 1 && t >= PASOS[n + 1][0]) n++;
  if (n !== pasoAct) { pasoAct = n; nEl.textContent = n + 1; tEl.textContent = PASOS[n][1]; tEl.parentElement.classList.toggle("alerta", n === ALERTA); }
}
function tam() { const r = cv.getBoundingClientRect(); renderer.setSize(r.width, r.height, false); cam.aspect = r.width / r.height; cam.updateProjectionMatrix(); }
tam(); addEventListener("resize", tam);
const quieto = matchMedia("(prefers-reduced-motion: reduce)").matches;
let visible = true; const t0 = performance.now();
new IntersectionObserver((es) => { visible = es[0].isIntersecting; }).observe(fig);
const fijo = /^#t=([\d.]+)$/.exec(location.hash);
if (quieto) dibuja(QUIETO);
else (function bucle(ahora) { if (visible) dibuja(fijo ? +fijo[1] : (Math.max(0, ahora - t0) / 1000) % DUR); requestAnimationFrame(bucle); })(t0);
