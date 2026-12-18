# -*- coding: utf-8 -*-
"""Genera las 3 páginas legales a partir de la plantilla de una página existente.  python src/legal.py"""
import os, re, html
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
SITE = "https://centrodeesteticaavanzadasaori.com/"
FECHA = "18 de diciembre de 2026"

# ===== DATOS DE LA TITULAR (cambiar aquí y volver a ejecutar) =====
NOMBRE = "Rocío Gutiérrez Benítez"
NIF = "[NIF PENDIENTE]"          # <-- falta: poner el NIF real
DIRECCION = "C/ Diego de Almagro, 15, local, 21002 Huelva (España)"
EMAIL = "Rociogutierrezb@gmail.com"
TEL = "654 76 73 32"
COMERCIAL = "Estética Avanzada Saori"
DOMINIO = "centrodeesteticaavanzadasaori.com"

def pend(t): return f'<mark class="pend">{t}</mark>' if "PENDIENTE" in t else t
NIFH = pend(NIF)
EM = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

DATOS = f'''<div class="datos"><p><strong>Titular:</strong> {NOMBRE}</p><p><strong>Nombre comercial:</strong> {COMERCIAL}</p>
<p><strong>NIF:</strong> {NIFH}</p><p><strong>Domicilio:</strong> {DIRECCION}</p><p><strong>Correo electrónico:</strong> {EM}</p>
<p><strong>Teléfono:</strong> <a href="tel:+34654767332">{TEL}</a></p><p><strong>Sitio web:</strong> {DOMINIO}</p></div>'''

AVISO = f'''
<h2>1. Datos identificativos</h2>
<p>En cumplimiento del artículo 10 de la Ley 34/2002, de Servicios de la Sociedad de la Información y de Comercio Electrónico (LSSI-CE), se informa de que el sitio web <strong>{DOMINIO}</strong> (en adelante, «la web») es titularidad de:</p>
{DATOS}
<p>La actividad del titular es la prestación de servicios de estética y cuidado de la piel en el centro indicado.</p>

<h2>2. Objeto y condiciones de uso</h2>
<p>La web tiene por finalidad dar a conocer el centro, sus tratamientos, precios orientativos y formas de contacto. El acceso y uso de la web es libre y gratuito e implica la aceptación de este Aviso Legal. Quien accede se compromete a hacer un uso adecuado de la web y de sus contenidos, conforme a la ley, la buena fe y el orden público, y a no emplearlos para actividades ilícitas o que dañen los derechos o intereses de terceros.</p>

<h2>3. Propiedad intelectual e industrial</h2>
<p>Los textos, diseños, logotipos, marcas, imágenes, vídeos y demás contenidos de la web son propiedad del titular o se utilizan con la debida autorización o licencia, y están protegidos por la normativa de propiedad intelectual e industrial. Queda prohibida su reproducción, distribución, comunicación pública o transformación, total o parcial, sin autorización expresa y por escrito del titular.</p>
<p>Las imágenes de resultados («antes y después») y de tratamientos corresponden a personas que han dado su permiso para su publicación. Los resultados pueden variar de una persona a otra.</p>

<h2>4. Información de la web y responsabilidad</h2>
<ul>
<li>La información de la web es de carácter general y <strong>orientativo</strong>. No constituye un diagnóstico ni un consejo médico y no sustituye la valoración profesional previa a cada tratamiento.</li>
<li>Los precios, promociones y características de los tratamientos pueden cambiar. Los precios vigentes se confirman al reservar.</li>
<li>El titular se esfuerza por mantener la web actualizada y sin errores, pero no garantiza la ausencia de fallos ni la disponibilidad ininterrumpida del servicio, y no se responsabiliza de los daños derivados de interrupciones, virus o usos indebidos ajenos a su control.</li>
</ul>

<h2>5. Enlaces a terceros</h2>
<p>La web puede contener enlaces a sitios de terceros (redes sociales, mapas, WhatsApp). El titular no controla ni se responsabiliza de sus contenidos o políticas de privacidad. Para contactar por WhatsApp se utiliza el servicio de WhatsApp, sujeto a sus propias condiciones.</p>

<h2>6. Protección de datos y cookies</h2>
<p>El tratamiento de los datos personales se explica en la <a href="politica-de-privacidad.html">Política de privacidad</a> y el uso de cookies y tecnologías similares en la <a href="politica-de-cookies.html">Política de cookies</a>.</p>

<h2>7. Hojas de reclamaciones</h2>
<p>El centro dispone de hojas de reclamaciones a disposición de las personas usuarias, conforme a la normativa de consumo de Andalucía. También puede escribirnos a {EM} para cualquier queja o sugerencia.</p>

<h2>8. Legislación aplicable y jurisdicción</h2>
<p>Este Aviso Legal se rige por la legislación española. Para cualquier controversia, las partes se someten a los juzgados y tribunales que correspondan conforme a la normativa vigente; si la persona usuaria tiene la condición de consumidora, serán competentes los de su domicilio.</p>
<p><em>Última actualización: {FECHA}.</em></p>
'''

PRIV = f'''
<h2>1. Responsable del tratamiento</h2>
<p>El responsable de los datos personales tratados a través de esta web y en el centro es:</p>
{DATOS}
<p>Puedes escribirnos a {EM} para cualquier cuestión sobre privacidad.</p>

<h2>2. Qué datos tratamos y de dónde los obtenemos</h2>
<ul>
<li><strong>Contacto:</strong> nombre, teléfono y el contenido de tus mensajes cuando nos escribes por WhatsApp, por teléfono, por correo o por redes sociales. Los datos los facilitas tú.</li>
<li><strong>Citas y atención en cabina:</strong> datos identificativos y de contacto, historial de tratamientos y, cuando es necesario para el servicio, <strong>datos relativos a tu piel y a tu salud</strong> (por ejemplo alergias, medicación, embarazo, enfermedades de la piel o resultados del diagnóstico facial). Estos datos son de categoría especial y solo los tratamos con tu consentimiento explícito.</li>
<li><strong>Fotografías de seguimiento:</strong> imágenes de la zona tratada para valorar la evolución, y solo si lo autorizas. La publicación de fotos de resultados en la web o en redes requiere un permiso específico y puedes retirarlo.</li>
<li><strong>Navegación:</strong> la web no tiene formularios ni registro. Al visitarla, los servidores que la alojan y los servicios de terceros que cargas (tipografías, mapa) pueden recibir tu dirección IP y datos técnicos del navegador. Más detalle en la <a href="politica-de-cookies.html">Política de cookies</a>.</li>
</ul>

<h2>3. Para qué los usamos y con qué base legal</h2>
<div class="tbl"><table>
<thead><tr><th>Finalidad</th><th>Base jurídica</th></tr></thead><tbody>
<tr><td>Responder a tus consultas y gestionar tus citas</td><td>Medidas precontractuales o ejecución del servicio solicitado (art. 6.1.b RGPD)</td></tr>
<tr><td>Prestarte el tratamiento y hacer su seguimiento, incluidos los datos de salud y de la piel</td><td>Ejecución del servicio (art. 6.1.b) y tu consentimiento explícito para los datos de salud (art. 9.2.a)</td></tr>
<tr><td>Fotografías de seguimiento y publicación de resultados</td><td>Tu consentimiento (art. 6.1.a), revocable en cualquier momento</td></tr>
<tr><td>Cumplir obligaciones legales (fiscales, contables, sanitarias y de consumo)</td><td>Obligación legal (art. 6.1.c)</td></tr>
<tr><td>Atender reclamaciones y defender nuestros derechos</td><td>Interés legítimo (art. 6.1.f)</td></tr>
<tr><td>Cargar el mapa de Google en la web</td><td>Tu consentimiento mediante el banner de cookies (art. 6.1.a)</td></tr>
</tbody></table></div>
<p>No tomamos decisiones automatizadas ni elaboramos perfiles con tus datos. No te enviamos publicidad por medios electrónicos si antes no nos lo has pedido o autorizado.</p>

<h2>4. Cuánto tiempo conservamos los datos</h2>
<ul>
<li>Datos de consultas sin contratación: el tiempo necesario para atenderlas y, como máximo, 12 meses después, salvo que sigamos en contacto.</li>
<li>Datos de clientas y fichas de tratamiento: mientras dure la relación y, después, durante los plazos legales aplicables (por ejemplo, la normativa fiscal y la de autonomía del paciente y documentación clínica), bloqueados y solo a disposición de las autoridades.</li>
<li>Consentimientos y permisos de imagen: hasta que los retires.</li>
</ul>

<h2>5. A quién comunicamos tus datos</h2>
<p>No vendemos tus datos. Pueden acceder a ellos, solo para prestarnos el servicio, estos proveedores:</p>
<ul>
<li><strong>WhatsApp (Meta Platforms Ireland Ltd.)</strong>, cuando nos escribes por esa aplicación.</li>
<li><strong>Google</strong>, si aceptas cargar el mapa, y por la carga de tipografías de la web.</li>
<li><strong>GitHub (Microsoft)</strong>, como alojamiento técnico de la web.</li>
<li>Asesoría o gestoría y otros profesionales que nos presten servicios, bajo contrato de encargo de tratamiento.</li>
<li>Administraciones y autoridades, cuando la ley lo exija.</li>
</ul>
<p>Algunos de estos proveedores están en Estados Unidos u otros países fuera del Espacio Económico Europeo. Esas transferencias se amparan en decisiones de adecuación de la Comisión Europea (como el Marco de Privacidad de Datos UE-EE. UU.) o en cláusulas contractuales tipo.</p>

<h2>6. Tus derechos</h2>
<p>Puedes ejercer los derechos de <strong>acceso, rectificación, supresión, oposición, limitación del tratamiento y portabilidad</strong>, y retirar tu consentimiento cuando quieras, escribiendo a {EM} e indicando el derecho que ejerces. Si lo necesitamos, te pediremos una copia de tu documento de identidad para comprobar tu identidad.</p>
<p>Si crees que no hemos tratado tus datos correctamente, puedes presentar una reclamación ante la <a href="https://www.aepd.es" target="_blank" rel="noopener">Agencia Española de Protección de Datos</a> (www.aepd.es).</p>

<h2>7. Menores de edad</h2>
<p>Nuestros servicios están dirigidos a personas mayores de edad. Para atender a menores necesitamos la autorización de su madre, padre o tutor legal.</p>

<h2>8. Seguridad</h2>
<p>Aplicamos medidas técnicas y organizativas razonables para proteger tus datos frente a accesos no autorizados, pérdida o alteración, y limitamos el acceso a las personas que lo necesitan.</p>

<h2>9. Cambios en esta política</h2>
<p>Podemos actualizar esta política para adaptarla a cambios legales o del servicio. La versión vigente es siempre la publicada en esta página.</p>
<p><em>Última actualización: {FECHA}.</em></p>
'''

COOK = f'''
<h2>1. Qué son las cookies</h2>
<p>Las cookies son pequeños archivos que un sitio web guarda en tu dispositivo. También existen tecnologías similares, como el almacenamiento local del navegador (<em>localStorage</em> y <em>sessionStorage</em>), que esta web utiliza. En esta política las llamamos «cookies» por simplicidad.</p>
<p>Titular de la web: {NOMBRE} ({COMERCIAL}), {DIRECCION}. Contacto: {EM}.</p>

<h2>2. Qué usamos en esta web</h2>
<h3>Necesarias (siempre activas, no requieren consentimiento)</h3>
<div class="tbl"><table>
<thead><tr><th>Nombre</th><th>Tipo</th><th>Finalidad</th><th>Duración</th></tr></thead><tbody>
<tr><td><code>saoriCookies</code></td><td>Propia · almacenamiento local</td><td>Recordar tu elección sobre cookies</td><td>12 meses</td></tr>
<tr><td><code>saoriSplash</code></td><td>Propia · almacenamiento de sesión</td><td>No repetir la animación de entrada durante tu visita</td><td>Sesión</td></tr>
<tr><td><code>waX:…</code></td><td>Propia · almacenamiento de sesión</td><td>Recordar que has cerrado el mensaje del botón de WhatsApp</td><td>Sesión</td></tr>
</tbody></table></div>

<h3>Contenido de terceros (solo si lo aceptas)</h3>
<div class="tbl"><table>
<thead><tr><th>Servicio</th><th>Titular</th><th>Finalidad</th><th>Cómo se activa</th></tr></thead><tbody>
<tr><td>Google Maps</td><td>Google LLC / Google Ireland Ltd.</td><td>Mostrar el mapa con la ubicación del centro. Google puede recibir tu dirección IP y datos del navegador, y puede guardar sus propias cookies.</td><td>Solo cuando aceptas «Contenido de terceros» o pulsas «Mostrar el mapa». Hasta entonces no se carga nada de Google Maps.</td></tr>
</tbody></table></div>

<h3>Tipografías</h3>
<p>Para mostrar el tipo de letra de la web se solicitan los archivos de fuentes a los servidores de Google Fonts, que reciben tu dirección IP y los datos técnicos de la petición. No instalan cookies en tu dispositivo. Esta web no usa cookies de analítica, publicidad ni seguimiento.</p>

<h2>3. Cómo cambiar o retirar tu elección</h2>
<p>La primera vez que entras te mostramos un aviso con los botones «Rechazar», «Aceptar todo» y «Configurar». Puedes cambiar tu decisión cuando quieras:</p>
<p><button type="button" class="ck-open" data-ck-open>Configurar cookies</button></p>
<p>También tienes el enlace «Configurar cookies» en el pie de todas las páginas. Además, puedes borrar o bloquear cookies desde tu navegador:</p>
<ul>
<li><a href="https://support.google.com/chrome/answer/95647" target="_blank" rel="noopener">Google Chrome</a></li>
<li><a href="https://support.mozilla.org/es/kb/habilitar-y-deshabilitar-cookies-sitios-web-rastrear-preferencias" target="_blank" rel="noopener">Mozilla Firefox</a></li>
<li><a href="https://support.apple.com/es-es/guide/safari/sfri11471/mac" target="_blank" rel="noopener">Safari</a></li>
<li><a href="https://support.microsoft.com/es-es/microsoft-edge" target="_blank" rel="noopener">Microsoft Edge</a></li>
</ul>

<h2>4. Más información</h2>
<p>Los datos personales que puedan tratarse se explican en la <a href="politica-de-privacidad.html">Política de privacidad</a>. Puedes consultar la política de Google en <a href="https://policies.google.com/technologies/cookies?hl=es" target="_blank" rel="noopener">policies.google.com</a>.</p>
<p><em>Última actualización: {FECHA}.</em></p>
'''

PAGES = [
 ("aviso-legal.html", "Aviso legal", "Aviso legal de Estética Avanzada Saori, Huelva: datos del titular, condiciones de uso y responsabilidad.", "Datos del titular y condiciones de uso de la web", AVISO),
 ("politica-de-privacidad.html", "Política de privacidad", "Política de privacidad de Estética Avanzada Saori, Huelva: qué datos tratamos, para qué, durante cuánto tiempo y cuáles son tus derechos.", "Cómo tratamos tus datos personales", PRIV),
 ("politica-de-cookies.html", "Política de cookies", "Política de cookies de Estética Avanzada Saori, Huelva: qué cookies usa la web y cómo cambiar tu elección.", "Qué usamos en la web y cómo gestionarlo", COOK),
]

def construir():
    base = open("kinesiolifting-facial.html", encoding="utf-8").read()
    head_end = base.index("</head>")
    main_a = base.index("<main>")
    main_b = base.index("</main>") + len("</main>")
    head, mid, tail = base[:head_end], base[head_end:main_a], base[main_b:]
    head = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\n?', "", head, flags=re.S)
    for f, t, d, sub, cuerpo in PAGES:
        h = head
        titulo = f"{t} · Estética Avanzada Saori"
        h = re.sub(r"<title>.*?</title>", f"<title>{html.escape(titulo)}</title>", h, flags=re.S)
        h = re.sub(r'(<meta name="description" content=")[^"]*', r"\g<1>" + html.escape(d, quote=True), h)
        h = re.sub(r'(rel="canonical" href=")[^"]*', r"\g<1>" + SITE + f, h)
        h = re.sub(r'(<meta property="og:url" content=")[^"]*', r"\g<1>" + SITE + f, h)
        for k in ("og:title", "twitter:title"):
            h = re.sub(r'(<meta (?:property|name)="' + k + r'" content=")[^"]*', r"\g<1>" + html.escape(titulo, quote=True), h)
        for k in ("og:description", "twitter:description"):
            h = re.sub(r'(<meta (?:property|name)="' + k + r'" content=")[^"]*', r"\g<1>" + html.escape(d, quote=True), h)
        h += '<link rel="stylesheet" href="legal.css">\n'
        main = f'''<main>
<section class="legal-hero"><div class="wrap"><nav aria-label="Migas"><a href="index.html">Inicio</a> / {t}</nav><h1>{t}</h1><p>{sub}</p></div></section>
<section class="legal"><div class="wrap">{cuerpo}</div></section>
</main>'''
        open(f, "w", encoding="utf-8", newline="\n").write(h + mid + main + tail)
        print("creada", f)

if __name__ == "__main__":
    construir()
