# -*- coding: utf-8 -*-
import os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from data import SERVICES, BY_SLUG, MENU_GROUPS, WA
import voice
voice.apply(SERVICES)
import reels as R
from results import results_section

# ===== INTERRUPTOR DE GOOGLE =====
# False = la web NO sale en Google (noindex + robots.txt bloqueando).
# True  = la web se abre a Google (sin noindex, robots.txt permite y sitemap.xml).
INDEXAR = True
SITE = "https://centrodeesteticaavanzadasaori.com/"
ROBOTS_META = "" if INDEXAR else '<meta name="robots" content="noindex, nofollow">' + chr(10)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
E = html.escape

def wa(msg):
    from urllib.parse import quote
    return WA + quote(msg)

DIAG = wa("Hola, quiero pedir mi diagnóstico facial")

def ticker_items():
    items = ["✦ Diagnóstico de tu piel: 20 € · gratis con tu limpieza facial", "★ 5,0 en Google · 75 opiniones",
             "✦ Nuevo: Plasma Pen para párpados, manchas y verrugas", "✦ Depilación IPL desde 10 €",
             "✦ C/ Diego de Almagro 15, local · Huelva", "✦ Novedad en enero: HIFU 25D 360° con radiofrecuencia y EMS", "☎ 654 76 73 32"]
    return "".join(f"<span>{i}</span>" for i in items * 2)

def header(prefix="", dark=False):
    # menú de escritorio (mega menú)
    cols = ""
    n = 0
    for title, slugs in MENU_GROUPS:
        links = ""
        for s in slugs:
            sv = BY_SLUG[s]
            n += 1
            links += (f'<a class="mlink" style="--d:{n}" href="{prefix}{s}.html"><img src="{prefix}assets/{sv["img"]}" alt="" loading="lazy">'
                      f'<span><b>{E(sv["name"])}</b><small>{E(sv["accent"])}</small></span></a>')
        cols += f'<div class="mcol"><p class="mh">{E(title)}</p>{links}</div>'
    mega = f'''<div class="mega" role="menu"><div class="mega-in">
      <div class="mcols">{cols}</div>
      <a class="mfeat" href="{DIAG}" target="_blank" rel="noopener">
        <img src="{prefix}assets/emblema.jpg" alt="">
        <div><em>Todo empieza aquí</em><b>Diagnóstico facial</b><span>20 €, o gratis con tu limpieza facial. Te preparamos el plan exacto para tu piel.</span><i>Reservar ahora →</i></div>
      </a></div></div>'''
    # menú móvil
    m_acc = ""
    for title, slugs in MENU_GROUPS:
        m_acc += f'<p class="m-sub">{E(title)}</p>' + "".join(f'<a href="{prefix}{s}.html">{E(BY_SLUG[s]["name"])}</a>' for s in slugs)
    return f'''<div class="progress" id="progress"></div>
<div class="site-top{' is-dark' if dark else ''}" id="siteTop">
  <div class="topbar" aria-label="Información destacada"><div class="ticker"><div class="ticker-track">{ticker_items()}</div></div></div>
  <header class="hdr" id="hdr"><div class="hdr-in">
    <a href="{prefix}index.html" class="brand" aria-label="Inicio"><img class="lg-light" src="{prefix}assets/logo.png" alt="Saori Experiencias"><img class="lg-dark" src="{prefix}assets/logo-light.png" alt=""></a>
    <nav class="dnav" aria-label="Principal">
      <a href="{prefix}index.html#diagnostico">Diagnóstico</a>
      <div class="has-mega" id="hasMega">
        <button class="mega-btn" aria-expanded="false" aria-haspopup="true">Tratamientos <svg width="11" height="11" viewBox="0 0 12 12"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button>
        {mega}
      </div>
      <a href="{prefix}index.html#reels">Reels</a>
      <a href="{prefix}index.html#resultados">Resultados</a>
      <a href="{prefix}depilacion-ipl.html">Depilación</a>
      <a href="{prefix}index.html#opiniones">Opiniones</a>
      <a href="{prefix}index.html#visitanos">Contacto</a>
    </nav>
    <a class="btn btn-gold hdr-cta" href="{DIAG}" target="_blank" rel="noopener"><span>Pedir cita</span></a>
    <button class="burger" id="burger" aria-label="Abrir menú" aria-expanded="false"><span></span><span></span><span></span></button>
  </div></header>
</div>
<div class="mnav" id="mnav" aria-hidden="true">
  <div class="mnav-in">
    <a href="{prefix}index.html#diagnostico" style="--i:1">Diagnóstico</a>
    <button class="m-acc" id="mAcc" style="--i:2" aria-expanded="false">Tratamientos <i>+</i></button>
    <div class="m-panel" id="mPanel"><div>{m_acc}</div></div>
    <a href="{prefix}index.html#reels" style="--i:3">Reels</a>
    <a href="{prefix}index.html#resultados" style="--i:3">Resultados</a>
    <a href="{prefix}depilacion-ipl.html" style="--i:4">Depilación</a>
    <a href="{prefix}index.html#opiniones" style="--i:5">Opiniones</a>
    <a href="{prefix}index.html#visitanos" style="--i:6">Contacto</a>
    <a class="btn btn-gold m-cta" href="{DIAG}" target="_blank" rel="noopener" style="--i:7">Pedir mi diagnóstico</a>
    <p class="m-contact" style="--i:8">☎ 654 76 73 32 · C/ Diego de Almagro 15, Huelva</p>
  </div>
</div>'''

def footer(prefix=""):
    cols = ""
    for title, slugs in MENU_GROUPS:
        cols += f'<div><h3>{E(title)}</h3>' + "".join(f'<a href="{prefix}{s}.html">{E(BY_SLUG[s]["name"])}</a>' for s in slugs) + '</div>'
    return f'''<footer class="footer">
  <div class="foot-in">
    <div class="foot-brand"><img src="{prefix}assets/logo-light.png" alt="Saori Experiencias">
      <p>En Centro de Estética Avanzada Saori te ayudamos a cuidar tu piel. Lo último en tratamientos faciales con las últimas tecnologías.</p>
      <div class="foot-soc"><a href="https://www.instagram.com/esteticasaori/" target="_blank" rel="noopener">Instagram</a><a href="https://www.tiktok.com/@esteticarocioguti" target="_blank" rel="noopener">TikTok</a><a href="https://www.facebook.com/esteticasaorihuelva" target="_blank" rel="noopener">Facebook</a></div></div>
    {cols}
    <div><h3>Visítanos</h3><p>C/ Diego de Almagro, 15 · local<br>21002 Huelva</p><p><a href="tel:+34654767332">654 76 73 32</a></p>
      <p class="foot-h">Lun y Mié 9–14 · 16–19<br>Mar, Jue y Vie 9–14:30<br>Sáb y Dom cerrado</p></div>
  </div>
  <small>© <span id="yr"></span> Estética Avanzada Saori · Huelva</small>
  <nav class="foot-legal" aria-label="Información legal"><a href="aviso-legal.html">Aviso legal</a><a href="politica-de-privacidad.html">Política de privacidad</a><a href="politica-de-cookies.html">Política de cookies</a></nav>
</footer>
<div class="wa"><a class="wa-btn" href="{DIAG}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg></a></div>
<script src="{prefix}app.js"></script>
<script src="{prefix}premium.js"></script>
<script src="{prefix}viewer.js"></script>
<script src="{prefix}fit.js" defer></script>
<script src="{prefix}cookies.js" defer></script>
<script src="{prefix}wa.js" defer></script>'''

def head(title, desc, prefix="", slug=""):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
{ROBOTS_META}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="icon" href="{prefix}assets/lotus-saori.png">
<meta name="theme-color" content="#1b0b22">
<link rel="canonical" href="https://centrodeesteticaavanzadasaori.com/{slug}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Estética Avanzada Saori · Huelva">
<meta property="og:locale" content="es_ES">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="https://centrodeesteticaavanzadasaori.com/{slug}">
<meta property="og:image" content="https://centrodeesteticaavanzadasaori.com/assets/og-saori.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Logo de Estética Avanzada Saori, Huelva">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="https://centrodeesteticaavanzadasaori.com/assets/og-saori.jpg">
<link rel="apple-touch-icon" href="{prefix}assets/lotus-saori.png">

<link rel="preload" href="{prefix}assets/fonts/montserrat-normal-500-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/fonts/cormorant-garamond-normal-600-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}fonts.css?v=1">
<link rel="stylesheet" href="{prefix}styles.css">
<link rel="stylesheet" href="{prefix}site.css">
<link rel="stylesheet" href="{prefix}extra.css">
<link rel="stylesheet" href="{prefix}premium.css">
<link rel="stylesheet" href="{prefix}viewer.css">
<link rel="stylesheet" href="{prefix}reelstyle.css">
<link rel="stylesheet" href="{prefix}cookies.css"><link rel="stylesheet" href="{prefix}wa.css">
</head>'''


def reel_card(key, tilt=""):
    r = R.REELS[key]
    net = "Instagram" if r["net"] == "ig" else "TikTok"
    handle = "@esteticasaori" if r["net"] == "ig" else "@esteticarocioguti"
    uid = "rc" + key.replace("-", "")
    ring = (f'<span class="reel-ring" aria-hidden="true"><svg viewBox="0 0 120 120"><defs><path id="{uid}" d="M60,60 m-46,0 a46,46 0 1,1 92,0 a46,46 0 1,1 -92,0"/></defs>'
            f'<text><textPath href="#{uid}">PLAY REEL · PLAY REEL · PLAY REEL · </textPath></text></svg>'
            f'<i><svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg></i></span>')
    return f'''<figure class="reel {tilt}" data-net="{r["net"]}" data-open="{R.embed(r)}" data-link="{R.url(r)}" data-title="{E(r["title"])}">
  <div class="phone">
    <span class="phone-notch" aria-hidden="true"></span>
    <span class="reel-credit"><b>Saori</b><i>{handle}</i></span>
    <button type="button" class="reel-play" aria-label="Reproducir el reel: {E(r["title"])}">
      <img src="assets/reels/{key}.jpg" alt="" loading="lazy">
      {ring}
      <span class="reel-eq" aria-hidden="true"><b></b><b></b><b></b><b></b></span>
      <span class="reel-meta"><em><i class="rec"></i> Reel · {net}</em><strong>{E(r["title"])}</strong><small>▶ {r["views"]} visualizaciones</small></span>
    </button>
  </div>
  <figcaption><strong class="reel-by">Reel de <a href="{R.url(r)}" target="_blank" rel="noopener">Saori</a></strong><span>{E(r["desc"])}</span>
    <a class="link-arrow" href="{R.url(r)}" target="_blank" rel="noopener">Ver en {net}</a></figcaption>
</figure>'''

def tilted(keys):
    return "".join(reel_card(k, "tilt-l" if i % 2 == 0 else "tilt-r") for i, k in enumerate(keys))

def reels_home():
    cards = tilted(R.HOME)
    return f'''<section class="sec reels-sec" id="reels">
  <span class="reel-bg-text" aria-hidden="true">REELS</span>
  <div class="wrap">
    <div class="head reveal"><p class="eyebrow">Mírala en acción</p><h2>Nuestros reels <span class="script">más queridos</span></h2>
      <p class="muted">Tratamientos, consejos y mucho cariño por la piel, en vídeo. Desliza y dale al play.</p></div>
  </div>
  <div class="rail-wrap"><button class="rail-btn prev" aria-label="Anterior">‹</button><div class="rail reel-row" id="rail">{cards}</div><button class="rail-btn next" aria-label="Siguiente">›</button></div>
  <div class="wrap reels-foot reveal"><a class="btn btn-ghost" href="https://www.instagram.com/esteticasaori/" target="_blank" rel="noopener">Más en Instagram</a><a class="btn btn-ghost" href="https://www.tiktok.com/@esteticarocioguti" target="_blank" rel="noopener">Más en TikTok</a></div>
</section>'''

def reels_service(slug, name):
    keys = R.BY_SERVICE.get(slug)
    if not keys:
        return ""
    cards = tilted(keys)
    return f'''<section class="sec reels-sec" id="reels"><span class="reel-bg-text" aria-hidden="true">REELS</span><div class="wrap">
  <div class="head reveal"><p class="eyebrow">Mírala en acción</p><h2>{E(name)} <span class="script">en vídeo</span></h2></div>
  <div class="reels-grid reel-row n{len(keys)}">{cards}</div></div></section>'''

def service_page(sv):
    s = sv["slug"]
    msg = wa(f"Hola, me interesa {sv['name']}. ¿Me podéis dar información y cita?")
    chips = "".join(f"<span>{E(c)}</span>" for c in sv["chips"])
    facts = "".join(f'<div class="fact"><small>{E(k)}</small><b>{E(v)}</b></div>' for k, v in sv["facts"])
    intro = "".join(f"<p>{E(p)}</p>" for p in sv["intro"])
    bens = "".join(f'<div class="ben reveal"><span class="ben-n">{i+1:02d}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, (t, d) in enumerate(sv["benefits"]))
    steps = "".join(f'<li class="reveal"><span>{i+1}</span><div><h3>{E(t)}</h3><p>{E(d)}</p></div></li>' for i, (t, d) in enumerate(sv["steps"]))
    ideal = "".join(f"<li>{E(x)}</li>" for x in sv["ideal"])
    before = "".join(f"<li>{E(x)}</li>" for x in sv["before"])
    after = "".join(f"<li>{E(x)}</li>" for x in sv["after"])
    faqs = "".join(f'<div class="faq reveal"><button class="faq-q" aria-expanded="false"><span>{E(q)}</span><i>+</i></button><div class="faq-a"><div><p>{E(a)}</p></div></div></div>' for q, a in sv["faqs"])
    rel = ""
    for r in sv["related"]:
        o = BY_SLUG[r]
        rel += (f'<a class="card tilt" href="{r}.html"><img src="assets/{o["img"]}" alt="{E(o["name"])}" loading="lazy"><div class="card-b">'
                f'<span class="tag">{E(o["cat"])}</span><h3>{E(o["name"])}</h3><p>{E(o["tagline"][:120].rsplit(" ",1)[0])}…</p><span class="more">Ver tratamiento →</span></div></a>')
    points = ""
    if sv["body_points"]:
        points = '<ul class="checks">' + "".join(f"<li>{E(p)}</li>" for p in sv["body_points"]) + "</ul>"
    calc = ""
    if sv.get("calculator"):
        calc = '''<div class="calc"><div class="zones" id="zones"></div>
        <div class="calc-side"><div class="total"><span>Total por sesión</span><b id="total">0 €</b><small id="count">0 zonas</small></div>
        <a class="btn btn-gold" id="wa-dep" href="https://wa.me/34654767332" target="_blank" rel="noopener">Pedir cita con mis zonas</a></div></div>'''
    packs = ""
    pk = sv.get("packs")
    if pk:
        cards = "".join(f'<a class="pack reveal" href="{wa("Hola, me interesa "+pk["title"]+" "+pk["accent"]+": "+n+". ¿Me podéis dar información y cita?")}" target="_blank" rel="noopener"><small>{E(l)}</small><h3>{E(n)}</h3><p>{E(d)}</p><b>{E(pr)}</b></a>' for l, n, d, pr in pk["items"])
        packs = f'''<section class="sec" id="packs"><div class="wrap"><div class="head reveal"><p class="eyebrow">{E(pk["eyebrow"])}</p><h2>{E(pk["title"])} <span class="script">{E(pk["accent"])}</span></h2><p class="lead2">{E(pk["text"])}</p></div>{(chr(60)+"div class=\"packs-split\"><img class=\"packs-img reveal\" src=\"assets/"+pk["image"]+"\" alt=\"Mini packs "+E(pk["accent"])+" · Estética Saori\" loading=\"lazy\"><div class=\"packs packs-col\">"+cards+"</div></div>") if pk.get("image") else "<div class=\"packs\">"+cards+"</div>"}</div></section>'''
    focus = ""
    if sv.get("focus"):
        fc = "".join(f'<div class="ben reveal"><span class="ben-n">{i+1:02d}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, (t, d) in enumerate(sv["focus"]))
        focus = f'''<section class="sec" id="cuerpo"><div class="wrap">
  <div class="head reveal"><p class="eyebrow">{E(sv.get("focus_eyebrow", "También en el cuerpo"))}</p><h2>{E(sv.get("focus_title", "Opciones por enfoque"))} <span class="script">{E(sv.get("focus_accent", "según lo que necesites"))}</span></h2>{('<p class="lead2">'+E(sv["focus_text"])+'</p>') if sv.get("focus_text") else ''}</div>
  <div class="bens">{fc}</div>
</div></section>'''
    body = f'''<section class="sec alt" id="especial"><div class="wrap two">
      <div class="reveal"><p class="eyebrow">Lo que debes saber</p><h2>{E(sv["body_title"])}</h2><p class="lead2">{E(sv["body_text"])}</p>{points}</div>
      <div class="reveal photo-card"><img src="assets/{sv["img"]}" alt="{E(sv["name"])}"><span class="photo-tag">{E(sv["name"])}</span></div>
    </div>{('<div class="wrap">'+calc+'</div>') if calc else ''}</section>'''
    body += packs
    body += results_section(sv["slug"])
    vids = sv.get("videos", [])
    if len(vids) == 1:
        vf, vt, vx = vids[0]
        body += f'''<section class="sec" id="en-video"><div class="wrap"><div class="centro-vid vid-sec reveal">
      <video src="assets/videos/{vf}.mp4" poster="assets/videos/{vf}.jpg" autoplay muted loop playsinline preload="metadata" aria-label="{E(vt)}"></video>
      <div><p class="eyebrow">En vídeo</p><h3>{E(vt)}</h3><p>{E(vx)}</p><a class="btn btn-gold" href="{msg}" target="_blank" rel="noopener">Pedir cita</a></div>
    </div></div></section>'''
    elif vids:
        figs = "".join(f'<figure class="vid reveal"><video src="assets/videos/{vf}.mp4" poster="assets/videos/{vf}.jpg" autoplay muted loop playsinline preload="metadata" aria-label="{E(vt)}"></video><figcaption><b>{E(vt)}</b><br>{E(vx)}</figcaption></figure>' for vf, vt, vx in vids)
        body += f'''<section class="sec" id="en-video"><div class="wrap">
      <div class="head reveal"><p class="eyebrow">En vídeo</p><h2>Así lo hacemos <span class="script">en Saori</span></h2></div>
      <div class="vids">{figs}</div>
      <p style="text-align:center;margin-top:30px"><a class="btn btn-gold" href="{msg}" target="_blank" rel="noopener">Pedir cita</a></p>
    </div></section>'''
    return f'''{head(f"{sv['name']} en Huelva · Estética Avanzada Saori", sv["tagline"], slug=s + '.html')}
<body class="page-service">
{header(dark=True)}
<main>
<section class="shero">
  <div class="shero-bg" style="background-image:url(assets/{sv["img"]})"></div>
  <div class="shero-ov"></div>
  <canvas id="sparkles" aria-hidden="true"></canvas>
  <div class="shero-in">
    <div class="shero-text">
      <nav class="crumbs" aria-label="Migas"><a href="index.html">Inicio</a><i>/</i><a href="index.html#tratamientos">Tratamientos</a><i>/</i><span>{E(sv["name"])}</span></nav>
      <span class="pill">{E(sv["cat"])}</span>
      <p class="eyebrow gold">{E(sv["eyebrow"])}</p>
      <h1>{E(sv["name"])}<span class="sr-only"> en Huelva</span><span class="script">{E(sv["accent"])}</span></h1>
      <p class="lead">{E(sv["tagline"])}</p>
      <div class="schips">{chips}</div>
      <div class="hero-actions"><a class="btn btn-gold" href="{msg}" target="_blank" rel="noopener">Pedir cita</a><a class="btn btn-light" href="#que-es">Saber más ↓</a></div>
    </div>
    <div class="shero-photo"><div class="arch"><img src="assets/{sv["img"]}" alt="{E(sv["name"])}"></div>
      <span class="float f1">★ 5,0 · 75 opiniones</span><span class="float f2">Diagnóstico gratis con tu limpieza</span></div>
  </div>
</section>
<div class="factbar"><div class="wrap facts">{facts}</div></div>
<nav class="subnav" id="subnav" aria-label="En esta página"><div class="wrap">
  <a href="#que-es">Qué es</a><a href="#beneficios">Beneficios</a>{('<a href="#cuerpo">'+E(sv.get("focus_nav", "Cuerpo"))+'</a>' if sv.get("focus") else '')}<a href="#especial">Detalle</a>{('<a href="#en-video">En vídeo</a>' if sv.get("videos") else '')}<a href="#proceso">Proceso</a><a href="#ideal">Ideal para</a><a href="#cuidados">Cuidados</a>{('<a href="#reels">Vídeos</a>' if R.BY_SERVICE.get(s) else '')}<a href="#faq">Preguntas</a>
</div></nav>

<section class="sec" id="que-es"><div class="wrap two">
  <div class="reveal"><p class="eyebrow">Conócelo</p><h2>¿Qué es <span class="script">{E(sv["name"])}?</span></h2>{intro}
    <a class="btn btn-gold" href="{msg}" target="_blank" rel="noopener">Quiero información</a></div>
  <div class="reveal photo-card tall"><img src="assets/{sv["img"]}" alt="{E(sv["name"])}"><span class="photo-tag">{E(sv["cat"])}</span></div>
</div></section>

<section class="sec tint" id="beneficios"><div class="wrap">
  <div class="head reveal"><p class="eyebrow">Por qué elegirlo</p><h2>Beneficios <span class="script">visibles</span></h2></div>
  <div class="bens">{bens}</div>
</div></section>

{focus}

{body}

<section class="sec" id="proceso"><div class="wrap two">
  <div class="reveal"><p class="eyebrow">Tu momento Saori</p><h2>Cómo es <span class="script">tu sesión</span></h2>
    <p>Todo empieza con tu diagnóstico: analizamos tu piel con nuestra máquina y te preparamos tu protocolo, tu presupuesto y los productos que lo complementan. Después, cada sesión es un momento para ti, siempre adaptado a tu piel.</p></div>
  <ol class="steps">{steps}</ol>
</div></section>

<section class="sec dark" id="ideal"><div class="wrap two">
  <div class="reveal"><p class="eyebrow gold">Para ti si…</p><h2>Ideal <span class="script">para</span></h2><ul class="ideal">{ideal}</ul></div>
  <div class="reveal ideal-img"><img src="assets/lotus-saori.png" alt=""><p>“Cada piel necesita un plan a medida.”</p></div>
</div></section>

<section class="sec" id="cuidados"><div class="wrap">
  <div class="head reveal"><p class="eyebrow">Para un mejor resultado</p><h2>Cuidados <span class="script">y precauciones</span></h2></div>
  <div class="care3">
    <div class="care reveal"><h3>Antes</h3><ul>{before}</ul></div>
    <div class="care reveal"><h3>Después</h3><ul>{after}</ul></div>
    <div class="care warn reveal"><h3>Importante</h3><p>{E(sv["caution"])}</p></div>
  </div>
</div></section>

{reels_service(s, sv["name"])}

<section class="sec tint" id="faq"><div class="wrap narrow">
  <div class="head reveal"><p class="eyebrow">Resolvemos tus dudas</p><h2>Preguntas <span class="script">frecuentes</span></h2></div>
  <div class="faqs">{faqs}</div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="head reveal"><p class="eyebrow">Combínalo con</p><h2>Otros tratamientos <span class="script">que te pueden gustar</span></h2></div>
  <div class="grid">{rel}</div>
</div></section>

<section class="cta"><div class="wrap cta-in reveal">
  <img src="assets/lotus-saori.png" alt="">
  <div><h2>¿Lista para <span class="script">redescubrir tu piel?</span></h2><p>Pide tu diagnóstico (20 €, o gratis con tu limpieza facial) y te preparamos el plan exacto para tu piel. Aquí te ayudamos a cuidarla.</p></div>
  <div class="hero-actions"><a class="btn btn-gold" href="{msg}" target="_blank" rel="noopener">Pedir cita por WhatsApp</a><a class="btn btn-light" href="tel:+34654767332">654 76 73 32</a></div>
</div></section>
</main>
{footer()}
</body></html>'''

import re, time
VER = str(int(time.time()))
def bust(html_text):
    """Añade ?v=<versión> a los CSS/JS locales para que el navegador no use copias antiguas."""
    return re.sub(r'(href|src)="((?:[a-z0-9\-]+)\.(?:css|js))"', lambda m: f'{m.group(1)}="{m.group(2)}?v={VER}"', html_text)

def build():
    for sv in SERVICES:
        with open(os.path.join(ROOT, sv["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(bust(service_page(sv)))
    # home
    tpl = open(os.path.join(ROOT, "src", "home.tpl.html"), encoding="utf-8").read().replace('<meta name="robots" content="noindex, nofollow">' + chr(10), ROBOTS_META)
    tpl = tpl.replace('<link rel="stylesheet" href="styles.css">', '<link rel="stylesheet" href="styles.css"><link rel="stylesheet" href="site.css"><link rel="stylesheet" href="extra.css"><link rel="stylesheet" href="premium.css"><link rel="stylesheet" href="viewer.css"><link rel="stylesheet" href="reelstyle.css">').replace("{{REELS}}", reels_home()).replace("{{HISTORIA}}", reel_card("ig-historia")).replace("{{HEADER}}", header(dark=True)).replace("{{FOOTER}}", footer() + '\n<script src="splash.js"></script>')
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(bust(tpl))
    robots = os.path.join(ROOT, "robots.txt")
    sm = os.path.join(ROOT, "sitemap.xml")
    NL = chr(10)
    if INDEXAR:
        txt = "User-agent: *" + NL + "Allow: /" + NL + "Sitemap: " + SITE + "sitemap.xml" + NL
        urls = [SITE] + [SITE + sv["slug"] + ".html" for sv in SERVICES]
        xml = ('<?xml version="1.0" encoding="UTF-8"?>' + NL + '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + NL
               + "".join("<url><loc>" + u + "</loc></url>" + NL for u in urls) + "</urlset>" + NL)
        with open(sm, "w", encoding="utf-8", newline=NL) as f:
            f.write(xml)
    else:
        txt = "User-agent: *" + NL + "Allow: /" + NL  # cerrar solo con noindex, nunca Disallow (ver src/LANZAMIENTO.md)
        if os.path.exists(sm):
            os.remove(sm)
    with open(robots, "w", encoding="utf-8", newline=NL) as f:
        f.write(txt)
    print("ok", len(SERVICES) + 1, "páginas")

if __name__ == "__main__":
    build()
    # POSTPROCESO: lo que se añadió después sobre las páginas generadas
    import subprocess, sys
    for paso in ("legal.py", "headings.py", "guias.py", "optim.py", "seo.py"):
        subprocess.run([sys.executable, os.path.join(ROOT, "src", paso)], check=True)
