# -*- coding: utf-8 -*-
"""Inserta en las páginas de tratamiento la guía ampliada, preguntas extra, títulos y textos alternativos.
Idempotente: se puede ejecutar las veces que haga falta.   python src/guias.py"""
import os, re, html, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "src")); os.chdir(ROOT)
from guias_data import GUIAS, TITULOS
E_ = html.escape

def nombre(s): return html.unescape(re.search(r'<nav class="crumbs".*?<span>(.*?)</span></nav>', s, re.S).group(1)).strip()

def guia_html(n, g):
    arts = "".join(f'<article class="guia-b reveal"><h3>{E_(t)}</h3><p>{E_(p)}</p></article>' for t, p in g["bloques"])
    return (f'<!--guia--><section class="sec alt" id="guia"><div class="wrap"><div class="head reveal"><p class="eyebrow">Guía completa</p>'
            f'<h2>{E_(n)} en Huelva <span class="script">todo lo que debes saber</span></h2><p class="lead2">{E_(g["intro"])}</p></div>'
            f'<div class="guia">{arts}</div></div></section><!--/guia-->\n')

def faqs_html(fs):
    return "<!--faqx-->" + "".join(f'<div class="faq reveal"><button class="faq-q" aria-expanded="false"><span>{E_(q)}</span><i>+</i></button><div class="faq-a"><div><p>{E_(a)}</p></div></div></div>' for q, a in fs) + "<!--/faqx-->"

def procesar(slug):
    f = slug + ".html"; s = open(f, encoding="utf-8").read(); o = s; n = nombre(s)
    g = GUIAS.get(slug)
    if g:
        s = re.sub(r"<!--guia-->.*?<!--/guia-->\n?", "", s, flags=re.S)
        s = re.sub(r"<!--faqx-->.*?<!--/faqx-->", "", s, flags=re.S)
        i = s.index('<section class="sec tint" id="faq">')
        s = s[:i] + guia_html(n, g) + s[i:]
        a = s.index('id="faq"'); b = s.index("</section>", a)
        last = s.rindex('</p></div></div></div>', a, b) + len('</p></div></div></div>')
        s = s[:last] + faqs_html(g["faqs"]) + s[last:]
        if 'href="#guia"' not in s:
            s = s.replace('<a href="#faq">', '<a href="#guia">Guía</a><a href="#faq">', 1)
    t = TITULOS.get(slug)
    if t:
        s = re.sub(r"<title>.*?</title>", f"<title>{E_(t, quote=False)}</title>", s, count=1)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*"', lambda m: m.group(1) + E_(t) + '"', s, count=1)
        s = re.sub(r'(<meta name="twitter:title" content=")[^"]*"', lambda m: m.group(1) + E_(t) + '"', s, count=1)
    # textos alternativos descriptivos (fotos del propio tratamiento y tarjetas relacionadas)
    variantes = [f"{n} en Huelva · Estética Avanzada Saori", f"Sesión de {n} en nuestro centro de Huelva", f"Resultado del tratamiento de {n}"]
    k = [0]
    def alt(m):
        tag, a = m.group(0), html.unescape(m.group(1))
        pre = s2[max(0, m.start() - 90):m.start()]
        if 'class="card tilt"' in pre: return tag.replace(f'alt="{m.group(1)}"', f'alt="{E_("Tratamiento de " + a + " en Huelva")}"')
        if a == n:
            v = variantes[min(k[0], 2)]; k[0] += 1
            return tag.replace(f'alt="{m.group(1)}"', f'alt="{E_(v)}"')
        return tag
    s2 = s
    s = re.sub(r'<img[^>]*?alt="([^"]+)"[^>]*>', alt, s)
    if s != o:
        open(f, "w", encoding="utf-8", newline="\n").write(s); return True

SLUGS = sorted(set(GUIAS) | set(TITULOS))
print("páginas actualizadas:", sum(1 for x in SLUGS if procesar(x)))
c = open("site.css", encoding="utf-8").read()
if ".guia{" not in c:
    c += ("\n/* guía ampliada de cada tratamiento */\n.guia{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px;margin-top:8px}"
          ".guia-b{background:#fff;border-radius:24px;padding:30px 32px;box-shadow:var(--shadow)}"
          ".guia-b h3{font-size:1.45rem;margin-bottom:10px;color:var(--violet)}"
          ".guia-b p{font-size:.95rem;line-height:1.75;color:var(--muted)}"
          "@media(max-width:820px){.guia{grid-template-columns:1fr}.guia-b{padding:24px 22px}}\n")
    open("site.css", "w", encoding="utf-8", newline="\n").write(c); print("css añadido")
