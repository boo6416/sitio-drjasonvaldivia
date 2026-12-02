# -*- coding: utf-8 -*-
"""Enlace a la guía para extranjeros en el pie (pie-links) de cada página, en su idioma.

Lo usan publicar.py, pasos/pasos.py y guias/guias.py al escribir cada página. Idempotente.
"""
import re

ENLACE_PIE = {"en": ("/surgery-in-vallarta/", "Visitor guide"), "es": ("/cirugia-en-vallarta/", "Guía para extranjeros")}


PISO_LETRA = ('<style id="piso-letra">/* Piso de 16 px para el texto de lectura: pacientes de 40 a 65+ '
              '(HHS Health Literacy Online 3.3; NN/g, usabilidad para mayores de 65). No toca pie, migas ni avisos legales. */'
              ':is(p,li,td,th,dd,small,.precio,.datos-c,li span,.precio span,.todas a span,figcaption span):not(footer *):not(.legal):not(.migas):not(.migas *)'
              '{font-size:max(1rem,1em)!important}</style>')


def piso_letra(html):
    if 'id="piso-letra"' in html:
        return re.sub(r'<style id="piso-letra">.*?</style>', lambda m: PISO_LETRA, html, count=1, flags=re.S)
    if "</head>" not in html:
        return html
    return html.replace("</head>", PISO_LETRA + "\n</head>", 1)


def pie_guias(html):
    html = piso_letra(html)
    m = re.search(r'<html lang="([a-z]{2})', html)
    lang = "en" if m and m.group(1) == "en" else "es"
    u, t = ENLACE_PIE[lang]

    def pon(mm):
        bloque = mm.group(0)
        if u in bloque:
            return bloque
        return bloque.replace("</nav>", f'          <a href="{u}">{t}</a>\n        </nav>', 1)

    return re.sub(r'<nav class="pie-links"[^>]*>.*?</nav>', pon, html, count=1, flags=re.S)
