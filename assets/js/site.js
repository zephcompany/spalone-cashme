/* Cash Me — interações e efeitos de scroll (JS puro; Lenis opcional para o scroll suave) */
(() => {
  const d = document, root = d.documentElement, W = window;
  root.classList.add('js');
  const fine = matchMedia('(pointer:fine)').matches;
  const reduce = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const desk = () => innerWidth > 960;
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const $ = (s, c = d) => c.querySelector(s), $$ = (s, c = d) => [...c.querySelectorAll(s)];

  /* ── idioma: textos gerados pelo script + escolha manual guardada ── */
  const LANG = (root.lang || 'en').slice(0, 2);
  const TXT = {
    en: { ans: n => `${n} ${n === 1 ? 'answer' : 'answers'}`, forq: q => ` for “${q}”`, personal: 'personal', business: 'business' },
    pt: { ans: n => `${n} ${n === 1 ? 'resposta' : 'respostas'}`, forq: q => ` para “${q}”`, personal: 'pessoal', business: 'empresarial' },
    es: { ans: n => `${n} ${n === 1 ? 'respuesta' : 'respuestas'}`, forq: q => ` para “${q}”`, personal: 'personal', business: 'de empresa' },
  }[LANG] || null;
  $$('[data-setlang]').forEach(a => a.addEventListener('click', () => { try { localStorage.setItem('cm-lang', a.dataset.setlang); } catch (e) {} }));

  /* ── viúvas: junta as duas últimas palavras de títulos, parágrafos e botões ── */
  $$('h1,h2,h3,p,li,summary,.btn>span').forEach(el => {
    const tw = d.createTreeWalker(el, NodeFilter.SHOW_TEXT); let last = null, n;
    while ((n = tw.nextNode())) if (n.textContent.trim()) last = n;
    if (!last || el.textContent.trim().split(/\s+/).length < 4) return;
    const t = last.textContent.replace(/\s+$/, ''), i = t.lastIndexOf(' ');
    if (i > 0 && t.length - i < 16) last.textContent = t.slice(0, i) + ' ' + t.slice(i + 1);
  });

  /* ── texturas: quadrados arredondados + granulado ── */
  const tilesSvg = () => {
    const o = [.05, .09, .12, .16, .22]; let r = '', s = 7; const rnd = () => (s = (s * 9301 + 49297) % 233280) / 233280;
    for (let y = 0; y < 6; y++) for (let x = 0; x < 6; x++) {
      const k = rnd(); if (k < .34) continue; const a = o[Math.floor(rnd() * o.length)];
      r += k > .88 ? `<rect x='${x * 80 + 4}' y='${y * 80 + 4}' width='72' height='72' rx='20' fill='none' stroke='#1f6feb' stroke-opacity='${a + .1}' stroke-width='1.4'/>`
                   : `<rect x='${x * 80 + 4}' y='${y * 80 + 4}' width='72' height='72' rx='20' fill='#1f6feb' fill-opacity='${a}'/>`;
    }
    return `url("data:image/svg+xml;utf8,${encodeURIComponent(`<svg xmlns='http://www.w3.org/2000/svg' width='480' height='480'>${r}</svg>`)}")`;
  };
  const tw = tilesSvg(); $$('.tiles').forEach(e => e.style.backgroundImage = tw);
  const grain = `url("data:image/svg+xml;utf8,${encodeURIComponent("<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .9 0'/></filter><rect width='100%' height='100%' filter='url(#n)'/></svg>")}")`;
  $$('.grain').forEach(e => e.style.backgroundImage = grain);

  /* ── scroll suave (só com mouse/trackpad) ── */
  let lenis = null;
  if (W.Lenis && fine && !reduce) {
    lenis = new W.Lenis({ lerp: .1 });
    const raf = t => { lenis.raf(t); requestAnimationFrame(raf); }; requestAnimationFrame(raf);
  }
  const scrollToY = y => lenis ? lenis.scrollTo(y) : W.scrollTo({ top: y, behavior: reduce ? 'auto' : 'smooth' });
  $$('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
    const t = a.getAttribute('href').length > 1 && $(a.getAttribute('href')); if (!t) return;
    e.preventDefault(); scrollToY(t.getBoundingClientRect().top + W.scrollY - 20);
  }));

  /* ── entradas ── */
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -12% 0px' });
  $$('[data-rv],.lines').forEach(e => io.observe(e));

  /* ── texto que acende palavra por palavra ── */
  const fills = $$('[data-fill]').map(el => {
    const split = node => [...node.childNodes].forEach(c => {
      if (c.nodeType === 3) {
        const f = d.createDocumentFragment();
        c.textContent.split(/( +)/).forEach(p => { if (!p) return; if (/^ +$/.test(p)) f.append(' '); else { const s = d.createElement('span'); s.className = 'w'; s.textContent = p; f.append(s); } });
        c.replaceWith(f);
      } else if (c.nodeType === 1) split(c);
    });
    split(el); return { el, ws: $$('.w', el) };
  });

  /* ── contadores ── */
  const cio = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; cio.unobserve(e.target);
    const el = e.target, to = +el.dataset.count, t0 = performance.now(), dur = 1400;
    if (reduce) { el.textContent = to; return; }
    const step = t => { const k = clamp((t - t0) / dur), v = Math.round(to * (1 - Math.pow(1 - k, 3))); el.textContent = v; if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  }), { threshold: .6 });
  $$('[data-count]').forEach(e => cio.observe(e));

  /* ── menu ── */
  const hd = $('.hd'), menu = $('.menu'), burger = $('.burger'); let menuOpen = false;
  const setMenu = v => { menuOpen = v; menu.classList.toggle('is-open', v); burger.setAttribute('aria-expanded', v); d.body.style.overflow = v ? 'hidden' : ''; lenis && (v ? lenis.stop() : lenis.start()); };
  burger && burger.addEventListener('click', () => setMenu(!menuOpen));
  $$('.menu a').forEach(a => a.addEventListener('click', () => setMenu(false)));
  addEventListener('keydown', e => e.key === 'Escape' && menuOpen && setMenu(false));
  const nav = $('.nav');
  if (nav) {
    const pill = $('.nav__pill', nav), cur = $('a[aria-current]', nav);
    const place = a => { if (!a) { pill.classList.remove('is-on'); return; } pill.style.width = a.offsetWidth + 'px'; pill.style.transform = `translateX(${a.offsetLeft}px)`; pill.classList.add('is-on'); };
    $$('a', nav).forEach(a => a.addEventListener('mouseenter', () => place(a)));
    nav.addEventListener('mouseleave', () => place(cur)); addEventListener('resize', () => place(cur));
    (d.fonts ? d.fonts.ready : Promise.resolve()).then(() => place(cur)); place(cur);
  }

  /* ── tour do app (preso) ── */
  const tour = $('[data-tour]'); let tourI = -1;
  const tItems = tour ? $$('.tour__item', tour) : [], tImgs = tour ? $$('.tour__phone img', tour) : [], tNum = tour && $('.tour__num b', tour);
  const setTour = i => {
    if (i === tourI) return; tourI = i;
    tItems.forEach((e, k) => e.classList.toggle('is-on', k === i)); tImgs.forEach((e, k) => e.classList.toggle('is-on', k === i));
    if (tNum) tNum.textContent = String(i + 1).padStart(2, '0');
  };
  tItems.forEach((it, i) => $('.tour__bt', it).addEventListener('click', () => {
    if (!desk()) return; const r = tour.getBoundingClientRect(), span = r.height - innerHeight;
    scrollToY(r.top + W.scrollY + span * ((i + .5) / tItems.length));
  }));

  /* ── galeria horizontal (presa) ── */
  const hs = $('[data-hs]'), hsRow = hs && $('.hs__row', hs), hsCount = hs && $('.hs__count b', hs), hsN = hs ? $$('.hs__card', hs).length : 0;
  const measure = () => { if (hs) hs.style.setProperty('--dist', desk() ? Math.max(0, hsRow.scrollWidth - innerWidth) : 0); };

  /* ── motor de scroll: escreve --p (passagem pela tela) e --pin (progresso do trecho preso) ── */
  const sc = $$('[data-scroll]'), pins = $$('[data-pin]');
  let lastY = W.scrollY, queued = false, vel = 0;
  const frame = () => {
    queued = false;
    const y = W.scrollY, vh = innerHeight, max = root.scrollHeight - vh;
    root.style.setProperty('--sp', max > 0 ? (y / max).toFixed(4) : 0);
    if (hd) {
      hd.classList.toggle('is-scrolled', y > 40);
      if (y > lastY + 4 && y > vh * .7 && !menuOpen) hd.classList.add('is-hidden');
      else if (y < lastY - 4 || y < vh * .7) hd.classList.remove('is-hidden');
    }
    vel = y - lastY; lastY = y;
    if (!reduce) {
      for (const el of sc) {
        const r = el.getBoundingClientRect(); if (r.bottom < -300 || r.top > vh + 300) continue;
        const p = el.dataset.scroll === 'out' ? clamp(-r.top / r.height) : clamp((vh - r.top) / (vh + r.height));
        el.style.setProperty('--p', p.toFixed(4));
      }
      for (const el of pins) {
        const r = el.getBoundingClientRect(); if (r.bottom < -300 || r.top > vh + 300) continue;
        const pin = clamp(-r.top / Math.max(1, r.height - vh));
        el.style.setProperty('--pin', pin.toFixed(4));
        if (el === tour && desk()) setTour(Math.min(tItems.length - 1, Math.floor(pin * tItems.length * .999)));
        if (el === hs && hsCount && desk()) hsCount.textContent = String(Math.min(hsN, 1 + Math.floor(pin * hsN * .999))).padStart(2, '0');
      }
    }
    for (const f of fills) {
      const r = f.el.getBoundingClientRect(); if (r.bottom < 0 || r.top > vh) continue;
      const k = reduce ? 1 : clamp((vh * .86 - r.top) / (vh * .5 + r.height * .6)), n = Math.round(k * f.ws.length);
      f.ws.forEach((w, i) => w.classList.toggle('on', i < n));
    }
  };
  const req = () => { if (!queued) { queued = true; requestAnimationFrame(frame); } };
  addEventListener('scroll', req, { passive: true });
  addEventListener('resize', () => { measure(); req(); });
  addEventListener('load', () => { measure(); req(); });
  if (tour) setTour(0);
  measure(); frame();

  /* ── faixa: anda sozinha e acelera com o scroll ── */
  $$('.mq__t').forEach(t => {
    let x = 0, on = false, dir = t.dataset.dir === 'r' ? 1 : -1;
    new IntersectionObserver(es => { on = es[0].isIntersecting; if (on) loop(); }).observe(t);
    const loop = () => {
      if (!on || reduce) return; const half = t.scrollWidth / 2;
      x += dir * (.55 + Math.min(14, Math.abs(vel)) * .22); vel *= .92;
      if (x <= -half) x += half; if (x > 0) x -= half;
      t.style.transform = `translate3d(${x}px,0,0)`; requestAnimationFrame(loop);
    };
  });

  /* ── FAQ: um aberto por vez ── */
  $$('.faq').forEach(f => $$('details', f).forEach(det => det.addEventListener('toggle', () => { if (det.open) $$('details[open]', f).forEach(o => o !== det && (o.open = false)); })));

  /* ── preços: Personal / Business ── */
  const tg = $('[data-toggle]');
  if (tg) {
    const bts = $$('button', tg), ind = $('i', tg);
    const set = v => {
      bts.forEach(b => { const on = b.dataset.v === v; b.setAttribute('aria-pressed', on); if (on) { ind.style.width = b.offsetWidth + 'px'; ind.style.transform = `translateX(${b.offsetLeft - 5}px)`; } });
      $$('[data-plan]').forEach(p => p.hidden = p.dataset.plan !== v);
      $$('[data-plan]:not([hidden]) [data-rv]').forEach(e => e.classList.add('in'));
    };
    bts.forEach(b => b.addEventListener('click', () => set(b.dataset.v)));
    const init = new URLSearchParams(location.search).get('type') === 'business' ? 'business' : 'personal';
    (d.fonts ? d.fonts.ready : Promise.resolve()).then(() => set(init)); set(init);
  }

  /* ── abrir conta: escolhe o tipo e mostra o que ter em mãos ── */
  const opts = $('[data-opts]');
  if (opts) {
    const set = v => {
      $$('[data-type]').forEach(e => e.hidden = e.dataset.type !== v);
      $$('[data-type-text]').forEach(e => e.textContent = TXT[v]);
      $$('[data-type-href]').forEach(a => a.href = a.dataset.typeHref.replace('{t}', v));
    };
    $$('input', opts).forEach(i => i.addEventListener('change', () => i.checked && set(i.value)));
    const init = new URLSearchParams(location.search).get('type') === 'business' ? 'business' : 'personal';
    const r = $(`input[value="${init}"]`, opts); if (r) r.checked = true; set(init);
  }

  /* ── ajuda: busca + filtro por tema ── */
  const help = $('[data-help]');
  if (help) {
    const input = $('#help-search'), tops = $$('.topics button', help), items = $$('.faq details', help), status = $('.help__status', help), empty = $('.empty', help);
    let cat = 'All';
    const run = () => {
      const q = input.value.toLowerCase().trim(); let n = 0;
      items.forEach(it => { const ok = (cat === 'All' || it.dataset.cat === cat) && it.textContent.toLowerCase().includes(q); it.hidden = !ok; if (ok) n++; });
      status.textContent = TXT.ans(n) + (q ? TXT.forq(input.value.trim()) : ''); empty.hidden = n > 0;
    };
    input.addEventListener('input', run);
    tops.forEach(b => b.addEventListener('click', () => { cat = b.dataset.cat; tops.forEach(x => x.setAttribute('aria-pressed', x === b)); run(); }));
    $('.empty button', help).addEventListener('click', () => { input.value = ''; cat = 'All'; tops.forEach((x, i) => x.setAttribute('aria-pressed', i === 0)); run(); });
    run();
  }

  $$('[data-year]').forEach(e => e.textContent = new Date().getFullYear());
})();
