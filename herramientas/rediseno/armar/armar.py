"""Genera las páginas de procedimiento del prototipo con el mismo diseño que vesicula.html.
Uso: python armar.py hernia   (lee pag_hernia.py y esc_hernia.js; escribe ES y EN en ../prototipo)"""
import io, json, sys, importlib, urllib.parse, os

AQUI = os.path.dirname(os.path.abspath(__file__))
PROTO = os.path.join(AQUI, "..", "prototipo")
leer = lambda p: io.open(p, encoding="utf-8").read()
BASE = leer(os.path.join(PROTO, "vesicula.html"))
i_nav = BASE.index('<nav class="nav"')
i_flota = BASE.index('<a class="flota')
PRE, POST = BASE[:i_nav], BASE[i_flota:]
POST = POST[POST.index("\n") + 1:]  # quita la línea del botón flotante (se regenera)

WA = "https://wa.me/523313470335?text="
TEL = "tel:+523339718620"

COMUN = {
  "es": dict(lang="es-MX", inicio="Inicio", marca_small="Cirujano General · Puerto Vallarta", logo_alt="Logotipo JV del Dr. Jason Valdivia",
    menu=[("#sintomas", "Síntomas"), ("#cirugia", "La cirugía"), ("#recuperacion", "Recuperación"), ("#costo", "Costo"), ("#preguntas", "Preguntas")],
    idioma=("EN", "en", "English version"), btn_wa="Pedir cita por WhatsApp", btn_tel="Llamar · 33 3971 8620", tel_v="33 3971 8620",
    bajar="Deslice ↓", llamar_ya="Llamar ahora", urg_kicker="Urgencias quirúrgicas, a cualquier hora", vigencia="Precios vigentes hasta el 31 de marzo de 2027.",
    faq_kicker="Preguntas frecuentes", cierre_kicker="Valoración", foto_alt="Dr. Jason Valdivia en consulta con un paciente",
    direccion="<b>Healthcare by the Sea</b> · De Los Tules 168-10, Jardines de Las Gaviotas, Puerto Vallarta<br>\n            Lunes a jueves 14:00–17:00 y 19:00–20:00 · Viernes 14:00–20:00 · Urgencias a cualquier hora",
    pie_small="Cirujano General", logo_alt2="Logotipo JV", mas="Más páginas", flota="Escribir por WhatsApp", nav_aria="Principal",
    legal="Médico cirujano, Universidad de Guadalajara · Céd. prof. 12375155. Cirugía General, Universidad Autónoma de Nayarit · Céd. esp. 14384667. Certificado por el Consejo Mexicano de Cirugía General. Aviso de publicidad COFEPRIS 2614082002A00062.",
    home="index.html", titulo_pre="Prototipo · "),
  "en": dict(lang="en", inicio="Home", marca_small="General Surgeon · Puerto Vallarta", logo_alt="JV logo, Dr. Jason Valdivia",
    menu=[("#sintomas", "Symptoms"), ("#cirugia", "The surgery"), ("#recuperacion", "Recovery"), ("#costo", "Cost"), ("#preguntas", "FAQ")],
    idioma=("ES", "es", "Versión en español"), btn_wa="Book on WhatsApp", btn_tel="Call · +52 33 3971 8620", tel_v="+52 33 3971 8620",
    bajar="Scroll ↓", llamar_ya="Call now", urg_kicker="Surgical emergencies, any time", vigencia="Prices valid through March 31, 2027.",
    faq_kicker="Frequently asked questions", cierre_kicker="Consultation", foto_alt="Dr. Jason Valdivia with a patient at his office",
    direccion="<b>Healthcare by the Sea</b> · De Los Tules 168-10, Jardines de Las Gaviotas, Puerto Vallarta<br>\n            Monday to Thursday 2:00–5:00 pm and 7:00–8:00 pm · Friday 2:00–8:00 pm · Emergencies any time · English and Spanish",
    pie_small="General Surgeon", logo_alt2="JV logo", mas="More pages", flota="Message on WhatsApp", nav_aria="Main",
    legal="Medical degree, University of Guadalajara · Professional license (cédula) 12375155. General Surgery, Autonomous University of Nayarit · Specialty license 14384667. Certified by the Mexican Board of General Surgery. COFEPRIS advertising notice 2614082002A00062.",
    home="en.html", titulo_pre="Prototype · "),
}

def wa(txt): return WA + urllib.parse.quote(txt, safe="")
def btn_wa(url, txt, extra=""): return f'<a class="btn btn-wa{extra}" href="{url}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>{txt}</a>'
FUERA, BLANK, LANGES = ' class="fuera"', ' target="_blank" rel="noopener"', ' lang="es"'
D = lambda i: ["", " d1", " d2"][i % 3]

def pagina(c, k, archivo_otro, escena_js):
    L = COMUN[k]; wi, wc = wa(c["wa_info"]), wa(c["wa_cita"])
    h = []
    h.append(f'''<nav class="nav" aria-label="{L['nav_aria']}">
  <div class="wrap">
    <a class="marca" href="{L['home']}">
      <img src="img/logo-crema.webp" alt="{L['logo_alt']}">
      <span><b>Dr. Jason Valdivia</b><small>{L['marca_small']}</small></span>
    </a>
    <ul>
''' + "".join(f'      <li><a href="{a}">{b}</a></li>\n' for a, b in c.get("menu", L["menu"])) + f'''    </ul>
    <div class="nav-der">
      <a class="idioma" href="{archivo_otro}" lang="{L['idioma'][1]}" aria-label="{L['idioma'][2]}">{L['idioma'][0]}</a>
      {btn_wa(wi, "WhatsApp", " btn-sm nav-wa")}
    </div>
  </div>
</nav>

<main>
''')
    H = c["hero"]
    tags = "\n".join(f'          <span class="tag-a{" rojo" if r else ""}" data-k="{kk}">{lab}</span>' for kk, lab, r in c["tags"])
    esc = escena_js.replace("__PASOS__", json.dumps(c["pasos"], ensure_ascii=False))
    motor = leer(os.path.join(AQUI, "motor.js")).replace("__ESCENA__", esc)
    h.append(f'''
<!-- 1 · PORTADA -->
<section class="panel hero" id="inicio">
  <div class="cara"><div class="sombra"></div>
    <img class="marca-agua" src="img/logo-crema.webp" alt="">
    <div class="wrap grid">
      <div>
        <div class="migas rv"><a href="{L['home']}">{L['inicio']}</a> / {H['migas']}</div>
        <span class="kicker rv">{H['kicker']}</span>
        <h1 class="rv d1">{H['h1']}</h1>
        <p class="lista rv d2">{H['lead']}</p>
        <div class="acciones rv d3">
          {btn_wa(wi, L['btn_wa'])}
          <a class="btn btn-line" href="{TEL}">{L['btn_tel']}</a>
        </div>
        <ul class="chips rv d3">
''' + "".join(f"          <li>{x}</li>\n" for x in H["chips"]) + f'''        </ul>
      </div>
      <figure class="esquema anim rv d2" id="anim">
        <div class="lienzo"><canvas id="anim-c" aria-hidden="true"></canvas>
{tags}
        </div>
        <figcaption><b id="anim-n">1</b><span id="anim-t">{c['pasos'][0][1]}</span></figcaption>
      </figure>
      <script type="module">
{motor}
      </script>
    </div>
    <div class="bajar">{L['bajar']}</div>
  </div>
</section>
''')
    S = c["sintomas"]
    h.append(f'''
<!-- 2 · SÍNTOMAS -->
<section class="panel sintomas" id="sintomas">
  <div class="cara"><div class="sombra"></div>
    <div class="wrap">
      <div class="cab">
        <div class="kicker rv">{S['kicker']}</div>
        <h2 class="rv d1">{S['h2']}</h2>
        <p class="rv d2">{S['intro']}</p>
      </div>
      <ul class="lista-s">
''' + "".join(f'        <li class="rv{D(i)}"><b>{b}</b><span>{sp}</span></li>\n' for i, (b, sp) in enumerate(S["items"])) + f'''      </ul>
      <p class="aviso rv">{S['aviso']}</p>
    </div>
  </div>
</section>
''')
    Q = c["decision"]
    h.append(f'''
<!-- 3 · OPERAR O VIGILAR -->
<section class="panel decision" id="decision">
  <div class="cara"><div class="sombra"></div>
    <div class="wrap">
      <div class="cab">
        <div class="kicker rv">{Q['kicker']}</div>
        <h2 class="rv d1">{Q['h2']}</h2>
      </div>
      <div class="dos">
        <div class="col op rv">
          <h3>{Q['op_h']}</h3>
          <ul>
''' + "".join(f"            <li>{x}</li>\n" for x in Q["op"]) + f'''          </ul>
        </div>
        <div class="col vig rv d1">
          <h3>{Q['vig_h']}</h3>
          <ul>
''' + "".join(f"            <li>{x}</li>\n" for x in Q["vig"]) + f'''          </ul>
        </div>
      </div>
      <p class="nota-c rv">{Q['nota']}</p>
    </div>
  </div>
</section>
''')
    U = c["urgencia"]
    h.append(f'''
<!-- 4 · URGENCIAS -->
<section class="panel urgencia" id="urgencias">
  <div class="cara"><div class="sombra"></div>
    <div class="wrap urg-grid">
      <div>
        <div class="kicker rv">{U['kicker']}</div>
        <h2 class="rv d1">{U['h2']}</h2>
        <ul class="urg-lista">
''' + "".join(f'          <li class="rv{["", " d1", " d2", " d3"][i % 4]}">{x}</li>\n' for i, x in enumerate(U["items"])) + f'''        </ul>
      </div>
      <div class="urg-tel rv d2">
        <div class="kicker">{L['urg_kicker']}</div>
        <div class="v">{L['tel_v']}</div>
        <p>{U['p']}</p>
        <a class="btn btn-urg" href="{TEL}">{L['llamar_ya']}</a>
      </div>
    </div>
  </div>
</section>
''')
    C = c["cirugia"]
    h.append(f'''
<!-- 5 · LA CIRUGÍA -->
<section class="panel cirugia" id="cirugia">
  <div class="cara"><div class="sombra"></div>
    <div class="wrap">
      <div class="cab">
        <div class="kicker rv">{C['kicker']}</div>
        <h2 class="rv d1">{C['h2']}</h2>
        <p class="rv d2">{C['intro']}</p>
      </div>
      <ol class="pasos">
''' + "".join(f'        <li class="rv{D(i)}{" clave" if cl else ""}"><b>{b}</b><span>{sp}</span></li>\n' for i, (b, sp, cl) in enumerate(C["pasos"])) + f'''      </ol>
    </div>
  </div>
</section>
''')
    R = c["recuperacion"]
    h.append(f'''
<!-- 6 · RECUPERACIÓN -->
<section class="panel recuperacion" id="recuperacion">
  <div class="cara"><div class="sombra"></div>
    <div class="wrap">
      <div class="cab">
        <div class="kicker rv">{R['kicker']}</div>
        <h2 class="rv d1">{R['h2']}</h2>
      </div>
      <div class="tres">
''' + "".join(f'        <div class="rv{D(i)}"><h3>{a}</h3><p>{b}</p></div>\n' for i, (a, b) in enumerate(R["tres"])) + f'''      </div>
      <details class="riesgos rv">
        <summary>{R['riesgos_h']}</summary>
        <p>{R['riesgos']}</p>
      </details>
    </div>
  </div>
</section>
''')
    K = c["costo"]
    h.append(f'''
<!-- 7 · COSTO -->
<section class="panel costo" id="costo">
  <div class="cara"><div class="sombra"></div>
    <div class="wrap costo-grid">
      <div class="tarjeta-p rv">
        <div class="e">{K['e']}</div>
        {f'<div class="cifra">{"<small>" + K["desde"] + "</small><br>" if K["desde"] else ""}{K["cifra"]} <small>MXN</small></div>' if K["cifra"].startswith("$") else f'<div class="cifra" style="font-size:clamp(1.6rem,3vw,2.1rem);line-height:1.15">{K["cifra"]}</div>'}
        <ul>
''' + "".join(f'          <li>{x}</li>\n' for x, f in K["items"] if not f) + f'          <li class="no-inc">{K["no_inc"]}</li>\n' + "".join(f'          <li{FUERA}>{x}</li>\n' for x, f in K["items"] if f) + f'''        </ul>
      </div>
      <div>
        <div class="kicker rv">{K['kicker']}</div>
        <h2 class="rv d1">{K['h2']}</h2>
''' + "".join(f'        <p class="rv d2">{x}</p>\n' for x in K["ps"]) + f'''        <p class="rv d3" style="font-size:.86rem">{L['vigencia']}</p>
        <div class="acciones-r rv d3">{btn_wa(wc, K['boton'])}</div>
      </div>
    </div>
  </div>
</section>
''')
    F = c["faq"]
    h.append(f'''
<!-- 8 · PREGUNTAS -->
<section class="panel preguntas" id="preguntas">
  <div class="cara"><div class="sombra"></div>
    <div class="wrap estrecho">
      <div class="cab">
        <div class="kicker rv">{L['faq_kicker']}</div>
        <h2 class="rv d1">{F['h2']}</h2>
      </div>
      <div class="faq rv">
''' + "".join(f'        <details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>\n' for i, (q, a) in enumerate(F["items"])) + f'''      </div>
    </div>
  </div>
</section>
''')
    Z = c["cierre"]
    h.append(f'''
<!-- 9 · CIERRE -->
<section class="panel cierre" id="contacto">
  <div class="cara">
    <div class="wrap">
      <div class="cierre-grid">
        <img class="rv" src="img/consulta.webp" alt="{L['foto_alt']}" loading="lazy">
        <div>
          <div class="kicker rv">{L['cierre_kicker']}</div>
          <h2 class="rv d1">{Z['h2']}</h2>
          <p class="rv d2">{Z['p']}</p>
          <div class="acciones rv d3">
            {btn_wa(wc, L['btn_wa'])}
            <a class="btn btn-line" href="{TEL}">{L['btn_tel']}</a>
          </div>
          <div class="datos-c rv">
            {L['direccion']}
          </div>
        </div>
      </div>
      <div class="pie">
        <div class="pie-marca">
          <a class="marca" href="{L['home']}"><img src="img/logo-crema.webp" alt="{L['logo_alt2']}"><span><b>Dr. Jason Alejandro Valdivia Nájar</b><small>{L['pie_small']}</small></span></a>
          <p class="legal">{L['legal']}</p>
        </div>
        <nav class="pie-links" aria-label="{L['mas']}">
          <a href="{L['home']}">{L['inicio']}</a>
''' + "".join(f'          <a href="{u}"{BLANK if u.startswith("http") else ""}{LANGES if es else ""}>{t}</a>\n' for t, u, es in c["pie"]) + f'''        </nav>
      </div>
    </div>
  </div>
</section>

</main>

<a class="flota oculto" href="{wi}" target="_blank" rel="noopener" aria-label="{L['flota']}"><svg style="color:#fff"><use href="#wa"/></svg></a>
''')
    pre = PRE.replace('<html lang="es-MX">', f'<html lang="{L["lang"]}">').replace("<title>Prototipo · Cirugía de vesícula</title>", f"<title>{L['titulo_pre']}{c['titulo']}</title>")
    return pre + "".join(h) + POST

if __name__ == "__main__":
    nombre = sys.argv[1]
    sys.path.insert(0, AQUI)
    m = importlib.import_module("pag_" + nombre)
    esc = leer(os.path.join(AQUI, f"esc_{nombre}.js"))
    for k, otro in (("es", "en"), ("en", "es")):
        html = pagina(m.PAG[k], k, m.ARCHIVO[otro], esc)
        io.open(os.path.join(PROTO, m.ARCHIVO[k]), "w", encoding="utf-8", newline="\n").write(html)
        print("escrito", m.ARCHIVO[k], len(html))
