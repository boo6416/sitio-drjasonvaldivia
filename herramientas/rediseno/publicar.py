"""Pasa la maqueta (herramientas/rediseno/prototipo) a las URLs reales del sitio.

Uso, desde la raíz del repo:   python herramientas/rediseno/publicar.py

Qué hace con cada página:
  * Toma el diseño nuevo de prototipo/<archivo>.html.
  * Conserva del sitio publicado (rama main) lo que Google ya conoce: <title>, descripción,
    canónica, hreflang, Open Graph y los JSON-LD (médico, procedimiento, migas).
  * El JSON-LD de preguntas frecuentes se rehace con las preguntas de la página nueva,
    para que diga exactamente lo mismo que el paciente lee.
  * Reescribe enlaces de la maqueta (vesicula.html, img/…) a rutas del sitio (/cirugia-de-vesicula/, /images/…).
  * Agrega el contador de visitas de Cloudflare.
Las páginas nuevas ya no usan support.js ni React: son HTML estático.
"""
import html as H, io, json, os, re, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pie import pie_guias  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PROTO = os.path.join(RAIZ, "herramientas", "rediseno", "prototipo")
os.chdir(RAIZ)

# archivo de la maqueta → carpeta del sitio ("" = portada)
MAPA = {
    "index.html": "", "en.html": "en",
    "vesicula.html": "cirugia-de-vesicula", "gallbladder.html": "gallbladder-surgery",
    "hernia.html": "cirugia-de-hernia", "hernia-surgery.html": "hernia-surgery-puerto-vallarta",
    "quistes-lipomas.html": "cirugia-de-quistes-y-lipomas", "cyst-lipoma-removal.html": "cyst-lipoma-removal-puerto-vallarta",
    "tiroides.html": "cirugia-de-tiroides", "thyroid-surgery.html": "thyroid-surgery-puerto-vallarta",
    "apendice.html": "cirugia-de-apendice", "appendectomy.html": "appendectomy-puerto-vallarta",
    "reflujo.html": "cirugia-antirreflujo", "acid-reflux-surgery.html": "acid-reflux-surgery-puerto-vallarta",
    "urgencias.html": "cirugia-de-urgencia", "emergency-surgery.html": "emergency-surgery-puerto-vallarta",
    "heridas.html": "manejo-de-heridas-complejas", "complex-wound-care.html": "complex-wound-care-puerto-vallarta",
}
ruta = lambda carpeta: "/" if carpeta == "" else f"/{carpeta}/"

GA = '<!-- Google Analytics --><script async src="https://www.googletagmanager.com/gtag/js?id=G-68QB02B4QV"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag("js",new Date());gtag("config","G-68QB02B4QV");document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest(\'a[href*="wa.me"],a[href^="tel:"]\');if(a)gtag("event",a.href.indexOf("wa.me")>-1?"clic_whatsapp":"clic_llamada",{pagina:location.pathname});});</script><!-- End Google Analytics -->'
BEACON = GA + chr(10) + ('<!-- Cloudflare Web Analytics --><script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
          'data-cf-beacon=\'{"token": "47224f9db6ad4e2fa528f2a79a824144"}\'></script><!-- End Cloudflare Web Analytics -->')


def publicado(carpeta):
    """La página tal como está en main (antes del rediseño)."""
    p = (carpeta + "/" if carpeta else "") + "index.html"
    return subprocess.run(["git", "show", f"main:{p}"], capture_output=True, check=True).stdout.decode("utf-8")


def cabeza_seo(viejo):
    cab = viejo[: viejo.index("</head>")]
    partes = []
    for pat in [r"<title>.*?</title>", r'<meta name="description"[^>]*>', r'<link rel="canonical"[^>]*>',
                r'<meta name="robots"[^>]*>', r'<link rel="alternate"[^>]*>', r'<meta property="og:[^>]*>',
                r'<meta name="twitter:[^>]*>']:
        partes += re.findall(pat, cab, re.S)
    for js in re.findall(r'<script type="application/ld\+json">(.*?)</script>', viejo, re.S):
        if '"FAQPage"' in js:
            continue
        partes.append(f'<script type="application/ld+json">{js}</script>')
    assert partes and partes[0].startswith("<title>"), "sin <title> en la página publicada"
    # canónica y hreflang siempre con dirección completa (Google la exige en hreflang)
    return re.sub(r'(<link rel="(?:canonical|alternate)"[^>]*?href=")/', r"\1https://drjasonvaldivia.com/", "\n".join(partes))


def faq_jsonld(nuevo):
    m = re.search(r'<section class="panel preguntas" id="preguntas">(.*?)</section>', nuevo, re.S)
    if not m:
        return ""
    qs = []
    for q, a in re.findall(r"<details[^>]*>\s*<summary>(.*?)</summary>(.*?)</details>", m.group(1), re.S):
        limpio = lambda s: re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
        qs.append({"@type": "Question", "name": limpio(q), "acceptedAnswer": {"@type": "Answer", "text": limpio(a)}})
    if not qs:
        return ""
    return ('<script type="application/ld+json">'
            + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": qs}, ensure_ascii=False)
            + "</script>")


def enlaces(s):
    def cambia(m):
        attr, u = m.group(1), m.group(2)
        base, _, frag = u.partition("#")
        frag = "#" + frag if frag else ""
        if base in MAPA:
            return f'{attr}="{ruta(MAPA[base])}{frag}"'
        if base.startswith("img/"):
            return f'{attr}="/images/{base[4:]}{frag}"'
        if base.startswith("https://drjasonvaldivia.com/"):
            return f'{attr}="{base[len("https://drjasonvaldivia.com"):]}{frag}"'
        return m.group(0)
    s = re.sub(r'\b(href|src)="([^"]+)"', cambia, s)
    # dentro del sitio no se abre pestaña nueva
    return re.sub(r'(href="/[^"]*")\s+target="_blank"(?:\s+rel="noopener")?', r"\1", s)


def pasos_por_carpeta():
    """carpeta del procedimiento -> (url de su página paso a paso, h1), de pasos/contenido_*.py."""
    import importlib.util
    d = {}
    for f in ("contenido_es.py", "contenido_en.py"):
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pasos", f)
        if os.path.exists(p):
            s = importlib.util.spec_from_file_location(f[:-3], p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
            for P in m.PAGINAS:
                d[P["carpeta"].split("/")[0]] = (f"/{P['carpeta']}/", P["h1"])
    return d


PASOS = pasos_por_carpeta()
CSS_PASOS = ("<style>.ver-pasos{margin:28px 0 0;text-align:center}.ver-pasos a{display:inline-flex;align-items:center;gap:8px;"
             "background:var(--navy);color:var(--durazno);text-decoration:none;padding:.85rem 1.4rem;border-radius:999px;font-weight:600}"
             ".ver-pasos a:hover{background:var(--navy-d)}</style>\n")


def boton_pasos(s, carpeta):
    """Botón de la sección «Cómo es la cirugía» hacia la página paso a paso (enlace mutuo, SEO)."""
    if carpeta not in PASOS:
        return s
    u, h1 = PASOS[carpeta]
    i = s.find('id="cirugia"')
    assert i > 0, f"{carpeta}: sin sección cirugia"
    j = s.index("</ol>", i) + len("</ol>")
    s = s[:j] + f'\n      <p class="ver-pasos rv"><a href="{u}">{h1} →</a></p>' + s[j:]
    return s.replace("</head>", CSS_PASOS + "</head>", 1)


CONFIANZA = {
    "es": "★ 5.0 en Google (85 reseñas) · Más de 1,000 cirugías · Cirujano General certificado",
    "en": "★ 5.0 on Google (85 reviews) · 1,000+ surgeries · Board-certified general surgeon",
}
CSS_CONFIANZA = ("<style>.confianza{margin:14px 0 0;font-size:.95rem;color:rgba(253,240,234,.88);letter-spacing:.01em}"
                 ".confianza b{color:#ffd27a;font-weight:600}</style>\n")


def confianza(s, carpeta):
    """Prueba social pegada al primer botón de cita (revisión de marketing 30-nov-2026): quien llega por
    anuncio a una cirugía no pasa por la portada, que era el único lugar con las reseñas y el 1,000+."""
    if carpeta in ("", "en"):
        return s
    lang = "en" if re.search(r'<html lang="en', s) else "es"
    i = s.find('<div class="acciones')
    if i < 0:
        return s
    j = s.index("</div>", i) + len("</div>")
    txt = CONFIANZA[lang].replace("★ 5.0", "<b>★ 5.0</b>", 1)
    s = s[:j] + f'\n        <p class="confianza rv d3">{txt}</p>' + s[j:]
    return s.replace("</head>", CSS_CONFIANZA + "</head>", 1)


def arma(archivo, carpeta):
    nuevo = io.open(os.path.join(PROTO, archivo), encoding="utf-8").read()
    if not nuevo.lstrip().lower().startswith("<!doctype"):
        # la portada se escribió para el visor de artefactos, que pone el esqueleto él solo
        i = nuevo.index('<svg width="0" height="0"')
        cab = nuevo[:i].replace('<meta charset="utf-8">\n', "", 1)
        nuevo = ('<!doctype html>\n<html lang="es-MX">\n<head>\n<meta charset="utf-8">\n'
                 '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
                 '<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
                 'body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n'
                 + cab + "</head>\n<body>\n" + nuevo[i:].rstrip() + "\n</body>\n</html>\n")
    seo = cabeza_seo(publicado(carpeta))
    nuevo = re.sub(r"<title>.*?</title>\n?", "", nuevo, count=1, flags=re.S)
    nuevo = re.sub(r'<meta name="claude:viewport-fit-sides"[^>]*>\n?', "", nuevo)
    nuevo = boton_pasos(nuevo, carpeta)
    nuevo = confianza(nuevo, carpeta)
    faq = faq_jsonld(nuevo)
    nuevo = enlaces(nuevo)  # antes de meter la cabeza SEO, para que la canónica y el hreflang no se vuelvan relativos
    vp = re.search(r'<meta name="viewport"[^>]*>\n', nuevo)
    nuevo = nuevo[: vp.end()] + seo + "\n" + faq + "\n" + nuevo[vp.end():]
    nuevo = nuevo.replace("</body>", BEACON + "\n</body>") if "</body>" in nuevo else nuevo + "\n" + BEACON + "\n"
    nuevo = pie_guias(nuevo)
    assert not re.search(r"rototip|rototyp", nuevo), f"{archivo}: quedó la palabra prototipo"
    destino = os.path.join(RAIZ, carpeta, "index.html") if carpeta else os.path.join(RAIZ, "index.html")
    io.open(destino, "w", encoding="utf-8", newline="\n").write(nuevo)
    # restos del sitio viejo que ya nadie usa en esa carpeta
    if carpeta:
        for resto in ("ProcedurePage.dc.html", "illus.png", "logo.png"):
            p = os.path.join(RAIZ, carpeta, resto)
            if os.path.exists(p) and resto not in nuevo:
                os.remove(p)
    print(f"  {ruta(carpeta):45s} <- {archivo}")


if __name__ == "__main__":
    os.makedirs("images", exist_ok=True)
    for f in os.listdir(os.path.join(PROTO, "img")):
        shutil.copy2(os.path.join(PROTO, "img", f), os.path.join("images", f))
    for a, c in MAPA.items():
        arma(a, c)
