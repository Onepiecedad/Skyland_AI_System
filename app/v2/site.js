/* skylandai.se: language choice, header, parallax and reveal. No dependencies. */
{
  const lang = document.documentElement.lang;
  const KEY = 'skyland_lang_choice'; // set only when the visitor picks a language
  const get = () => { try { return localStorage.getItem(KEY); } catch (e) { return null; } };
  const set = v => { try { localStorage.setItem(KEY, v); } catch (e) {} };

  document.querySelectorAll('.lang a').forEach(a => a.addEventListener('click', () => set(a.dataset.l)));

  // First visit follows the browser; a choice in the switch wins after that.
  // Redirects once per tab session at most, and never for crawlers.
  const want = get() || ((navigator.language || '').toLowerCase().startsWith('sv') ? 'sv' : 'en');
  const alt = document.querySelector('.lang a[data-l="' + want + '"]');
  let redirected = true;
  try { redirected = !!sessionStorage.getItem('skyland_redirected'); if (!redirected) sessionStorage.setItem('skyland_redirected', '1'); } catch (e) {}
  if (want !== lang && alt && !redirected && !/bot|crawl|spider|lighthouse/i.test(navigator.userAgent)) location.replace(alt.getAttribute('href'));

  const hd = document.querySelector('.hd'), menu = document.querySelector('.menu'), nav = document.querySelector('.nav');
  menu && menu.addEventListener('click', () => { const o = nav.classList.toggle('open'); menu.setAttribute('aria-expanded', o); });
  nav && nav.addEventListener('click', e => { if (e.target.closest('a')) nav.classList.remove('open'); });

  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const layers = [...document.querySelectorAll('[data-speed]')];
  let tick = false;
  function frame() {
    hd && hd.classList.toggle('solid', scrollY > 40 || !!hd.dataset.fixed);
    if (!calm) for (const el of layers) {
      const r = el.parentElement.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) continue;
      el.style.transform = 'translate3d(0,' + ((r.top + r.height / 2 - innerHeight / 2) * -parseFloat(el.dataset.speed)).toFixed(1) + 'px,0)';
    }
    tick = false;
  }
  addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(frame); } }, { passive: true });
  addEventListener('resize', frame); frame();

  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12, rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('.rv').forEach(el => io.observe(el));
}

/* Hero galleries: swipe (native scroll-snap), dots, arrow keys, tap to enlarge in a lightbox that also swipes. */
function wire(track, dots) {
  const slides = [...track.children];
  const idx = () => Math.round(track.scrollLeft / Math.max(1, track.clientWidth));
  const go = (i, smooth) => { i = Math.max(0, Math.min(slides.length - 1, i)); track.scrollTo({ left: i * track.clientWidth, behavior: smooth === false ? 'auto' : 'smooth' }); };
  const sync = () => { const i = idx(); dots.forEach((d, n) => n === i ? d.setAttribute('aria-current', 'true') : d.removeAttribute('aria-current')); };
  dots.forEach((d, n) => d.addEventListener('click', () => go(n)));
  track.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { e.preventDefault(); go(idx() + 1); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(idx() - 1); } });
  let t; track.addEventListener('scroll', () => { clearTimeout(t); t = setTimeout(sync, 60); }, { passive: true });
  sync();
  return { go, idx };
}
document.querySelectorAll('.gal').forEach(g => {
  const track = g.querySelector('.car'), dots = [...g.querySelectorAll('.dots button')];
  const main = wire(track, dots);
  track.querySelectorAll('.zoom').forEach((z, n) => z.addEventListener('click', () => {
    const lb = document.createElement('div');
    lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true');
    const imgs = [...track.querySelectorAll('img')];
    lb.innerHTML = '<button class="x" type="button" aria-label="' + (document.documentElement.lang === 'sv' ? 'Stäng' : 'Close') + '">×</button><div class="car" tabindex="0"></div><div class="dots"></div>';
    const lt = lb.querySelector('.car'), ld = lb.querySelector('.dots');
    imgs.forEach((im, i) => {
      const f = document.createElement('figure'); const c = im.cloneNode(); c.removeAttribute('loading'); f.appendChild(c); lt.appendChild(f);
      const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', (i + 1) + ' / ' + imgs.length); ld.appendChild(b);
    });
    document.body.appendChild(lb); document.body.style.overflow = 'hidden';
    const box = wire(lt, [...ld.children]); box.go(n, false); lt.focus();
    const close = () => { main.go(box.idx(), false); lb.remove(); document.body.style.overflow = ''; z.focus(); removeEventListener('keydown', esc); };
    const esc = e => { if (e.key === 'Escape') close(); };
    addEventListener('keydown', esc);
    lb.querySelector('.x').addEventListener('click', close);
    lb.addEventListener('click', e => { if (e.target === lb || e.target.tagName === 'FIGURE') close(); });
  }));
});

/* Scroll to top: shown once the visitor is past the first screen. */
(() => {
  const sv = document.documentElement.lang === 'sv';
  const b = document.createElement('button');
  b.type = 'button'; b.className = 'totop';
  b.setAttribute('aria-label', sv ? 'Till toppen' : 'Back to top');
  b.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>';
  document.body.appendChild(b);
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  b.addEventListener('click', () => { scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });
  let t = false;
  const upd = () => { b.classList.toggle('on', scrollY > innerHeight * 0.9); t = false; };
  addEventListener('scroll', () => { if (!t) { t = true; requestAnimationFrame(upd); } }, { passive: true });
  upd();
})();
