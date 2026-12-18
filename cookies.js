(() => {
  const KEY = 'saoriCookies', VER = 1;
  const POLICY = 'politica-de-cookies.html';
  const MAXAGE = 365 * 24 * 3600 * 1000; /* la elección caduca a los 12 meses */
  let st = null;
  try { st = JSON.parse(localStorage.getItem(KEY)); if (!st || st.v !== VER || Date.now() - st.ts > MAXAGE) st = null; } catch (_) {}

  const save = maps => {
    st = { v: VER, maps: !!maps, ts: Date.now() };
    try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (_) {}
    apply(); closeAll();
  };

  /* ---- contenido de terceros: mapa ---- */
  const frames = [...document.querySelectorAll('iframe[data-src]')];
  const phs = new Map();
  frames.forEach(f => {
    const box = f.parentElement;
    const ph = document.createElement('div');
    ph.className = 'map-ph';
    ph.innerHTML = '<b>Mapa de Google</b><p>Para mostrar el mapa hace falta cargar contenido de Google. Hasta que lo aceptes no se envía ningún dato.</p><button type="button" class="ck-b pri">Mostrar el mapa</button><a target="_blank" rel="noopener">Abrir en Google Maps</a>';
    const q = new URL(f.dataset.src).searchParams.get('q');
    ph.querySelector('a').href = 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(q || '');
    ph.querySelector('button').addEventListener('click', () => save(true));
    box.appendChild(ph); phs.set(f, ph);
  });
  function apply() {
    frames.forEach(f => {
      const ph = phs.get(f);
      if (st && st.maps) { if (!f.src || f.src === 'about:blank' || f.getAttribute('src') == null) f.src = f.dataset.src; ph.hidden = true; }
      else { f.removeAttribute('src'); ph.hidden = false; }
    });
  }

  /* ---- aviso ---- */
  const bar = document.createElement('div');
  bar.className = 'ck'; bar.setAttribute('role', 'dialog'); bar.setAttribute('aria-labelledby', 'ckT'); bar.setAttribute('aria-live', 'polite');
  bar.innerHTML = '<h2 id="ckT">Tu privacidad, primero</h2><p>Usamos solo lo imprescindible para que la web funcione. Con tu permiso, también cargamos contenido de Google (el mapa del centro). Puedes aceptar, rechazar o elegir. Más información en nuestra <a href="' + POLICY + '">política de cookies</a>.</p><div class="ck-row"><button type="button" class="ck-b" data-a="no">Rechazar</button><button type="button" class="ck-b pri" data-a="yes">Aceptar todo</button></div><button type="button" class="ck-link" data-a="cfg">Configurar</button>';

  const ov = document.createElement('div');
  ov.className = 'ck-ov'; ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-modal', 'true'); ov.setAttribute('aria-labelledby', 'ckM');
  ov.innerHTML = '<div class="ck-md"><h2 id="ckM">Preferencias de cookies</h2><p>Elige qué quieres permitir. Puedes cambiarlo cuando quieras desde el pie de página.</p>'
    + '<div class="ck-opt"><div><b>Necesarias</b><span>Recuerdan tu elección y el funcionamiento básico de la web. Siempre activas.</span></div><label class="ck-sw"><input type="checkbox" checked disabled aria-label="Necesarias"><i></i></label></div>'
    + '<div class="ck-opt"><div><b>Contenido de terceros (Google Maps)</b><span>Muestra el mapa con la ubicación del centro. Google puede recibir tu dirección IP y datos de navegación.</span></div><label class="ck-sw"><input type="checkbox" id="ckMaps" aria-label="Contenido de terceros"><i></i></label></div>'
    + '<div class="ck-row"><button type="button" class="ck-b" data-a="no">Rechazar todo</button><button type="button" class="ck-b" data-a="save">Guardar elección</button><button type="button" class="ck-b pri" data-a="yes">Aceptar todo</button></div></div>';
  document.body.append(bar, ov);

  let lastFocus = null;
  const openBar = () => { document.documentElement.classList.add('ck-open'); bar.classList.add('on'); };
  const openCfg = () => { lastFocus = document.activeElement; ov.querySelector('#ckMaps').checked = !!(st && st.maps); ov.classList.add('on'); ov.querySelector('.ck-b').focus(); };
  function closeAll() { bar.classList.remove('on'); ov.classList.remove('on'); document.documentElement.classList.remove('ck-open'); if (lastFocus && lastFocus.focus) lastFocus.focus(); lastFocus = null; }

  const act = a => { if (a === 'yes') save(true); else if (a === 'no') save(false); else if (a === 'save') save(ov.querySelector('#ckMaps').checked); else if (a === 'cfg') openCfg(); };
  [bar, ov].forEach(el => el.addEventListener('click', e => { const b = e.target.closest('[data-a]'); if (b) act(b.dataset.a); else if (e.target === ov) { ov.classList.remove('on'); if (!st) { } } }));
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && ov.classList.contains('on')) ov.classList.remove('on');
    if (e.key === 'Tab' && ov.classList.contains('on')) {
      const f = [...ov.querySelectorAll('button,input:not([disabled])')]; const i = f.indexOf(document.activeElement);
      if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
    }
  });

  /* enlace permanente en el pie para cambiar la elección */
  const slot = document.querySelector('.foot-legal') || document.querySelector('.footer small, footer small');
  if (slot) { const b = document.createElement('button'); b.type = 'button'; b.className = 'ck-foot'; b.textContent = 'Configurar cookies'; b.addEventListener('click', openCfg); slot.appendChild(b); }
  document.querySelectorAll('[data-ck-open]').forEach(b => b.addEventListener('click', openCfg));

  apply();
  if (!st) setTimeout(openBar, 900);
})();
