# -*- coding: utf-8 -*-
"""Enlace a la guía para extranjeros en el pie (pie-links) de cada página, en su idioma.

Lo usan publicar.py, pasos/pasos.py y guias/guias.py al escribir cada página. Idempotente.
"""
import re

ENLACE_PIE = {"en": ("/surgery-in-vallarta/", "Visitor guide"), "es": ("/cirugia-en-vallarta/", "Guía para extranjeros")}


def pie_guias(html):
    m = re.search(r'<html lang="([a-z]{2})', html)
    lang = "en" if m and m.group(1) == "en" else "es"
    u, t = ENLACE_PIE[lang]

    def pon(mm):
        bloque = mm.group(0)
        if u in bloque:
            return bloque
        return bloque.replace("</nav>", f'          <a href="{u}">{t}</a>\n        </nav>', 1)

    return re.sub(r'<nav class="pie-links"[^>]*>.*?</nav>', pon, html, count=1, flags=re.S)
