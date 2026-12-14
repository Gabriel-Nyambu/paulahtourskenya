/* African Nature Trek Safaris: menu, filters, price calculator and enquiry form. No dependencies. */
{
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const WA = '254700000000';
  const EMAIL = 'info@africannaturetreksafaris.com';

  // Mobile menu: full-screen panel with accordion submenus
  const btn = $('.menu-btn'), nav = $('#nav');
  const mq = window.matchMedia('(max-width: 980px)');
  const setMenu = open => {
    if (!btn || !nav) return;
    nav.classList.toggle('open', open);
    btn.setAttribute('aria-expanded', open);
    btn.setAttribute('aria-label', open ? 'Close menu' : 'Menu');
    document.documentElement.classList.toggle('menu-open', open);
    if (!open) $$('.dd.open', nav).forEach(d => { d.classList.remove('open'); $('button', d).setAttribute('aria-expanded', 'false'); });
  };
  if (btn && nav) {
    btn.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
    nav.addEventListener('click', ev => { if (ev.target.closest('a') && mq.matches) setMenu(false); });
    document.addEventListener('keydown', ev => {
      if (ev.key === 'Escape' && nav.classList.contains('open')) { setMenu(false); btn.focus(); }
    });
    const onChange = () => { if (!mq.matches) setMenu(false); };
    mq.addEventListener ? mq.addEventListener('change', onChange) : mq.addListener(onChange);
  }
  $$('.dd>button').forEach(b => b.addEventListener('click', () => {
    const dd = b.parentElement, open = !dd.classList.contains('open');
    if (mq.matches) $$('.dd.open', nav).forEach(d => { if (d !== dd) { d.classList.remove('open'); $('button', d).setAttribute('aria-expanded', 'false'); } });
    dd.classList.toggle('open', open);
    b.setAttribute('aria-expanded', open);
  }));

  // Horizontal scrollers with buttons and arrow keys
  $$('[data-scroller]').forEach(box => {
    const track = $('#' + box.dataset.scroller);
    if (!track) return;
    const go = d => track.scrollBy({ left: d * track.clientWidth * 0.8, behavior: 'smooth' });
    $$('button', box).forEach(b => b.addEventListener('click', () => go(+b.dataset.dir)));
    track.tabIndex = 0;
    track.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); }
    });
  });

  // Itinerary filters (itineraries.html): destination, style and duration. A #kenya style hash preselects.
  const grid = $('#trip-list');
  if (grid) {
    const state = { c: 'all', s: 'all', d: 'all' };
    const apply = () => {
      let n = 0;
      $$('.trip', grid).forEach(t => {
        const ok = (state.c === 'all' || t.dataset.c.split(' ').includes(state.c)) &&
                   (state.s === 'all' || t.dataset.s === state.s) &&
                   (state.d === 'all' || t.dataset.d === state.d);
        t.hidden = !ok;
        if (ok) n++;
      });
      $('#trip-count').textContent = n ? n + (n === 1 ? ' itinerary' : ' itineraries') : 'No itinerary matches yet: tell us what you want and we will design it.';
      $$('.filters button').forEach(b => b.setAttribute('aria-pressed', state[b.dataset.k] === b.dataset.v));
    };
    $$('.filters button').forEach(b => b.addEventListener('click', () => { state[b.dataset.k] = b.dataset.v; apply(); }));
    const h = location.hash.slice(1);
    if (['kenya', 'tanzania', 'rwanda', 'uganda', 'multi'].includes(h)) state.c = h;
    if (['classic', 'family', 'adventure', 'honeymoon', 'beach'].includes(h)) state.s = h;
    if (h === 'short') state.d = 's';
    if (h === 'medium') state.d = 'm';
    if (h === 'long') state.d = 'l';
    apply();
  }

  // Home finder: send to itineraries.html with a filter hash
  const finder = $('#finder');
  if (finder) finder.addEventListener('submit', e => {
    e.preventDefault();
    const c = $('#f-dest').value, d = $('#f-len').value, st = $('#f-veh').value;
    location.href = 'itineraries.html' + (c !== 'all' ? '#' + c : st !== 'all' ? '#' + st : d !== 'all' ? '#' + d : '');
  });

  // Trip price calculator
  const calc = $('#calc');
  if (calc) {
    const prices = JSON.parse(calc.dataset.prices);
    const out = $('#calc-out');
    const run = () => {
      const v = $('#c-vehicle').value, p = +$('#c-pax').value;
      const pp = prices[v] && prices[v][p];
      if (!pp) { out.innerHTML = '<p>That combination is quoted on request.</p>'; return; }
      out.innerHTML = '';
      const b = document.createElement('b'); b.textContent = '$' + pp.toLocaleString('en-US') + ' per person';
      const s = document.createElement('p'); s.textContent = '$' + (pp * p).toLocaleString('en-US') + ' for ' + p + ' adults sharing, in USD';
      out.append(b, s);
    };
    $$('select', calc).forEach(s => s.addEventListener('change', run));
    run();
  }

  // Enquiry form: builds the message, then hands it to WhatsApp or email.
  const form = $('#enquiry');
  if (form) {
    const trip = location.hash.slice(1);
    if (trip && $('#e-trip option[value="' + CSS.escape(trip) + '"]')) $('#e-trip').value = trip;
    form.addEventListener('submit', e => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      const f = new FormData(form);
      const countries = f.getAll('countries').join(', ') || 'Not sure yet';
      const tripSel = $('#e-trip');
      const lines = [
        'Safari enquiry from africannaturetreksafaris.com',
        'Name: ' + f.get('name'),
        'Email: ' + f.get('email'),
        'Phone / WhatsApp: ' + (f.get('phone') || '-'),
        'Safari: ' + tripSel.options[tripSel.selectedIndex].text,
        'Destinations: ' + countries,
        'Travel month: ' + (f.get('month') || '-') + ', nights: ' + (f.get('nights') || '-'),
        'Adults: ' + f.get('adults') + ', children: ' + f.get('children'),
        'Vehicle: ' + f.get('vehicle'),
        'Budget per person: ' + f.get('budget'),
        'Notes: ' + (f.get('message') || '-')
      ];
      const text = lines.join('\n');
      $('#sent-text').textContent = text;
      $('#sent-wa').href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(text);
      $('#sent-mail').href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('Safari enquiry: ' + f.get('name')) + '&body=' + encodeURIComponent(text);
      $('#sent').classList.add('show');
      $('#sent').scrollIntoView({ behavior: 'smooth', block: 'center' });
      try { localStorage.setItem('ant-enquiry', JSON.stringify(Object.fromEntries(f))); } catch (_) {}
    });
    const copy = $('#sent-copy');
    if (copy) copy.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText($('#sent-text').textContent); copy.textContent = 'Copied'; }
      catch (_) { copy.textContent = 'Select the text above to copy'; }
    });
  }
}

/* ---------- v4: motion, live month panel, month tabs, day-by-day ---------- */
{
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('js');

  // Scroll reveal: tag common blocks, stagger siblings
  const sel = '.head, .trip, .dest, .pcard, .why>div, .svc>div, .faq details, .facts, .exp>a, .wild article, .trust>div, .gcards>a, .prac>div, .parks article, .tier, .notes article, .mtabs, .tbl-wrap, .quote, .split>figure';
  $$(sel).forEach(el => {
    if (el.closest('.hero')) return;
    el.classList.add('rv');
    if (!el.style.getPropertyValue('--i')) {
      const sibs = [...el.parentElement.children].filter(x => x.matches(sel));
      el.style.setProperty('--i', Math.min(sibs.indexOf(el), 6));
    }
  });
  const rvs = $$('.rv');
  if (reduce || !('IntersectionObserver' in window)) rvs.forEach(el => el.classList.add('in'));
  else {
    const io = new IntersectionObserver(es => es.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
    }), { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rvs.forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.top < innerHeight && r.bottom > 0) el.classList.add('in'); else io.observe(el);
    });
  }

  // Count-up numbers
  const counters = $$('[data-count]');
  if (counters.length && !reduce && 'IntersectionObserver' in window) {
    const co = new IntersectionObserver(es => es.forEach(en => {
      if (!en.isIntersecting) return;
      co.unobserve(en.target);
      const el = en.target, end = +el.dataset.count, t0 = performance.now(), dur = 1400;
      const step = t => {
        const k = Math.min((t - t0) / dur, 1), v = Math.round(end * (1 - Math.pow(1 - k, 3)));
        el.textContent = v;
        if (k < 1) requestAnimationFrame(step);
      };
      el.textContent = '0';
      requestAnimationFrame(step);
    }), { threshold: 0.5 });
    counters.forEach(c => co.observe(c));
  }

  // Scroll-linked: progress bar, sticky header shadow, parallax, back-to-top, day timeline, sub-nav highlight
  const head = $('.site-head'), prog = $('.progress'), top = $('.totop');
  const bands = $$('.cta-band');
  const days = $('.days'), dayItems = $$('.day');
  const subLinks = $$('.subnav a, .toc a');
  const targets = subLinks.map(a => $(a.getAttribute('href'))).filter(Boolean);
  let ticking = false;
  const onScroll = () => {
    ticking = false;
    const y = scrollY, h = document.documentElement.scrollHeight - innerHeight;
    if (prog) prog.style.setProperty('--sp', h > 0 ? (y / h).toFixed(4) : 0);
    if (head) head.classList.toggle('scrolled', y > 10);
    if (top) top.classList.toggle('show', y > innerHeight);
    if (!reduce) bands.forEach(b => {
      const r = b.getBoundingClientRect();
      if (r.bottom > 0 && r.top < innerHeight) b.style.setProperty('--py', ((r.top + r.height / 2 - innerHeight / 2) * -0.12).toFixed(1) + 'px');
    });
    if (days) {
      const r = days.getBoundingClientRect();
      const p = Math.min(Math.max((innerHeight * 0.6 - r.top) / r.height, 0), 1);
      days.style.setProperty('--p', p.toFixed(3));
      dayItems.forEach(d => d.classList.toggle('lit', d.getBoundingClientRect().top < innerHeight * 0.6));
    }
    if (targets.length) {
      let cur = null;
      targets.forEach(t => { if (t.getBoundingClientRect().top < 160) cur = t.id; });
      subLinks.forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + cur));
    }
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener('resize', onScroll);
  onScroll();
  if (top) top.addEventListener('click', () => scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }));

  // Expand / collapse all days
  const tog = $('[data-toggle-days]');
  if (tog) tog.addEventListener('click', () => {
    const ds = $$('.day details'), open = ds.some(d => !d.open);
    ds.forEach(d => { d.open = open; });
    tog.textContent = open ? 'Collapse all days' : 'Expand all days';
  });
  // Opening a #day-N link opens that day
  const openHash = () => { const d = location.hash && $(location.hash + ' details'); if (d) d.open = true; };
  addEventListener('hashchange', openHash); openHash();

  // Month tabs (when-to-go.html): open on the current month, arrow keys move between tabs
  const mt = $('[data-months]');
  if (mt) {
    const tabs = $$('[role=tab]', mt);
    const show = (i, focus) => {
      tabs.forEach((t, j) => {
        t.setAttribute('aria-selected', j === i); t.tabIndex = j === i ? 0 : -1;
        $('#' + t.getAttribute('aria-controls')).hidden = j !== i;
      });
      if (focus) tabs[i].focus();
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => show(i));
      t.addEventListener('keydown', e => {
        if (e.key === 'ArrowRight') { e.preventDefault(); show((i + 1) % tabs.length, true); }
        if (e.key === 'ArrowLeft') { e.preventDefault(); show((i + tabs.length - 1) % tabs.length, true); }
      });
    });
    const now = new Date().getMonth();
    tabs[now].classList.add('now');
    show(now);
  }

  // Live "right now" panel (home): shows the current month's top pick
  const live = $('[data-live]');
  if (live) {
    try {
      const data = JSON.parse(live.dataset.live)[new Date().getMonth()];
      $('[data-live-month]', live).textContent = data[0];
      $('[data-live-where]', live).textContent = data[1];
      $('[data-live-why]', live).textContent = data[3];
      $('[data-live-link]', live).setAttribute('href', data[2] + '.html');
      const im = $('.now-img', live);
      if (im && data[4]) { im.src = 'images/' + data[4] + '.webp'; im.alt = 'Safari scene in ' + data[1]; }
    } catch (err) { /* keep the server-rendered month */ }
  }
}

// v18: hero slider with thumbnails, and floating header that sticks after scrolling
(() => {
  const s = document.querySelector('.hero.slider');
  if (s) {
    const data = JSON.parse(s.dataset.slides), im = s.querySelector('.slide-img'), link = s.querySelector('[data-slide-link]');
    const ths = [...s.querySelectorAll('.th')];
    let i = 0, timer;
    const show = n => {
      i = (n + data.length) % data.length;
      s.classList.add('fading');
      setTimeout(() => {
        im.src = 'images/' + data[i][1] + '.webp'; im.removeAttribute('srcset'); im.alt = data[i][2];
        link.textContent = data[i][0]; link.href = data[i][3];
        s.classList.remove('fading');
      }, 280);
      ths.forEach((t, k) => { t.classList.toggle('on', k === i); t.toggleAttribute('aria-current', k === i); });
    };
    const auto = () => { clearInterval(timer); if (!matchMedia('(prefers-reduced-motion: reduce)').matches) timer = setInterval(() => show(i + 1), 6000); };
    ths.forEach(t => t.addEventListener('click', () => { show(+t.dataset.i); auto(); }));
    s.querySelectorAll('.arr').forEach(b => b.addEventListener('click', () => { show(i + +b.dataset.dir); auto(); }));
    auto();
  }
  const head = document.querySelector('.site-head'), tb = document.querySelector('.topbar');
  if (head && tb) {
    document.documentElement.style.setProperty('--tb', tb.offsetHeight + 'px');
    const mq = matchMedia('(min-width: 981px)');
    const onScroll = () => head.classList.toggle('stuck', mq.matches && scrollY > 220);
    addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }
})();
