/* Reparte las tarjetas de cada rejilla para que no quede ninguna "cojita":
   filas completas siempre; si el total no cuadra, la última fila se reparte a todo el ancho. */
(() => {
  const SEL = '.bens, .packs, .hifu-res:not(.tall), .grid, .care3';
  const MIN = { bens: 250, packs: 230, 'hifu-res': 300, grid: 270, care3: 250 };
  const gcd = (a, b) => b ? gcd(b, a % b) : a;
  const key = el => Object.keys(MIN).find(k => el.classList.contains(k));

  function choose(n, m, W, gap) {
    if (m <= 1 || n < 2) return null;
    const wOk = c => (W - (c - 1) * gap) / c >= (MIN_CUR - 40);
    let best = null;
    for (let c = m; c >= 2; c--) if (n % c === 0) return { c, r: 0 };       // filas completas
    for (let c = m + 1; c >= 2; c--) {                                      // última fila con 2 o más
      const r = n % c;
      if (r >= 2 && (c <= m || wOk(c))) { if (!best || c <= m && best.c > m || (c <= m === best.c <= m && r > best.r)) best = { c, r }; }
    }
    return best || { c: m, r: n % m };
  }
  let MIN_CUR = 250;

  function fit(el) {
    el.style.gridTemplateColumns = '';
    const kids = [...el.children].filter(k => k.offsetParent !== null || getComputedStyle(k).position === 'fixed');
    [...el.children].forEach(k => { k.style.gridColumn = ''; });
    if (el.classList.contains('hifu-res') || el.classList.contains('packs') || el.classList.contains('grid') || el.classList.contains('bens') || el.classList.contains('steps') || el.classList.contains('care3')) {}
    const k = key(el); MIN_CUR = MIN[k] || 250;
    const cs = getComputedStyle(el);
    const gap = parseFloat(cs.columnGap) || 0, W = el.clientWidth, n = kids.length;
    if (!W || n < 2) return;
    let m = Math.max(1, Math.floor((W + gap) / (MIN_CUR + gap)));
    if (k === 'bens' || k === 'care3') m = Math.min(m, 3);
    const pick = choose(n, m, W, gap);
    if (!pick) { el.style.gridTemplateColumns = '1fr'; return; }
    const { c, r } = pick;
    if (!r) { el.style.gridTemplateColumns = `repeat(${c},minmax(0,1fr))`; return; }
    const T = c * r / gcd(c, r), reg = T / c, last = T / r, full = n - r;
    el.style.gridTemplateColumns = `repeat(${T},minmax(0,1fr))`;
    kids.forEach((kid, i) => { kid.style.gridColumn = `span ${i < full ? reg : last}`; });
  }

  const els = [...document.querySelectorAll(SEL)].filter(e => e.children.length > 1);
  const run = () => els.forEach(fit);
  let raf; const later = () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(run); };
  run();
  if ('ResizeObserver' in window) { const ro = new ResizeObserver(later); els.forEach(e => ro.observe(e)); }
  addEventListener('resize', later);
  addEventListener('load', run);
  document.addEventListener('click', e => { if (e.target.closest('.tab')) { setTimeout(run, 60); setTimeout(run, 700); } });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(run);
})();
