/* Pone al día el número de reseñas de Google que muestra la portada.
 *
 *   node actualizar-resenas.mjs 82            # ensayo: dice qué cambiaría
 *   node actualizar-resenas.mjs 82 --aplicar
 *
 * ⚠ POR QUÉ EXISTE. El conteo estaba escrito a mano en OCHO lugares de
 * `index.html` —los diccionarios `es` y `en`, cuatro frases cada uno— y se
 * quedó en **70** mientras la ficha iba por **82**. Doce reseñas de prueba
 * social que el sitio no estaba enseñando, y ninguna señal de que estuviera
 * desfasado: un número a mano no avisa cuando caduca.
 *
 * ⛔ EL NÚMERO NO SE INVENTA NI SE ESTIMA. Se lee de la ficha, que es la única
 * fuente, y Google Maps **no entrega texto por `curl`** —es JavaScript—, así
 * que hay que abrirla en el navegador. Y SIEMPRE con `authuser=1`: la ficha
 * vive en `boo.valdi@gmail.com` y la cuenta por omisión del Chrome del Dr. es
 * otra, que no administra nada. Ya se perdieron semanas por mirar el panel
 * vacío de la cuenta equivocada y concluir que la ficha no era suya.
 *
 *   https://maps.app.goo.gl/MnbK3xqooJie5NaSA   → resolver → abrir con authuser=1
 *
 * Medido el 2026-10-17: 5,0 · 82 reseñas.
 */
import { readFileSync, writeFileSync } from "node:fs";

const n = Number(process.argv[2]);
const aplicar = process.argv.includes("--aplicar");

if (!Number.isInteger(n) || n < 1 || n > 100000) {
  console.error("uso: node actualizar-resenas.mjs <numero de reseñas> [--aplicar]");
  process.exit(1);
}

/* Desde el rediseño (29-nov-2026) la portada en inglés vive en su propio archivo:
 * antes los dos diccionarios estaban dentro de index.html. */
const RUTAS = ["index.html", "en/index.html"];

/* Se sustituye el NÚMERO pegado a la palabra, no la frase entera: así el
 * guion sobrevive a que alguien reescriba el texto alrededor. */
const PATRON = /\b\d{1,5}(?=\s+(?:reseñas?|reviews?)\b)/g;

let total = 0, cambios = 0;
const valores = new Set();
const nuevos = {};
for (const RUTA of RUTAS) {
  const antes = readFileSync(RUTA, "utf8");
  const encontrados = antes.match(PATRON) ?? [];
  if (!encontrados.length) {
    console.error(`✗ No se encontró ningún conteo de reseñas en ${RUTA}.`);
    console.error("  Si el texto cambió de forma, actualice el patrón de este guion.");
    process.exit(1);
  }
  total += encontrados.length;
  encontrados.forEach((v) => valores.add(v));
  const despues = antes.replace(PATRON, String(n));
  if (despues !== antes) {
    cambios++;
    nuevos[RUTA] = despues;
    despues.split("\n").forEach((txt, i) => {
      if (/\b\d{1,5}\s+(?:reseñas?|reviews?)\b/.test(txt) && txt !== antes.split("\n")[i]) {
        console.log(`  ${RUTA}:${i + 1}  ${txt.trim().slice(0, 110)}`);
      }
    });
  }
}

console.log(`${total} menciones en ${RUTAS.length} archivos, con ${valores.size} valor(es): ${[...valores].join(", ")}`);
if (valores.size > 1) console.log("⚠ Había valores DISTINTOS entre sí: el sitio se contradecía solo.");
if (!cambios) {
  console.log(`Ya decía ${n} en las ${total} menciones. Nada que hacer.`);
  process.exit(0);
}
if (!aplicar) {
  console.log(`\n(ensayo) las menciones pasarían a ${n}. Repita con --aplicar.`);
  process.exit(0);
}
for (const [RUTA, txt] of Object.entries(nuevos)) writeFileSync(RUTA, txt);
console.log(`\n✓ Menciones actualizadas a ${n}.`);
console.log("  Ahora: node herramientas/revisar-rutas.mjs");
