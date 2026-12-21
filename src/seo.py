# -*- coding: utf-8 -*-
"""SEO de la web. Idempotente.
   python src/seo.py          -> prepara sitemap.xml y datos estructurados (la web sigue SIN salir en Google)
   python src/seo.py lanzar   -> abre la web a Google (quita noindex, robots.txt permite)
   python src/seo.py cerrar   -> vuelve a cerrarla
"""
import glob, html, json, os, re, sys, datetime
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = "https://centrodeesteticaavanzadasaori.com/"
NOINDEX = '<meta name="robots" content="noindex, nofollow">'
RICO = '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">'
MARK = 'id="ld-saori"'
LEGALES = {"aviso-legal.html", "politica-de-privacidad.html", "politica-de-cookies.html"}
os.chdir(ROOT)

def rd(p): return open(p, encoding="utf-8").read()
def wr(p, s): open(p, "w", encoding="utf-8", newline="\n").write(s)

NEGOCIO = {
  "@type": ["HealthAndBeautyBusiness", "BeautySalon"], "@id": SITE + "#negocio",
  "name": "Centro de Estética Avanzada Saori", "alternateName": "Estética Avanzada Saori",
  "url": SITE, "logo": SITE + "assets/logo.png", "image": SITE + "assets/og-saori.jpg",
  "telephone": "+34654767332",
  "address": {"@type": "PostalAddress", "streetAddress": "C/ Diego de Almagro, 15, local", "postalCode": "21002",
              "addressLocality": "Huelva", "addressRegion": "Huelva", "addressCountry": "ES"},
  "areaServed": {"@type": "City", "name": "Huelva"},
  "hasMap": "https://www.google.com/maps/search/?api=1&query=Centro+Est%C3%A9tica+Avanzada+Saori+C.+Diego+de+Almagro+15+Huelva",
  "contactPoint": {"@type": "ContactPoint", "telephone": "+34654767332", "contactType": "customer service", "availableLanguage": "es"},
  "openingHoursSpecification": [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Wednesday"], "opens": "09:00", "closes": "14:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Wednesday"], "opens": "16:00", "closes": "19:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Thursday", "Friday"], "opens": "09:00", "closes": "14:30"}],
  "sameAs": ["https://www.instagram.com/esteticasaori/", "https://www.tiktok.com/@esteticarocioguti", "https://www.facebook.com/esteticasaorihuelva"],
}

def paginas():
    return sorted(f for f in glob.glob("*.html") if f != "404.html" and not f.startswith("google"))

def url(f): return SITE if f == "index.html" else SITE + f

def ld_para(f, s):
    if f == "index.html":
        data = [NEGOCIO, {"@type": "WebSite", "@id": SITE + "#web", "url": SITE, "name": "Centro de Estética Avanzada Saori",
                          "inLanguage": "es-ES", "publisher": {"@id": SITE + "#negocio"}}]
    else:
        nombre = html.unescape(re.search(r'<nav class="crumbs".*?<span>(.*?)</span></nav>', s, re.S).group(1)).strip()  # nombre del tratamiento (no depende del <title>)
        desc = html.unescape(re.search(r'<meta name="description" content="(.*?)"', s).group(1))
        data = [{"@type": "Service", "name": nombre, "description": desc, "url": url(f), "serviceType": nombre,
                 "areaServed": {"@type": "City", "name": "Huelva"}, "provider": {"@id": SITE + "#negocio"}},
                {"@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITE},
                    {"@type": "ListItem", "position": 2, "name": "Tratamientos", "item": SITE + "#tratamientos"},
                    {"@type": "ListItem", "position": 3, "name": nombre, "item": url(f)}]}]
        # el negocio se declara una sola vez en la portada y aquí solo se referencia
    return json.dumps({"@context": "https://schema.org", "@graph": data}, ensure_ascii=False, separators=(",", ":"))

ICONOS_VIEJOS = [r'<link rel="icon" href="[^"]*">\n?', r'<link rel="apple-touch-icon" href="[^"]*">\n?']
def cabecera(f, s):
    s = re.sub(r'<!--seo-->.*?<!--/seo-->\n?', "", s, flags=re.S)
    for p in ICONOS_VIEJOS: s = re.sub(p, "", s)
    c = re.search(r'rel="canonical" href="([^"]*)"', s).group(1)
    bloque = ('<!--seo-->\n<link rel="icon" href="/favicon.ico" sizes="48x48">\n<link rel="icon" type="image/png" sizes="192x192" href="/assets/favicon-192.png">\n'
              '<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">\n<link rel="manifest" href="/manifest.webmanifest">\n'
              f'<link rel="alternate" hreflang="es-ES" href="{c}">\n<link rel="alternate" hreflang="x-default" href="{c}">\n'
              '<meta name="geo.region" content="ES-H"><meta name="geo.placename" content="Huelva"><meta name="author" content="Estética Avanzada Saori">\n<!--/seo-->\n')
    return s.replace("</head>", bloque + "</head>", 1)

def preparar():
    for f in paginas():
        s = rd(f)
        s = re.sub(r'<script type="application/ld\+json" ' + re.escape(MARK) + r'>.*?</script>\n?', "", s, flags=re.S)
        s = cabecera(f, s)
        if f in LEGALES:
            wr(f, s); continue
        bloque = f'<script type="application/ld+json" {MARK}>{ld_para(f, s)}</script>\n'
        s = s.replace("</head>", bloque + "</head>", 1)
        wr(f, s)
    hoy = datetime.date.today().isoformat()
    urls = "".join(f"  <url><loc>{url(f)}</loc><lastmod>{hoy}</lastmod><priority>{'1.0' if f == 'index.html' else '0.8'}</priority></url>\n" for f in paginas())
    wr("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    print("JSON-LD y sitemap.xml listos:", len(paginas()), "páginas")

def estado(abrir):
    if abrir:
        pend = [f for f in paginas() if "PENDIENTE" in rd(f)]
        if pend:
            print("NO se abre a Google: faltan datos legales por rellenar (marcador PENDIENTE) en:", ", ".join(pend)); return
    for f in paginas():
        s = rd(f)
        s = s.replace(NOINDEX + "\n", "").replace(NOINDEX, "").replace(RICO + "\n", "").replace(RICO, "")
        if abrir:
            s = s.replace("<head>\n<meta charset=\"utf-8\">\n", "<head>\n<meta charset=\"utf-8\">\n" + RICO + "\n", 1)
        if not abrir:
            s = s.replace("<head>\n<meta charset=\"utf-8\">\n", "<head>\n<meta charset=\"utf-8\">\n" + NOINDEX + "\n", 1)
        wr(f, s)
    if abrir:
        wr("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
    else:
        # NUNCA Disallow: Google guarda el robots.txt ~24 h y, si lo ve bloqueado, tarda en reabrir.
        # El cierre se hace solo con noindex (Google debe poder leerlo) y sin sitemap.
        wr("robots.txt", "User-agent: *\nAllow: /\n")
    b = rd("src/build.py")
    b = re.sub(r"^INDEXAR = (True|False)", f"INDEXAR = {abrir}", b, flags=re.M)
    wr("src/build.py", b)
    print("Web ABIERTA a Google" if abrir else "Web CERRADA a Google (noindex)")

if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else ""
    if a == "lanzar": estado(True)
    elif a == "cerrar": estado(False)
    else: preparar()
