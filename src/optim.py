# -*- coding: utf-8 -*-
"""Velocidad: crea copias .webp de las fotos usadas en <img>, las usa en el HTML (los .jpg se conservan
para redes sociales y scripts) y declara width/height para evitar saltos al cargar. Idempotente.
python src/optim.py"""
import os, re, glob
from PIL import Image
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); os.chdir(ROOT)
ahorro = [0, 0]; dims = {}
def webp_de(src):
    if not re.search(r"\.(jpe?g|png)$", src, re.I) or not src.startswith("assets/") or "/og/" in src: return None
    if os.path.basename(src).startswith(("favicon", "apple-touch")): return None
    w = re.sub(r"\.(jpe?g|png)$", ".webp", src, flags=re.I)
    if not os.path.exists(w) or os.path.getmtime(w) < os.path.getmtime(src):
        im = Image.open(src); im.load()
        im = im.convert("RGBA") if im.mode in ("P", "LA", "RGBA") else im.convert("RGB")
        im.save(w, "WEBP", quality=80, method=6)
    a, b = os.path.getsize(src), os.path.getsize(w)
    if b >= a * 0.92: return None          # si no compensa, se queda el original
    return w
def tam(p):
    if p not in dims: dims[p] = Image.open(p).size
    return dims[p]
usados = set(); cambios = 0
for f in sorted(glob.glob("*.html")):
    s = open(f, encoding="utf-8").read(); o = s
    def img(m):
        tag = m.group(0); sm = re.search(r'src="([^"?]+)(\?[^"]*)?"', tag)
        if not sm: return tag
        src, q = sm.group(1), sm.group(2) or ""
        if not os.path.exists(src): return tag
        w = webp_de(src)
        real = src
        if w:
            tag = tag.replace(sm.group(0), f'src="{w}{q}"'); usados.add((src, w)); real = w
        if " width=" not in tag and " height=" not in tag:
            W, H = tam(real); tag = tag.replace("<img ", f'<img width="{W}" height="{H}" ', 1)
        return tag
    s = re.sub(r"<img\b[^>]*>", img, s)
    if s != o: open(f, "w", encoding="utf-8", newline="\n").write(s); cambios += 1
for a, b in usados: ahorro[0] += os.path.getsize(a); ahorro[1] += os.path.getsize(b)
print(f"páginas: {cambios} · imágenes pasadas a webp: {len(usados)} · {ahorro[0]//1024} KB -> {ahorro[1]//1024} KB")
# los atributos width/height solo reservan el hueco: el tamaño real lo sigue mandando el CSS
c = open("styles.css", encoding="utf-8").read()
if "img{width:auto;height:auto}" not in c:
    c = "img{width:auto;height:auto}\n" + c; open("styles.css", "w", encoding="utf-8", newline="\n").write(c); print("css: img{width:auto;height:auto}")

# vídeos diferidos (vid.js los carga al acercarse a la pantalla) y antes/después en webp
import time as _t
_v = str(int(_t.time()))
for f in sorted(glob.glob("*.html")):
    h = open(f, encoding="utf-8").read(); o = h
    def _vid(m):
        t = m.group(0)
        if "data-src" in t: return t
        return re.sub(r'\ssrc="([^"]+)"', r' data-src="\1"', t, 1).replace(" autoplay", "").replace('preload="metadata"', 'preload="none"')
    h = re.sub(r"<video\b[^>]*>", _vid, h)
    h = re.sub(r"assets/([a-z0-9]+)-(antes|despues)\.jpg\?v=3", r"assets/\1-\2.webp?v=3", h)
    if "<video" in h and "vid.js" not in h:
        h = h.replace('<script src="wa.js', f'<script src="vid.js?v={_v}"></script>\n<script src="wa.js', 1)
    if h != o: open(f, "w", encoding="utf-8", newline="\n").write(h)
