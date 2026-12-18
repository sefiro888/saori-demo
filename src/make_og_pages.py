# -*- coding: utf-8 -*-
"""Imagen para compartir (1200x630) de cada tratamiento, a partir de su foto principal.  python src/make_og_pages.py"""
import os, re, glob, html
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
SITE = "https://centrodeesteticaavanzadasaori.com/"
os.makedirs("assets/og", exist_ok=True)
FD = "C:/Windows/Fonts/"
def font(names, size):
    for n in names:
        try: return ImageFont.truetype(FD + n, size)
        except OSError: pass
    return ImageFont.load_default()
BOLD = ["georgiab.ttf", "cambriab.ttf", "arialbd.ttf"]; REG = ["georgia.ttf", "cambria.ttc", "arial.ttf"]; SANS = ["arialbd.ttf"]

def cover(im, w, h):
    r = max(w / im.width, h / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 3
    return im.crop((x, max(0, y), x + w, max(0, y) + h))

def hacer(slug, nombre, foto):
    W, H = 1200, 630
    base = cover(Image.open(foto).convert("RGB"), W, H)
    ov = Image.new("RGBA", (W, H))
    px = ov.load()
    for x in range(W):
        a = int(max(0, min(1, 1.05 - x / 760)) ** 1.1 * 235)
        for y in range(H): px[x, y] = (27, 10, 36, a)
    base = Image.alpha_composite(base.convert("RGBA"), ov)
    d = ImageDraw.Draw(base)
    lg = Image.open("assets/logo-light.png").convert("RGBA"); lg.thumbnail((250, 110))
    base.alpha_composite(lg, (64, 52))
    # título con salto de línea automático
    f = font(BOLD, 84); lines = []; cur = ""
    for w in nombre.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > 640 and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    if len(lines) > 3: f = font(BOLD, 64)
    y = 215
    for l in lines: d.text((64, y), l, font=f, fill=(255, 255, 255)); y += f.size + 6
    d.text((64, y + 8), "en Huelva", font=font(REG, 50), fill=(233, 196, 106))
    d.rectangle((64, 560, 124, 563), fill=(233, 196, 106))
    d.text((64, 574), "ESTÉTICA AVANZADA SAORI", font=font(SANS, 22), fill=(241, 217, 232))
    out = f"assets/og/{slug}.jpg"; base.convert("RGB").save(out, quality=86, optimize=True); return out

n = 0
for f in sorted(glob.glob("*.html")):
    s = open(f, encoding="utf-8").read()
    m = re.search(r'<div class="shero-photo"><div class="arch"><img src="([^"]+)"', s)
    if not m: continue
    slug = f[:-5]
    nombre = html.unescape(re.search(r"<title>(.*?)</title>", s).group(1)).split(" en Huelva")[0]
    out = hacer(slug, nombre, m.group(1))
    u = SITE + out
    alt = f"{nombre} en Huelva · Estética Avanzada Saori"
    s = re.sub(r'(<meta property="og:image" content=")[^"]*', r"\g<1>" + u, s)
    s = re.sub(r'(<meta name="twitter:image" content=")[^"]*', r"\g<1>" + u, s)
    s = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', r"\g<1>" + html.escape(alt, quote=True), s)
    open(f, "w", encoding="utf-8", newline="\n").write(s); n += 1
print("imágenes og:", n)
