# -*- coding: utf-8 -*-
"""Ordena los encabezados (h1/h2/h3) para SEO sin cambiar el diseño. Idempotente.  python src/headings.py"""
import re, glob, html, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
LEGALES = {"aviso-legal.html", "politica-de-privacidad.html", "politica-de-cookies.html"}
SR = '<span class="sr-only" data-h>{}</span>'

# título visible -> texto que se añade solo para buscadores y lectores de pantalla ({n} = nombre del tratamiento)
SUFIJOS = {
    "Beneficios visibles": " de {n}", "Cómo es tu sesión": " de {n}", "Cuidados y precauciones": " de {n}",
    "Preguntas frecuentes": " sobre {n}", "Ideal para": " quienes eligen {n}", "Precios por zonas": " de {n}",
    "Antes & después": " de {n}", "Precios": " de {n}",
}

def plano(x): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip()

def procesar(f):
    s = open(f, encoding="utf-8").read(); o = s
    # 1) h2 genéricos de los tratamientos: añadir el nombre (texto oculto)
    if f not in LEGALES and f not in ("index.html", "404.html"):
        n = html.unescape(re.search(r'<nav class="crumbs".*?<span>(.*?)</span></nav>', s, re.S).group(1)).strip()
        def h2(m):
            cuerpo = m.group(1)
            if "data-h" in cuerpo: return m.group(0)
            suf = SUFIJOS.get(plano(cuerpo))
            return f"<h2{m.group(0)[3:m.group(0).index('>')]}>{cuerpo}{SR.format(suf.format(n=n))}</h2>" if suf else m.group(0)
        s = re.sub(r"<h2[^>]*>(.*?)</h2>", h2, s, flags=re.S)
    # 2) h1 de la portada: decir qué es y dónde está
    if f == "index.html" and "data-h" not in re.search(r"<h1[^>]*>.*?</h1>", s, re.S).group(0):
        s = re.sub(r"(<h1[^>]*>.*?)(</h1>)", lambda m: m.group(1) + SR.format(" · centro de estética avanzada en Huelva") + m.group(2), s, count=1, flags=re.S)
    # 3) h4 sueltos (menú y pie) -> sin saltos de nivel
    s = re.sub(r'(<div class="mcol">)<h4>(.*?)</h4>', r'\1<p class="mh">\2</p>', s)
    a, b = s.find("<footer"), s.find("</footer>")
    if a != -1 and b != -1:
        s = s[:a] + re.sub(r"<h4>(.*?)</h4>", r"<h3>\1</h3>", s[a:b]) + s[b:]
    if s != o:
        open(f, "w", encoding="utf-8", newline="\n").write(s); return True

n = sum(1 for f in sorted(glob.glob("*.html")) if f != "404.html" and not f.startswith("google") and procesar(f))
print("páginas ajustadas:", n)

# CSS: los nuevos elementos se ven igual que los h4 de antes
c = open("site.css", encoding="utf-8").read()
if ".mcol .mh" not in c:
    c = c.replace(".mcol h4{", ".mcol h4,.mcol .mh{", 1).replace(".footer h4{", ".footer h4,.footer h3{", 1)
    open("site.css", "w", encoding="utf-8", newline="\n").write(c); print("css actualizado")
# fuente de la plantilla
b = open("src/build.py", encoding="utf-8").read()
b2 = b.replace("""<div class="mcol"><h4>{E(title)}</h4>""", """<div class="mcol"><p class="mh">{E(title)}</p>""").replace("""f'<div><h4>{E(title)}</h4>'""", """f'<div><h3>{E(title)}</h3>'""").replace("<div><h4>Visítanos</h4>", "<div><h3>Visítanos</h3>")
if b2 != b: open("src/build.py", "w", encoding="utf-8", newline="\n").write(b2); print("build.py actualizado")
