/* Vídeos diferidos: solo se descargan y reproducen cuando están cerca de la pantalla. */
(() => {
  const vs = [...document.querySelectorAll('video[data-src]')];
  const start = v => { if (!v.src) { v.src = v.dataset.src; v.load(); } const p = v.play(); if (p) p.catch(() => {}); };
  if (!('IntersectionObserver' in window)) { vs.forEach(start); return; }
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) start(e.target); else if (e.target.src) e.target.pause();
  }), { rootMargin: '300px 0px' });
  vs.forEach(v => io.observe(v));
})();
