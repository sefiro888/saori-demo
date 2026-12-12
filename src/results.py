# -*- coding: utf-8 -*-
"""Casos de antes y después por tratamiento (tarjetas que se giran).

Para añadir un caso: guarda assets/<clave>-antes.jpg y assets/<clave>-despues.jpg
y añade una línea (clave, etiqueta, texto, object-position) al tratamiento.
"""
import html

E = html.escape

RESULTS = {
    "hifu": {
        "ratio": "4/3",
        "text": "Pulsa cada tarjeta para darle la vuelta y comparar. Casos reales de HIFU en Saori; los resultados varían según cada persona.",
        "cases": [
            ("abdomen4", "Abdomen", "HIFU abdominal: piel más tensa y contorno más marcado.", "50% 50%"),
            ("perfil", "Perfil", "HIFU en el perfil: línea de la mandíbula más definida.", "30% 50%"),
            ("cuello2", "Papada y cuello", "HIFU en papada y cuello: efecto lifting y piel más firme.", "50% 40%"),
            ("papada", "Papada de perfil", "Óvalo más definido y cuello más firme.", "40% 50%"),
            ("abdomen6", "Abdomen con flacidez", "Piel más tensa y firme.", "50% 50%"),
            ("abdomen7", "Abdomen", "Menos flacidez y contorno más definido.", "50% 50%"),
            ("abdomen5", "Abdomen", "Piel más lisa, tensa y uniforme.", "50% 50%"),
            ("ojos", "Contorno de ojos", "Bolsas y arrugas más suaves, mirada más descansada.", "50% 50%", "16/9"),
        ],
    },
    "radiofrecuencia-fraccionada": {
        "ratio": "4/5",
        "tall": True,
        "text": "Pulsa cada tarjeta para darle la vuelta y comparar. Casos reales de acné tratados en Saori; los resultados varían según cada persona.",
        "cases": [
            ("acne1", "Acné en mentón", "Menos marcas y rojeces en la zona del mentón y la barbilla.", "50% 55%", "460/817"),
            ("acne2", "Acné en mejilla", "Piel más calmada, uniforme y con menos marcas.", "50% 50%", "456/932"),
            ("acne3", "Acné en pómulo", "Textura más lisa y tono más homogéneo.", "50% 45%", "453/932"),
        ],
    },
}


def results_section(slug):
    r = RESULTS.get(slug)
    if not r:
        return ""
    figs = ""
    for case in r["cases"]:
        k, t, c, pos = case[:4]
        ratio = case[4] if len(case) > 4 else r["ratio"]
        figs += (
            f'<figure class="reveal"><button type="button" class="flip" aria-pressed="false" '
            f'aria-label="{E(t)}: pulsa para girar la tarjeta y ver el antes y el después">'
            f'<span class="flip-in" style="aspect-ratio:{ratio}">'
            f'<span class="face front"><img src="assets/{k}-antes.jpg" alt="{E(t)} antes del tratamiento" loading="lazy" style="object-position:{pos}">'
            f'<em class="tag">Antes</em><i class="hint">↻ Pulsa para ver el después</i></span>'
            f'<span class="face back"><img src="assets/{k}-despues.jpg" alt="{E(t)} después del tratamiento" loading="lazy" style="object-position:{pos}">'
            f'<em class="tag after">Después</em><i class="hint">↻ Pulsa para ver el antes</i></span>'
            f'</span></button><figcaption>{E(c)}</figcaption></figure>\n'
        )
    return (
        '<section class="sec alt" id="resultados"><div class="wrap">\n'
        '  <div class="head reveal"><p class="eyebrow">Resultados reales</p><h2>Antes <span class="script">&amp; después</span></h2>'
        f'<p class="lead2">{E(r["text"])}</p></div>\n'
        f'  <div class="hifu-res{" tall" if r.get("tall") else ""}">\n{figs}  </div>\n</div></section>\n'
    )
