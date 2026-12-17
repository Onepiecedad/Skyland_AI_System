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
