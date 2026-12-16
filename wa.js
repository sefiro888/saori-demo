(() => {
  const root = document.querySelector('.wa');
  if (!root) return;
  const btn = root.querySelector('.wa-btn');
  const NUM = '34654767332';
  const slug = (location.pathname.split('/').pop() || 'index').replace(/\.html$/, '') || 'index';

  /* [mensaje de la burbuja, texto que se prepara en WhatsApp] */
  const M = {
    'index': ['¡Hola! Cuéntanos qué te preocupa de tu piel y te preparamos un plan a tu medida.', 'Hola, quiero pedir mi diagnóstico facial'],
    'tratamientos-faciales': ['¿No sabes qué facial es el tuyo? Cuéntanos cómo está tu piel y te aconsejamos.', 'Hola, me gustaría información sobre los tratamientos faciales'],
    'hifu': ['¿Quieres un efecto lifting sin cirugía? Pregúntanos por el HIFU 25D.', 'Hola, me gustaría información sobre el HIFU'],
    'diatermia': ['¿Calor profundo para tu piel o tu cuerpo? Te explicamos cómo funciona la diatermia.', 'Hola, me gustaría información sobre la diatermia'],
    'dermapen': ['¿Textura, manchas o arrugas? Cuéntanos y vemos si el dermapen es para ti.', 'Hola, me gustaría información sobre el dermapen'],
    'radiofrecuencia-fraccionada': ['¿Buscas más firmeza o suavizar cicatrices? Te asesoramos sin compromiso.', 'Hola, me gustaría información sobre la radiofrecuencia fraccionada'],
    'electroporacion': ['Hidratación y luminosidad sin agujas. ¿Te explicamos cómo es la sesión?', 'Hola, me gustaría información sobre la electroporación'],
    'biopen-ems': ['¿Reafirmar y activar el músculo en una sola sesión? Pregúntanos por Biopen + EMS.', 'Hola, me gustaría información sobre Biopen + EMS'],
    'kinesiolifting-facial': ['Un lifting natural solo con las manos. ¿Te reservamos tu sesión?', 'Hola, me gustaría información sobre el kinesiolifting facial'],
    'masaje-bruxismo': ['¿Aprietas la mandíbula? Escríbenos y te contamos cómo aliviar esa tensión.', 'Hola, me gustaría información sobre el masaje para el bruxismo'],
    'plasma-pen': ['¿Párpados, manchas o pequeñas verrugas? Cuéntanos tu caso y lo valoramos.', 'Hola, me gustaría información sobre el Plasma Pen'],
    'ipl': ['¿Manchas, rojeces o poros? Te decimos si la luz pulsada es lo que necesita tu piel.', 'Hola, me gustaría información sobre el IPL facial'],
    'depilacion-ipl': ['¿Lista para olvidarte del vello? Pregúntanos por zonas y precios.', 'Hola, me gustaría información sobre la depilación IPL'],
    'limpieza-saori': ['Tu piel merece despertar. Reserva tu Limpieza Saori y el diagnóstico va de regalo.', 'Hola, quiero reservar la Limpieza Saori'],
    'limpieza-zensy': ['¿Una limpieza profunda con ultrasonidos? Reserva y el diagnóstico es gratis.', 'Hola, quiero reservar la Limpieza Zensy'],
    'punta-de-diamante': ['¿Piel nueva al instante? Escríbenos y te contamos cómo es la punta de diamante.', 'Hola, me gustaría información sobre la punta de diamante']
  };
  const [msg, wa] = M[slug] || M.index;
  btn.href = 'https://wa.me/' + NUM + '?text=' + encodeURIComponent(wa);

  const bubble = document.createElement('a');
  bubble.className = 'wa-bubble';
  bubble.href = btn.href; bubble.target = '_blank'; bubble.rel = 'noopener';
  bubble.setAttribute('role', 'status');
  bubble.innerHTML = '<span class="wa-av" aria-hidden="true"></span><span class="wa-tx"><b>Estética Avanzada Saori</b><span></span><em>Escríbenos por WhatsApp →</em></span>';
  bubble.querySelector('.wa-tx>span').textContent = msg;
  const x = document.createElement('button');
  x.type = 'button'; x.className = 'wa-x'; x.setAttribute('aria-label', 'Cerrar mensaje'); x.textContent = '×';
  bubble.appendChild(x);
  root.insertBefore(bubble, btn);

  const dot = document.createElement('span');
  dot.className = 'wa-dot'; dot.textContent = '1'; dot.setAttribute('aria-hidden', 'true');
  btn.appendChild(dot);

  let t1, t2;
  const show = () => { clearTimeout(t2); bubble.classList.add('on'); root.classList.add('seen'); t2 = setTimeout(hide, 11000); };
  const hide = () => { bubble.classList.remove('on'); };
  x.addEventListener('click', e => { e.preventDefault(); e.stopPropagation(); hide(); clearTimeout(t2); try { sessionStorage.setItem('waX:' + slug, '1'); } catch (_) {} });
  btn.addEventListener('mouseenter', show);
  btn.addEventListener('focus', show);
  bubble.addEventListener('mouseenter', () => clearTimeout(t2));
  bubble.addEventListener('mouseleave', () => { t2 = setTimeout(hide, 3000); });

  let seen = false;
  try { seen = sessionStorage.getItem('waX:' + slug) === '1'; } catch (_) {}
  if (!seen) {
    /* espera a que termine la presentación (splash) si la hay */
    t1 = setTimeout(show, document.documentElement.classList.contains('has-splash') ? 7000 : 4500);
  } else { root.classList.add('seen'); }
})();
