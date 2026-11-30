"""Viste con el diseño nuevo las páginas que no tienen versión propia en la maqueta
(seguros, costos, credenciales, preguntas, hernia inguinal/umbilical, laparoscopia, VAC, anorrectal…).

Uso, desde la raíz del repo:   python herramientas/rediseno/envolver.py

* El TEXTO de cada página no se toca: se toma de la versión publicada en main
  (el bloque estático que ya lee Google: .pre-estatico, .env o header+main).
* La cabeza se conserva (título, descripción, canónica, hreflang, JSON-LD), sin support.js ni React.
* Se le pone la barra, los colores, la tipografía y el pie de página del diseño nuevo.
Se corre DESPUÉS de publicar.py (toma el CSS base de /cirugia-de-vesicula/).
"""
import io, os, re, subprocess

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(RAIZ)
NO_TOCAR = {"citas", "gracias", "fr"}  # citas es la app de agenda; gracias no tiene texto estático; fr va aparte

GA = '<!-- Google Analytics --><script async src="https://www.googletagmanager.com/gtag/js?id=G-68QB02B4QV"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag("js",new Date());gtag("config","G-68QB02B4QV");document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest(\'a[href*="wa.me"],a[href^="tel:"]\');if(a)gtag("event",a.href.indexOf("wa.me")>-1?"clic_whatsapp":"clic_llamada",{pagina:location.pathname});});</script><!-- End Google Analytics -->'
BEACON = GA + chr(10) + ('<!-- Cloudflare Web Analytics --><script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
          'data-cf-beacon=\'{"token": "47224f9db6ad4e2fa528f2a79a824144"}\'></script><!-- End Cloudflare Web Analytics -->')
WA = "https://wa.me/523313470335?text="
T = {
    "es": dict(nav=[("/#cirugias", "Cirugías"), ("/costo-de-cirugia/", "Costos"), ("/seguros/", "Seguros"), ("/preguntas-frecuentes/", "Preguntas")],
               otro="EN", otro_lbl="English version", sub="Cirujano General · Puerto Vallarta",
               wa=WA + "Hola%2C%20quiero%20agendar%20una%20valoraci%C3%B3n", wa_lbl="Escribir por WhatsApp",
               cierre="¿Quiere que revise su caso?", cierre_p="La consulta de valoración cuesta $800 MXN. Le explico si necesita cirugía, cómo sería y cuánto costaría.",
               cita="Pedir cita por WhatsApp", llamar="Llamar · 33 3971 8620",
               dir="<b>Healthcare by the Sea</b> · De Los Tules 168-10, Jardines de Las Gaviotas, Puerto Vallarta<br>Lunes a jueves 14:00–17:00 y 19:00–20:00 · Viernes 14:00–20:00 · Urgencias a cualquier hora",
               legal="Médico cirujano, Universidad de Guadalajara · Céd. prof. 12375155. Cirugía General, Universidad Autónoma de Nayarit · Céd. esp. 14384667. Certificado por el Consejo Mexicano de Cirugía General. Aviso de publicidad COFEPRIS 2614082002A00062.",
               pie=[("/", "Inicio"), ("/cirugia-de-vesicula/", "Vesícula"), ("/cirugia-de-hernia/", "Hernia"), ("/seguros/", "Seguros"),
                    ("/costo-de-cirugia/", "Costos"), ("/credenciales/", "Credenciales"), ("/preguntas-frecuentes/", "Preguntas"), ("/aviso-de-privacidad/", "Aviso de privacidad")],
               mas="Más páginas", ppal="Principal", logo="Logotipo JV del Dr. Jason Valdivia"),
    "en": dict(nav=[("/en/#cirugias", "Surgeries"), ("/surgery-cost-puerto-vallarta/", "Cost"), ("/insurance-puerto-vallarta/", "Insurance"), ("/faq-puerto-vallarta/", "FAQ")],
               otro="ES", otro_lbl="Versión en español", sub="General Surgeon · Puerto Vallarta",
               wa=WA + "Hi%2C%20I%27d%20like%20to%20book%20a%20consultation", wa_lbl="Message on WhatsApp",
               cierre="Would you like me to review your case?", cierre_p="The consultation costs $800 MXN. I'll tell you whether you need surgery, how it would be done and what it would cost.",
               cita="Book on WhatsApp", llamar="Call · +52 33 3971 8620",
               dir="<b>Healthcare by the Sea</b> · De Los Tules 168-10, Jardines de Las Gaviotas, Puerto Vallarta<br>Monday–Thursday 2–5 pm and 7–8 pm · Friday 2–8 pm · Emergencies at any hour",
               legal="Physician and surgeon, University of Guadalajara · Prof. license 12375155. General Surgery, Autonomous University of Nayarit · Specialty license 14384667. Board certified by the Mexican Council of General Surgery. COFEPRIS advertising notice 2614082002A00062.",
               pie=[("/en/", "Home"), ("/gallbladder-surgery/", "Gallbladder"), ("/hernia-surgery-puerto-vallarta/", "Hernia"), ("/insurance-puerto-vallarta/", "Insurance"),
                    ("/surgery-cost-puerto-vallarta/", "Cost"), ("/credentials-puerto-vallarta/", "Credentials"), ("/faq-puerto-vallarta/", "FAQ"), ("/aviso-de-privacidad/", "Privacy notice")],
               mas="More pages", ppal="Main", logo="JV logo of Dr. Jason Valdivia"),
}

PROSA_CSS = """
body{background:var(--crema)}
.art-cab{background:radial-gradient(120% 90% at 85% 0%,#1d4a68 0%,var(--navy) 45%,var(--navy-d) 100%);color:var(--durazno);padding:calc(66px + env(safe-area-inset-top,0px) + 48px) 0 56px}
.art-cab .prosa{color:inherit}
.art-cab h1{font-size:clamp(2rem,4.6vw,3.2rem);color:#fff;margin:.35rem 0 1rem}
.art-cab p{color:rgba(253,240,234,.82);font-size:1.08rem}
.art-cab a{color:var(--celeste)}
.art-cab .migas a,.art-cab .migas{color:rgba(253,240,234,.6)}
.prosa{max-width:760px;margin:0 auto;padding-left:max(20px,env(safe-area-inset-left,0px));padding-right:max(20px,env(safe-area-inset-right,0px));color:var(--tinta)}
.art-cuerpo{padding:56px 0 72px}
.prosa h2{font-size:clamp(1.45rem,2.6vw,1.9rem);color:var(--navy);margin:2.4rem 0 .8rem}
.prosa h3{font-family:var(--sans);font-size:1.05rem;font-weight:600;color:var(--navy);margin:1.5rem 0 .4rem}
.prosa p{margin:0 0 1rem}
.prosa ul,.prosa ol{padding-left:1.25rem;margin:0 0 1.2rem}
.prosa li{margin:.35rem 0}
.prosa a{color:#2f6690}
.prosa strong,.prosa b{color:var(--navy)}
.art-cab strong,.art-cab b{color:#fff}
.migas{font-size:.78rem;letter-spacing:.06em;margin-bottom:.6rem}
.migas a{text-decoration:none}
.kicker,.pre-kicker{color:var(--azul)}
.art-cab .kicker,.art-cab .pre-kicker{color:var(--celeste)}
.boton,.pre-boton{display:inline-flex;align-items:center;gap:8px;background:var(--navy);color:var(--durazno)!important;text-decoration:none;padding:.75rem 1.3rem;border-radius:999px;font-weight:600;margin:.3rem .4rem .3rem 0}
.art-cab .boton,.art-cab .pre-boton{background:rgba(253,240,234,.1);border:1px solid rgba(253,240,234,.3)}
.pre-wa,.boton[href*="wa.me"]{background:var(--wa)!important;color:#06331a!important;border:0!important}
.nota,.pre-nota{text-align:left;background:#fff;border:1px solid var(--linea);border-left:4px solid var(--azul);padding:1rem 1.2rem;border-radius:0 14px 14px 0;margin:1.4rem 0}
.rejilla{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:10px;margin:0 0 1.4rem}
.tarjeta{background:#fff;border:1px solid var(--linea);border-radius:14px;padding:.85rem 1rem;font-weight:500}
.tabla{overflow-x:auto;margin:0 0 1.4rem;border:1px solid var(--linea);border-radius:14px;background:#fff}
.prosa table{border-collapse:collapse;width:100%;min-width:520px;font-size:.95rem}
.prosa th,.prosa td{padding:.7rem .9rem;border-bottom:1px solid var(--linea);text-align:left;vertical-align:top}
.prosa th{background:var(--durazno);color:var(--navy);font-weight:600}
.prosa tr:last-child td{border-bottom:0}
.pre-otros{columns:2;gap:1.4rem}
.prosa details{background:#fff;border:1px solid var(--linea);border-radius:14px;padding:.9rem 1.1rem;margin:.6rem 0}
.prosa summary{font-weight:600;color:var(--navy);cursor:pointer}
.prosa img{border-radius:14px}
.art-cierre{background:var(--navy-d);color:var(--durazno);padding:64px 0 28px}
.art-cierre h2{color:#fff;font-size:clamp(1.6rem,3vw,2.2rem);margin-bottom:.6rem}
.art-cierre p{color:rgba(253,240,234,.78);max-width:620px}
.art-cierre .acciones{display:flex;flex-wrap:wrap;gap:12px;margin:22px 0}
.art-cierre .datos-c{font-size:.9rem;color:rgba(253,240,234,.66);line-height:1.7}
.art-cierre .datos-c b{color:var(--durazno)}
@media (max-width:640px){.pre-otros{columns:1}}
"""


# Correcciones de texto sobre lo publicado en main (indicación del Dr., 29-nov-2026):
# lo que no incluyen los honorarios se dice «No incluye: …», nunca «se cotiza aparte».
REEMPLAZOS = [
    (" El hospital se cotiza aparte. Valoración $800.", " No incluye el hospital. Valoración $800."),
    (" El hospital se cotiza aparte y se entrega por escrito antes de programar.", " No incluyen el hospital, cuya cotización se entrega por escrito antes de programar."),
    ("y lo que cobra el hospital, que se cotiza aparte.", "y lo que cobra el hospital, que no está incluido en los honorarios."),
    ("Lo que se cotiza aparte: el hospital", "No incluye: el hospital"),
    (" Hospital quoted separately. Consultation $800 MXN.", " Hospital not included. Consultation $800 MXN."),
    ("and the hospital's charges, quoted\n  separately.", "and the hospital's charges, which are not included in the fees."),
    ("What is quoted separately: the hospital", "Not included: the hospital"),
    (" El hospital (quirófano, material y estancia) se cotiza aparte, porque cambia entre hospitales y según la habitación:",
     " No incluyen el hospital (quirófano, material y estancia), porque cambia entre hospitales y según la habitación:"),
    (" El hospital (quirófano, material y estancia) se cotiza aparte:", " No incluyen el hospital (quirófano, material y estancia):"),
    (" The hospital (operating room, supplies and stay) is quoted separately, because it varies between hospitals and with the room:",
     " They do not include the hospital (operating room, supplies and stay), because it varies between hospitals and with the room:"),
    (" The hospital (operating room, supplies and stay) is quoted separately:", " They do not include the hospital (operating room, supplies and stay):"),
]


def git_main(p):
    return subprocess.run(["git", "show", f"main:{p}"], capture_output=True, check=True).stdout.decode("utf-8")


def bloque(s, inicio):
    """Contenido interior del <div ...> que empieza en `inicio` (balanceando divs)."""
    i = s.index(">", inicio) + 1
    prof, j = 1, i
    for m in re.finditer(r"<(/?)div\b", s[i:]):
        prof += -1 if m.group(1) else 1
        if prof == 0:
            return s[i: i + m.start()]
    raise ValueError("div sin cerrar")


def contenido(viejo):
    cuerpo = viejo[viejo.index("<body"):]
    m = re.search(r'<div class="pre-estatico">', cuerpo)
    if m:
        return bloque(cuerpo, m.start())
    m = re.search(r'<div class="env">', cuerpo)
    if m:
        return bloque(cuerpo, m.start())
    h = re.search(r"<header>(.*?)</header>", cuerpo, re.S)
    mn = re.search(r"<main>(.*?)</main>", cuerpo, re.S)
    if h and mn:
        return h.group(1) + "\n" + mn.group(1)
    raise ValueError("no encontré el contenido")


def partir(html):
    """Encabezado (migas, kicker, h1, párrafo de entrada y fila de botones) y cuerpo."""
    h1 = re.search(r"</h1>", html)
    if not h1:
        return "", html
    corte, n = h1.end(), 0
    while n < 3:
        m = re.match(r"\s*<p(?:\s[^>]*)?>.*?</p>", html[corte:], re.S)
        if not m:
            break
        if n >= 1 and "boton" not in m.group(0) and "pre-cta" not in m.group(0):
            break
        corte += m.end(); n += 1
    return html[:corte], html[corte:]


def limpia(c):
    c = re.sub(r"<nav class=\"(?:pre-migas|kicker)\"", '<nav class="migas"', c)
    c = re.sub(r"(<table\b.*?</table>)", r'<div class="tabla">\1</div>', c, flags=re.S)
    c = re.sub(r'\s(?:target="_blank"|rel="noopener")(?=[^>]*href="/)', "", c)
    return c


def cabeza(viejo):
    cab = viejo[viejo.index("<head>") + 6: viejo.index("</head>")]
    cab = re.sub(r"<style\b.*?</style>\s*", "", cab, flags=re.S)
    cab = re.sub(r'<script src="/support\.js"></script>\s*', "", cab)
    cab = re.sub(r'<link rel="(?:preconnect|dns-prefetch)"[^>]*>\s*', "", cab)
    cab = re.sub(r'<link[^>]*fonts\.googleapis[^>]*>\s*', "", cab)
    cab = re.sub(r'<meta (?:charset|name="viewport")[^>]*>\s*', "", cab)
    cab = re.sub(r"<script defer src=\"https://static\.cloudflareinsights[^<]*</script>\s*", "", cab)
    return cab.strip()


def base_nueva():
    s = io.open("cirugia-de-vesicula/index.html", encoding="utf-8").read()
    estilos = re.findall(r"<style>\n.*?</style>", s, re.S)[0]  # el CSS del diseño (colores, barra, botones, pie)
    sprite = re.search(r'<svg width="0" height="0".*?</svg>', s, re.S).group(0)
    # con-flota: en móvil, cuando sale el botón flotante se esconde el de la barra (no dos WhatsApp a la vez)
    # y el texto deja espacio abajo para que el flotante no lo tape (revisión de diseño 30-nov-2026)
    script_flota = ("<style>@media (max-width:860px){body.con-flota .nav-wa{display:none}body.con-flota{padding-bottom:88px}}</style>"
                    "<script>(function(){var f=document.querySelector('.flota');function v(){f.classList.toggle('oculto',scrollY<innerHeight*.5);"
                    "document.body.classList.toggle('con-flota',!f.classList.contains('oculto'))}"
                    "addEventListener('scroll',v,{passive:true});v();})();</script>")
    return estilos, sprite, script_flota


def arma(carpeta, estilos, sprite, script_flota):
    p = f"{carpeta}/index.html"
    viejo = git_main(p)
    lang = re.search(r'<html lang="([a-z]{2})', viejo).group(1)
    L = T["en" if lang == "en" else "es"]
    canon = re.search(r'<link rel="canonical" href="https://drjasonvaldivia\.com([^"]*)"', viejo).group(1)
    alt = [u for u in re.findall(r'<link rel="alternate" hreflang="(?:es|en)" href="https://drjasonvaldivia\.com([^"]*)"', viejo) if u != canon]
    otro = alt[0] if alt else ("/en/" if lang == "es" else "/")
    cab_txt, cuerpo = partir(limpia(contenido(viejo)))
    nav = "\n".join(f'      <li><a href="{u}">{t}</a></li>' for u, t in L["nav"])
    pie = "\n".join(f'          <a href="{u}">{t}</a>' for u, t in L["pie"])
    html = f"""<!doctype html>
<html lang="{'en' if lang == 'en' else 'es-MX'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{cabeza(viejo)}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&display=swap">
<style>:root{{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
{estilos}
<style>{PROSA_CSS}</style>
</head>
<body>
{sprite}
<nav class="nav" aria-label="{L['ppal']}">
  <div class="wrap">
    <a class="marca" href="{'/en/' if lang == 'en' else '/'}">
      <img src="/images/logo-crema.webp" alt="{L['logo']}">
      <span><b>Dr. Jason Valdivia</b><small>{L['sub']}</small></span>
    </a>
    <ul>
{nav}
    </ul>
    <div class="nav-der">
      <a class="idioma" href="{otro}" lang="{'es' if lang == 'en' else 'en'}" aria-label="{L['otro_lbl']}">{L['otro']}</a>
      <a class="btn btn-wa btn-sm nav-wa" href="{L['wa']}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>WhatsApp</a>
    </div>
  </div>
</nav>
<main>
<header class="art-cab"><div class="prosa">
{cab_txt.strip()}
</div></header>
<article class="art-cuerpo"><div class="prosa">
{cuerpo.strip()}
</div></article>
<footer class="art-cierre">
  <div class="wrap">
    <h2>{L['cierre']}</h2>
    <p>{L['cierre_p']}</p>
    <div class="acciones">
      <a class="btn btn-wa" href="{L['wa']}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>{L['cita']}</a>
      <a class="btn btn-line" href="tel:+523339718620">{L['llamar']}</a>
    </div>
    <div class="datos-c">{L['dir']}</div>
    <div class="pie">
      <div class="pie-marca">
        <a class="marca" href="{'/en/' if lang == 'en' else '/'}"><img src="/images/logo-crema.webp" alt="{L['logo']}"><span><b>Dr. Jason Alejandro Valdivia Nájar</b><small>{L['sub'].split(' · ')[0]}</small></span></a>
        <p class="legal">{L['legal']}</p>
      </div>
      <nav class="pie-links" aria-label="{L['mas']}">
{pie}
      </nav>
    </div>
  </div>
</footer>
</main>
<a class="flota oculto" href="{L['wa']}" target="_blank" rel="noopener" aria-label="{L['wa_lbl']}"><svg style="color:#fff"><use href="#wa"/></svg></a>
{script_flota}
{BEACON}
</body>
</html>
"""
    for a, b in REEMPLAZOS:
        html = html.replace(a, b)
    io.open(p, "w", encoding="utf-8", newline="\n").write(html)
    for resto in ("ProcedurePage.dc.html", "illus.png", "logo.png"):
        r = os.path.join(carpeta, resto)
        if os.path.exists(r) and resto not in html:
            os.remove(r)
    print(f"  /{carpeta}/  ({lang})")


if __name__ == "__main__":
    est = base_nueva()
    for d in sorted(os.listdir(".")):
        p = os.path.join(d, "index.html")
        if not os.path.isfile(p) or d in NO_TOCAR or d.startswith((".", "_", "herramientas")):
            continue
        actual = io.open(p, encoding="utf-8").read()
        if 'class="nav"' in actual and "Cloudflare" in actual and "support.js" not in actual and "art-cab" not in actual:
            continue  # ya es página del diseño nuevo (publicar.py)
        arma(d, *est)
