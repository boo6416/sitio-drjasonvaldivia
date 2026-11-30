# -*- coding: utf-8 -*-
"""Genera las páginas «paso a paso» de cada cirugía (ES y EN) con el diseño nuevo.

Uso, desde la raíz del repo:   python herramientas/rediseno/pasos/pasos.py [AAAA-MM-DD]
(la fecha es la «última revisión» que se muestra y va al JSON-LD; por omisión, hoy)

El texto vive en contenido_es.py y contenido_en.py. Cada página queda en
/<procedimiento>/paso-a-paso/  y  /<procedure>/step-by-step/,  enlazada con su página padre
(publicar.py pone en la página padre el botón hacia aquí) y en sitemap.xml.

Criterio de SEO (agente seo): intención distinta a la página padre (cómo es vs. operarme),
contenido propio, migas que siguen la URL, enlace mutuo, hreflang ES/EN,
JSON-LD MedicalWebPage + MedicalProcedure + BreadcrumbList + FAQPage, y autor que revisa con fecha.
"""
import datetime, html as H, importlib.util, io, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
import envolver as E  # noqa: E402  (barra, pie, CSS base; hace chdir a la raíz del repo)
from pie import pie_guias  # noqa: E402

DOM = "https://drjasonvaldivia.com"
FECHA = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()


def carga(nombre):
    p = os.path.join(AQUI, nombre)
    if not os.path.exists(p):
        return []
    s = importlib.util.spec_from_file_location(nombre[:-3], p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m.PAGINAS


L2 = {
    "es": dict(inicio="Inicio", migas="Migas de pan", kicker="Paso a paso", agenda="Agendar valoración por WhatsApp",
               padre_btn="Síntomas, cuándo operar y costo", resumen="En resumen", indice="En esta página",
               alarma="Avise o acuda a urgencias si tiene…", urg="Urgencias quirúrgicas, a cualquier hora:",
               preguntas="Preguntas sobre el día de la cirugía", antes_de="Antes de decidir",
               antes_txt="Síntomas, cuándo conviene operar, riesgos y costo:", otras="Otras cirugías, paso a paso",
               revisado="Escrito y revisado por el Dr. Jason Alejandro Valdivia Nájar, cirujano general (céd. esp. 14384667). Última revisión: {f}.",
               aviso="Esta página explica cómo es el proceso habitual. Las indicaciones de su caso se las doy en la consulta y por escrito.",
               mes=["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
               fecha="{d} de {m} de {a}", locale="es_MX", site="Dr. Jason Valdivia — Cirujano General", lang="es-MX"),
    "en": dict(inicio="Home", migas="Breadcrumb", kicker="Step by step", agenda="Book a consultation on WhatsApp",
               padre_btn="Symptoms, when to operate and cost", resumen="At a glance", indice="On this page",
               alarma="Call me or go to the ER if you have…", urg="Surgical emergencies, at any hour:",
               preguntas="Questions about surgery day", antes_de="Before you decide",
               antes_txt="Symptoms, when surgery makes sense, risks and cost:", otras="Other surgeries, step by step",
               revisado="Written and reviewed by Dr. Jason Alejandro Valdivia Nájar, general surgeon (specialty license 14384667). Last reviewed: {f}.",
               aviso="This page explains the usual process. I give you the instructions for your own case at the consultation, in writing.",
               mes=["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
               fecha="{m} {d}, {a}", locale="en_US", site="Dr. Jason Valdivia — General Surgeon", lang="en"),
}

CSS = """
.resumen{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;margin:0 0 2rem;padding:0}
.resumen div{background:#fff;border:1px solid var(--linea);border-radius:14px;padding:.8rem 1rem}
.resumen dt{font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;color:var(--azul);font-weight:600}
.resumen dd{margin:.25rem 0 0;font-weight:600;color:var(--navy);line-height:1.35}
.indice{display:flex;flex-wrap:wrap;gap:8px;padding:0;margin:0 0 1rem;list-style:none}
.indice li{margin:0}
.indice a{display:inline-block;border:1px solid var(--linea);background:#fff;border-radius:999px;padding:.35rem .8rem;font-size:.88rem;text-decoration:none;color:var(--navy)}
.etapa{position:relative;padding-left:26px;border-left:2px solid var(--linea);margin-left:7px;padding-bottom:.4rem}
.etapa::before{content:"";position:absolute;left:-9px;top:2.55rem;width:16px;height:16px;border-radius:50%;background:var(--azul);box-shadow:0 0 0 4px var(--crema)}
.etapa .cuando{font-size:.74rem;letter-spacing:.09em;text-transform:uppercase;color:var(--azul);font-weight:600;margin:2.3rem 0 0}
.etapa h2{margin-top:.2rem}
.prosa .etapa h3{margin-top:1.1rem}
.alarma{background:#fff;border:1px solid var(--linea);border-left:4px solid #b4442a;border-radius:0 16px 16px 0;padding:1.1rem 1.4rem;margin:2.6rem 0}
.prosa .alarma h2{margin-top:0;font-size:1.35rem}
.alarma ul{margin-bottom:.6rem}
.vinculo{background:var(--navy);color:var(--durazno);border-radius:18px;padding:1.3rem 1.5rem;margin:2.6rem 0 1rem}
.prosa .vinculo h2{color:#fff;margin:0 0 .4rem;font-size:1.3rem}
.vinculo p{margin:0;color:rgba(253,240,234,.85)}
.prosa .vinculo a{color:var(--celeste);font-weight:600}
.otras{display:flex;flex-wrap:wrap;gap:10px;padding:0;list-style:none}
.otras a{display:inline-block;background:#fff;border:1px solid var(--linea);border-radius:14px;padding:.7rem 1rem;text-decoration:none;font-weight:600}
.revisado{font-size:.88rem;color:#5b6b78;border-top:1px solid var(--linea);padding-top:1rem;margin-top:2.6rem}
.revisado p{margin:.2rem 0}
"""


def fecha_txt(L):
    a, m, d = FECHA.split("-")
    return L["fecha"].format(d=int(d), m=L["mes"][int(m) - 1], a=a)


def txt(s):
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def jsonld(P, L, lang, url):
    padre_u, padre_n = P["padre"]
    proc = {"@type": "MedicalProcedure", "name": P["procedimiento"], "procedureType": "https://schema.org/SurgicalProcedure",
            "url": DOM + padre_u}
    for clave, campo in (("antes", "preparation"), ("quirofano", "howPerformed"), ("procedimiento", "howPerformed"), ("casa", "followup")):
        e = next((e for e in P["etapas"] if e[0] == clave), None)
        if e and campo not in proc:
            proc[campo] = " ".join(f"{txt(t)}: {txt(x)}" for t, x in e[4])
    medico = {"@type": "Physician", "name": "Dr. Jason Alejandro Valdivia Nájar", "url": DOM + ("/en/" if lang == "en" else "/"),
              "medicalSpecialty": "Surgical"}
    pagina = {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": P["h1"], "description": P["desc"], "url": url,
              "inLanguage": lang, "lastReviewed": FECHA, "reviewedBy": medico, "author": medico, "about": proc,
              "audience": {"@type": "MedicalAudience", "audienceType": "Patient"}}
    migas = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": L["inicio"], "item": DOM + ("/en/" if lang == "en" else "/")},
        {"@type": "ListItem", "position": 2, "name": padre_n, "item": DOM + padre_u},
        {"@type": "ListItem", "position": 3, "name": L["kicker"], "item": url}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": txt(q), "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in P["faq"]]}
    return "\n".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in (pagina, migas, faq))


def cuerpo(P, L, por_clave):
    padre_u, padre_n = P["padre"]
    o = ['<dl class="resumen">'] + [f"  <div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in P["resumen"]] + ["</dl>"]
    o.append(f'<nav aria-label="{L["indice"]}"><ul class="indice">'
             + "".join(f'<li><a href="#{e[0]}">{e[1]}</a></li>' for e in P["etapas"]) + "</ul></nav>")
    for e in P["etapas"]:
        ident, titulo, cuando, intro, items = e[:5]
        nota = e[5] if len(e) > 5 else ""
        o.append(f'<section class="etapa" id="{ident}">')
        if cuando:
            o.append(f'  <p class="cuando">{cuando}</p>')
        o.append(f"  <h2>{titulo}</h2>")
        if intro:
            o.append(f"  <p>{intro}</p>")
        for t, x in items:
            o.append(f"  <h3>{t}</h3>\n  <p>{x}</p>")
        if nota:
            o.append(f'  <p class="nota">{nota}</p>')
        o.append("</section>")
    o.append(f'<section class="alarma"><h2>{L["alarma"]}</h2><ul>' + "".join(f"<li>{a}</li>" for a in P["alarma"])
             + f'</ul><p><b>{L["urg"]}</b> <a href="tel:+523339718620">33 3971 8620</a></p></section>')
    o.append(f'<section class="panel preguntas" id="preguntas"><h2>{L["preguntas"]}</h2>'
             + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in P["faq"]) + "</section>")
    o.append(f'<aside class="vinculo"><h2>{L["antes_de"]}</h2><p>{L["antes_txt"]} <a href="{padre_u}">{padre_n}</a>.</p></aside>')
    rel = [por_clave[k] for k in P.get("relacionadas", []) if k in por_clave]
    if rel:
        o.append(f'<h2>{L["otras"]}</h2><ul class="otras">' + "".join(f'<li><a href="/{r["carpeta"]}/">{r["h1"]}</a></li>' for r in rel) + "</ul>")
    o.append(f'<div class="revisado"><p>{L["revisado"].format(f=fecha_txt(L))}</p><p>{L["aviso"]}</p></div>')
    return "\n".join(o)


def cabecera(P, L, lang):
    padre_u, padre_n = P["padre"]
    raiz = "/en/" if lang == "en" else "/"
    return (f'<nav class="migas" aria-label="{L["migas"]}"><a href="{raiz}">{L["inicio"]}</a> › <a href="{padre_u}">{padre_n}</a> › {L["kicker"]}</nav>\n'
            f'<p class="kicker">{L["kicker"]}</p>\n<h1>{P["h1"]}</h1>\n<p>{P["lede"]}</p>\n'
            f'<p><a class="boton" href="{E.T[lang]["wa"]}" target="_blank" rel="noopener">{L["agenda"]}</a>'
            f'<a class="boton" href="{padre_u}">{L["padre_btn"]}</a></p>')


def arma(P, lang, por_clave, estilos, sprite, flota):
    L, T = L2[lang], E.T[lang]
    url = f"{DOM}/{P['carpeta']}/"
    es_u, en_u = (url, DOM + P["par"]) if lang == "es" else (DOM + P["par"], url)
    cab = f"""<title>{P['title']}</title>
<meta name="description" content="{H.escape(P['desc'])}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<link rel="alternate" hreflang="es" href="{es_u}">
<link rel="alternate" hreflang="en" href="{en_u}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{L['site']}">
<meta property="og:title" content="{H.escape(P['h1'])}">
<meta property="og:description" content="{H.escape(P['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOM}/images/dr-office-portrait.jpg">
<meta property="og:locale" content="{L['locale']}">
<meta name="twitter:card" content="summary_large_image">
{jsonld(P, L, lang, url)}"""
    nav = "\n".join(f'      <li><a href="{u}">{t}</a></li>' for u, t in T["nav"])
    pie = "\n".join(f'          <a href="{u}">{t}</a>' for u, t in T["pie"])
    raiz = "/en/" if lang == "en" else "/"
    html = f"""<!doctype html>
<html lang="{L['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{cab}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&display=swap">
<style>:root{{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
{estilos}
<style>{E.PROSA_CSS}{CSS}</style>
</head>
<body>
{sprite}
<nav class="nav" aria-label="{T['ppal']}">
  <div class="wrap">
    <a class="marca" href="{raiz}">
      <img src="/images/logo-crema.webp" alt="{T['logo']}">
      <span><b>Dr. Jason Valdivia</b><small>{T['sub']}</small></span>
    </a>
    <ul>
{nav}
    </ul>
    <div class="nav-der">
      <a class="idioma" href="{(en_u if lang == 'es' else es_u)[len(DOM):]}" lang="{'en' if lang == 'es' else 'es'}" aria-label="{T['otro_lbl']}">{T['otro']}</a>
      <a class="btn btn-wa btn-sm nav-wa" href="{T['wa']}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>WhatsApp</a>
    </div>
  </div>
</nav>
<main>
<header class="art-cab"><div class="prosa">
{cabecera(P, L, lang)}
</div></header>
<article class="art-cuerpo"><div class="prosa">
{cuerpo(P, L, por_clave)}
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
        <a class="marca" href="{raiz}"><img src="/images/logo-crema.webp" alt="{T['logo']}"><span><b>Dr. Jason Alejandro Valdivia Nájar</b><small>{T['sub'].split(' · ')[0]}</small></span></a>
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
    html = pie_guias(html)
    for malo in ("se cotiza aparte", "quoted separately", "el mejor", "sin dolor", "garantiz", "painless", "guarantee"):
        assert malo not in html.lower(), f"{P['carpeta']}: «{malo}»"
    os.makedirs(P["carpeta"], exist_ok=True)
    io.open(os.path.join(P["carpeta"], "index.html"), "w", encoding="utf-8", newline="\n").write(html)
    print(f"  /{P['carpeta']}/")
    return url


def sitemap(urls):
    s = io.open("sitemap.xml", encoding="utf-8").read()
    for u in urls:
        linea = f"  <url><loc>{u}</loc><lastmod>{FECHA}</lastmod></url>\n"
        if f"<loc>{u}</loc>" in s:
            s = re.sub(rf"  <url><loc>{re.escape(u)}</loc><lastmod>[^<]*</lastmod></url>\n", linea, s)
        else:
            s = s.replace("</urlset>", linea + "</urlset>")
    io.open("sitemap.xml", "w", encoding="utf-8", newline="\n").write(s)


if __name__ == "__main__":
    base = E.base_nueva()
    urls = []
    for archivo, lang in (("contenido_es.py", "es"), ("contenido_en.py", "en")):
        pags = carga(archivo)
        por_clave = {p["clave"]: p for p in pags}
        for P in pags:
            urls.append(arma(P, lang, por_clave, *base))
    sitemap(urls)
