# -*- coding: utf-8 -*-
"""Genera las guías para extranjeros (EN y ES) con el diseño nuevo.

Uso, desde la raíz del repo:   python herramientas/rediseno/guias/guias.py [AAAA-MM-DD]

El texto vive en contenido_en.py y contenido_es.py. Cada guía queda en /<carpeta>/ con su par
en el otro idioma (hreflang), JSON-LD MedicalWebPage + BreadcrumbList + FAQPage, y en sitemap.xml.
También pone el enlace a la guía principal en el pie de todas las páginas (pie_guias), que
publicar.py repite al regenerar.
"""
import datetime, html as H, importlib.util, io, json, os, re, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "pasos"))
import envolver as E  # noqa: E402  (chdir a la raíz)
import pasos as P     # noqa: E402  (CSS, L2 y sitemap compartidos)

DOM = "https://drjasonvaldivia.com"
FECHA = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
P.FECHA = FECHA

from pie import pie_guias  # noqa: E402
from aseguradoras import CSS as ASEG_CSS, rejilla  # noqa: E402


def carga(nombre):
    p = os.path.join(AQUI, nombre)
    if not os.path.exists(p):
        return []
    s = importlib.util.spec_from_file_location(nombre[:-3], p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m.PAGINAS


T2 = {
    "en": dict(inicio="Home", kicker="Guide", preguntas="Frequently asked questions", otras="More guides",
               agenda="Book a consultation on WhatsApp", raiz="/en/", lang="en", locale="en_US",
               site="Dr. Jason Valdivia — General Surgeon", migas="Breadcrumb", indice="On this page",
               revisado="Written and reviewed by Dr. Jason Alejandro Valdivia Nájar, general surgeon (specialty license 14384667). Last reviewed: {f}.",
               aviso="This guide is general information. I give you the instructions for your own case at the consultation, in writing."),
    "es": dict(inicio="Inicio", kicker="Guía", preguntas="Preguntas frecuentes", otras="Más guías",
               agenda="Agendar valoración por WhatsApp", raiz="/", lang="es-MX", locale="es_MX",
               site="Dr. Jason Valdivia — Cirujano General", migas="Migas de pan", indice="En esta página",
               revisado="Escrito y revisado por el Dr. Jason Alejandro Valdivia Nájar, cirujano general (céd. esp. 14384667). Última revisión: {f}.",
               aviso="Esta guía es información general. Las indicaciones de su caso se las doy en la consulta y por escrito."),
}


def txt(s):
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def ancla(t):
    import unicodedata
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:48]


def arma(G, lang, por_clave, estilos, sprite, flota):
    L, T = T2[lang], E.T[lang]
    url = f"{DOM}/{G['carpeta']}/"
    otro = DOM + G["par"]
    es_u, en_u = (url, otro) if lang == "es" else (otro, url)
    medico = {"@type": "Physician", "name": "Dr. Jason Alejandro Valdivia Nájar", "url": DOM + L["raiz"], "medicalSpecialty": "Surgical"}
    ld = [
        {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": G["h1"], "description": G["desc"], "url": url,
         "inLanguage": lang, "lastReviewed": FECHA, "reviewedBy": medico, "author": medico,
         "audience": {"@type": "MedicalAudience", "audienceType": "Patient"}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": L["inicio"], "item": DOM + L["raiz"]},
            {"@type": "ListItem", "position": 2, "name": G["h1"], "item": url}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": txt(q), "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in G["faq"]]},
    ]
    cuerpo = [f'<nav aria-label="{L["indice"]}"><ul class="indice">'
              + "".join(f'<li><a href="#{ancla(h)}">{h}</a></li>' for h, _ in G["secciones"]) + "</ul></nav>"]
    for h, bloques in G["secciones"]:
        cuerpo.append(f'<h2 id="{ancla(h)}">{h}</h2>\n' + "\n".join(bloques))
    cuerpo.append(f'<section class="panel preguntas" id="preguntas"><h2>{L["preguntas"]}</h2>'
                  + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in G["faq"]) + "</section>")
    rel = [por_clave[k] for k in G.get("relacionadas", []) if k in por_clave]
    if rel:
        cuerpo.append(f'<h2>{L["otras"]}</h2><ul class="otras">' + "".join(f'<li><a href="/{r["carpeta"]}/">{r["h1"]}</a></li>' for r in rel) + "</ul>")
    cuerpo.append(f'<div class="revisado"><p>{L["revisado"].format(f=P.fecha_txt(P.L2[lang]))}</p><p>{L["aviso"]}</p></div>')
    cab = (f'<nav class="migas" aria-label="{L["migas"]}"><a href="{L["raiz"]}">{L["inicio"]}</a> › {L["kicker"]}</nav>\n'
           f'<p class="kicker">{L["kicker"]}</p>\n<h1>{G["h1"]}</h1>\n<p>{G["lede"]}</p>\n'
           f'<p><a class="boton" href="{T["wa"]}" target="_blank" rel="noopener">{L["agenda"]}</a></p>')
    nav = "\n".join(f'      <li><a href="{u}">{t}</a></li>' for u, t in T["nav"])
    pie = "\n".join(f'          <a href="{u}">{t}</a>' for u, t in T["pie"])
    html = f"""<!doctype html>
<html lang="{L['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{G['title']}</title>
<meta name="description" content="{H.escape(G['desc'])}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<link rel="alternate" hreflang="es" href="{es_u}">
<link rel="alternate" hreflang="en" href="{en_u}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{L['site']}">
<meta property="og:title" content="{H.escape(G['h1'])}">
<meta property="og:description" content="{H.escape(G['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOM}/images/dr-office-portrait.jpg">
<meta property="og:locale" content="{L['locale']}">
<meta name="twitter:card" content="summary_large_image">
{chr(10).join('<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False) + '</script>' for j in ld)}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&display=swap">
<style>:root{{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
{estilos}
<style>{E.PROSA_CSS}{P.CSS}.prosa h2[id]{{scroll-margin-top:80px}}{ASEG_CSS}</style>
</head>
<body>
{sprite}
<nav class="nav" aria-label="{T['ppal']}">
  <div class="wrap">
    <a class="marca" href="{L['raiz']}">
      <img src="/images/logo-crema.webp" alt="{T['logo']}">
      <span><b>Dr. Jason Valdivia</b><small>{T['sub']}</small></span>
    </a>
    <ul>
{nav}
    </ul>
    <div class="nav-der">
      <a class="idioma" href="{G['par']}" lang="{'es' if lang == 'en' else 'en'}" aria-label="{T['otro_lbl']}">{T['otro']}</a>
      <a class="btn btn-wa btn-sm nav-wa" href="{T['wa']}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>WhatsApp</a>
    </div>
  </div>
</nav>
<main>
<header class="art-cab"><div class="prosa">
{cab}
</div></header>
<article class="art-cuerpo"><div class="prosa">
{chr(10).join(cuerpo)}
</div></article>
<footer class="art-cierre">
  <div class="wrap">
    <h2>{T['cierre']}</h2>
    <p>{T['cierre_p']}</p>
    <div class="acciones">
      <a class="btn btn-wa" href="{T['wa']}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>{T['cita']}</a>
      <a class="btn btn-line" href="tel:+523339718620">{T['llamar']}</a>
    </div>
    <div class="datos-c">{T['dir']}</div>
    <div class="pie">
      <div class="pie-marca">
        <a class="marca" href="{L['raiz']}"><img src="/images/logo-crema.webp" alt="{T['logo']}"><span><b>Dr. Jason Alejandro Valdivia Nájar</b><small>{T['sub'].split(' · ')[0]}</small></span></a>
        <p class="legal">{T['legal']}</p>
      </div>
      <nav class="pie-links" aria-label="{T['mas']}">
{pie}
      </nav>
    </div>
  </div>
</footer>
</main>
<a class="flota oculto" href="{T['wa']}" target="_blank" rel="noopener" aria-label="{T['wa_lbl']}"><svg style="color:#fff"><use href="#wa"/></svg></a>
{flota}
{E.BEACON}
</body>
</html>
"""
    html = pie_guias(html).replace("<!--ASEGURADORAS-->", rejilla(lang))
    for malo in ("se cotiza aparte", "quoted separately", "el mejor", "the best", "sin dolor", "painless", "garantiz", "guarantee", "no estoy en red"):
        assert malo not in html.lower(), f"{G['carpeta']}: «{malo}»"
    os.makedirs(G["carpeta"], exist_ok=True)
    io.open(os.path.join(G["carpeta"], "index.html"), "w", encoding="utf-8", newline="\n").write(html)
    print(f"  /{G['carpeta']}/")
    return url


def pie_en_todo():
    """Enlace a la guía en el pie de TODAS las páginas publicadas (las que no se regeneran aquí)."""
    n = 0
    archivos = subprocess.run(["git", "ls-files", "*.html"], capture_output=True, text=True).stdout.split()
    for f in archivos:
        if f.startswith(("herramientas/", "_pendiente/")) or not os.path.exists(f):
            continue
        s = io.open(f, encoding="utf-8").read()
        nuevo = pie_guias(s)
        if nuevo != s:
            io.open(f, "w", encoding="utf-8", newline="\n").write(nuevo); n += 1
    print(f"  pie con guía: {n} páginas")


if __name__ == "__main__":
    base = E.base_nueva()
    urls = []
    for archivo, lang in (("contenido_en.py", "en"), ("contenido_es.py", "es")):
        pags = carga(archivo)
        por_clave = {g["clave"]: g for g in pags}
        for G in pags:
            urls.append(arma(G, lang, por_clave, *base))
    P.sitemap(urls)
    pie_en_todo()
