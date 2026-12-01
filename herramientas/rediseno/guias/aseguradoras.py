# -*- coding: utf-8 -*-
"""Logotipos de aseguradoras (los mismos que publica el hospital donde trabaja).

En el contenido se escribe el marcador <!--ASEGURADORAS--> y guias.py lo cambia por la rejilla.
En inglés van primero las de EE. UU./Canadá y las de asistencia en viaje; en español, las mexicanas.
"""
MX = [("gnp", "GNP Seguros"), ("axa", "AXA"), ("seguros-monterrey", "Seguros Monterrey New York Life"), ("metlife", "MetLife"),
      ("banorte", "Seguros Banorte"), ("bbva", "BBVA Seguros"), ("bupa", "Bupa"), ("allianz", "Allianz"),
      ("inbursa", "Inbursa Seguros"), ("mapfre", "Mapfre"), ("sura", "Seguros SURA"), ("zurich", "Zurich"),
      ("hdi", "HDI Seguros"), ("seguros-atlas", "Seguros Atlas"), ("seguros-bx", "Seguros BX+"), ("chubb", "Chubb"),
      ("aig", "AIG"), ("afirme", "Seguros Afirme")]
INTL = [("bluecross-blueshield", "Blue Cross Blue Shield"), ("geoblue", "GeoBlue"), ("canada-life", "Canada Life"),
        ("tugo", "TuGo"), ("global-excel", "Global Excel"), ("can-assistance", "CanAssistance"),
        ("world-travel-protection", "World Travel Protection"), ("md-abroad", "MD Abroad"), ("tourmed", "TourMed"),
        ("trident", "Trident Global Assistance"), ("assistel", "Assistel"), ("falck", "Falck"), ("logimedex", "Logimedex")]

CSS = (".prosa .aseg,.aseg{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:8px;margin:18px 0 10px;padding:0;list-style:none}"
       ".prosa .aseg li,.aseg li{margin:0;min-width:0;overflow:hidden;background:#fff;border:1px solid var(--linea);border-radius:12px;padding:10px 12px;display:flex;align-items:center;justify-content:center;aspect-ratio:2/1}"
       ".aseg img{display:block;width:100%;height:100%;object-fit:contain}"
       ".aseg-nota{font-size:.95em;color:var(--gris)}")

NOTA = {"en": "And all other national and international insurers. Bring your policy details to the consultation.",
        "es": "Y todas las demás aseguradoras nacionales e internacionales. Traiga los datos de su póliza a la consulta."}


def rejilla(lang):
    orden = INTL + MX if lang == "en" else MX + INTL
    items = "".join(f'<li><img src="/images/aseguradoras/{a}.webp" alt="{n}" loading="lazy" decoding="async"></li>'
                    for a, n in orden)
    return f'<ul class="aseg">{items}</ul><p class="aseg-nota">{NOTA[lang]}</p>'
