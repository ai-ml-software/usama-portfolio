const hero = document.querySelector('.hero');
const motion = matchMedia('(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)');
if (hero) {
  const layers = [...hero.querySelectorAll('.earth,.art svg,.portrait,.years,.remote,.stack')];
  const depths = [-15, 24, 7, 17, -21, 14];
  let frame = 0;
  let horizontal = 0, vertical = 0, goalX = 0, goalY = 0;
  function paint() {
    horizontal += (goalX - horizontal) * .13;
    vertical += (goalY - vertical) * .13;
    frame = 0;
    if (Math.abs(goalX-horizontal) + Math.abs(goalY-vertical) > .002) {
      frame = requestAnimationFrame(paint);
    } else {
      horizontal = goalX;
      vertical = goalY;
    }
    layers.forEach((layer, index) => {
      const depth = depths[index];
      const tilt = index === 1 ? horizontal * 9 : index === 0 ? horizontal * -4 : 0;
      layer.style.transform = `translate3d(${horizontal*depth}px,${vertical*depth*.6}px,0) rotate(${tilt}deg)`;
    });
    hero.style.setProperty('--beam-x', `${50 + horizontal*50}%`);
    hero.style.setProperty('--beam-y', `${50 + vertical*50}%`);
  }
  hero.addEventListener('pointermove', event => {
    if (!motion.matches || event.pointerType === 'touch') return;
    const bounds = hero.getBoundingClientRect();
    goalX = 2*(event.clientX-bounds.left)/bounds.width-1;
    goalY = 2*(event.clientY-bounds.top)/bounds.height-1;
    if (!frame) frame = requestAnimationFrame(paint);
  });
  function reset() {
    goalX = goalY = 0;
    if (!motion.matches) horizontal = vertical = 0;
    if (!frame) frame = requestAnimationFrame(paint);
  }
  hero.addEventListener('pointerleave', reset);
  motion.addEventListener('change', reset);
}

const menu = document.querySelector('#menu');
if (menu) {
  const toggle = document.querySelector('#toggle');
  const compact = matchMedia('(max-width: 980px)');
  function setMenu(open) {
    toggle.hidden = !compact.matches;
    toggle.setAttribute('aria-expanded', String(open));
    toggle.textContent = open ? 'Close' : 'Menu';
    menu.hidden = compact.matches && !open;
  }
  setMenu(false);
  compact.addEventListener('change', () => setMenu(false));
  toggle.onclick = () => setMenu(menu.hidden);
  menu.addEventListener('click', event => {
    const link = event.target.closest('a');
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    const destination = document.querySelector(link.hash);
    if (!destination) return;
    setMenu(false);
    destination.tabIndex = -1;
    destination.focus({preventScroll: true});
  });
  document.addEventListener('click', event => {
    if (event.target !== toggle) setMenu(false);
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && compact.matches && !menu.hidden) {
      setMenu(false);
      toggle.focus();
    }
  });
  document.addEventListener('focusin', event => {
    if (event.target !== toggle && !menu.contains(event.target)) setMenu(false);
  });
  function markCurrent() {
    for (const link of menu.children) {
      if (link.hash === (location.hash || '#home')) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    }
  }
  markCurrent();
  window.addEventListener('hashchange', markCurrent);
  const filters = document.querySelector('.filters');
  filters.hidden = false;
  filters.onclick = event => {
    const selected = event.target.closest('button');
    if (!selected) return;
    for (const button of filters.children) button.setAttribute('aria-pressed', String(button === selected));
    for (const card of document.querySelectorAll('.project')) {
      card.hidden = selected.textContent !== 'All' && card.dataset.kind !== selected.textContent;
    }
  };
  const more = document.querySelector('#more');
  const websites = [...document.querySelectorAll('#directory .site-card')];
  more.hidden = false;
  websites.slice(8).forEach(link => link.hidden = true);
  more.onclick = () => {
    const next = websites.filter(link => link.hidden).slice(0, 6);
    next.forEach(link => link.hidden = false);
    if (!next[0].matches('a')) next[0].tabIndex = -1;
    next[0].focus();
    more.hidden = !websites.some(link => link.hidden);
  };
}

if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const reveal = new IntersectionObserver(entries => {
    entries.filter(entry => entry.isIntersecting).forEach(({target}, index) => {
      target.animate([{opacity: 0.3, translate: '0 18px'}, {opacity: 1, translate: '0 0'}], {
        duration: 500, delay: index % 3 * 55, easing: 'ease-out', fill: 'backwards'
      });
      reveal.unobserve(target);
    });
  });
  document.querySelectorAll('.service,.project,article,.world h2,figure').forEach(node => reveal.observe(node));
}

// Role slider
const roleSlider = document.querySelector('.role-slider');
if (roleSlider) {
  const items = [...roleSlider.querySelectorAll('li')];
  let active = 0;
  items[0].classList.add('active');
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
    setInterval(() => {
      items[active].classList.remove('active');
      active = (active + 1) % items.length;
      items[active].classList.add('active');
    }, 2200);
  }
}

// Dark mode toggle
const themeToggle = document.querySelector('.theme-toggle');
const applyTheme = theme => {
  document.documentElement.setAttribute('data-theme', theme);
  localStorage.setItem('theme', theme);
  if (themeToggle) themeToggle.textContent = theme === 'dark' ? 'Light mode' : 'Dark mode';
};
const savedTheme = localStorage.getItem('theme') || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
applyTheme(savedTheme);
if (themeToggle) themeToggle.addEventListener('click', () => applyTheme(document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark'));

// Fire cursor canvas: mouse devices only, created on first move, sleeps when idle
if (motion.matches) {
  let canvas, ctx, w = 0, h = 0, mx = 0, my = 0, running = false, glowLife = 0;
  const particles = [];
  const resize = () => { w = canvas.width = window.innerWidth; h = canvas.height = window.innerHeight; };
  const tick = () => {
    ctx.globalCompositeOperation = 'source-over';
    ctx.clearRect(0, 0, w, h);
    ctx.globalCompositeOperation = 'lighter';
    for (let i = particles.length - 1; i >= 0; i--) {
      const p = particles[i];
      p.x += p.vx; p.y += p.vy; p.vy -= .02; p.life -= .025;
      if (p.life <= 0) { particles.splice(i, 1); continue; }
      const g = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.size * 4);
      g.addColorStop(0, `rgba(255,200,80,${p.life})`);
      g.addColorStop(.4, `rgba(255,90,20,${p.life * .6})`);
      g.addColorStop(1, 'rgba(80,10,0,0)');
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.size * 4, 0, Math.PI * 2);
      ctx.fill();
    }
    glowLife = Math.max(0, glowLife - .02);
    if (glowLife > 0) {
      const glow = ctx.createRadialGradient(mx, my, 0, mx, my, 90);
      glow.addColorStop(0, `rgba(255,180,60,${.35 * glowLife})`);
      glow.addColorStop(1, 'rgba(255,80,10,0)');
      ctx.fillStyle = glow;
      ctx.beginPath();
      ctx.arc(mx, my, 90, 0, Math.PI * 2);
      ctx.fill();
    }
    running = particles.length > 0 || glowLife > 0;
    if (running) requestAnimationFrame(tick);
  };
  window.addEventListener('pointermove', e => {
    if (e.pointerType === 'touch' || !motion.matches) return;
    if (!canvas) {
      canvas = document.createElement('canvas');
      canvas.id = 'fire-canvas';
      document.body.appendChild(canvas);
      ctx = canvas.getContext('2d');
      resize();
      window.addEventListener('resize', resize);
    }
    mx = e.clientX; my = e.clientY; glowLife = 1;
    for (let i = 0; i < 6; i++) particles.push({x: mx, y: my, vx: (Math.random() - .5) * 2, vy: (Math.random() - .5) * 2 - 1, life: 1, size: Math.random() * 3 + 1.5});
    if (!running) { running = true; requestAnimationFrame(tick); }
  }, {passive: true});
}

// Bottom tab bar active state (mobile app feel)
const bottomNav = document.querySelector('.bottom-nav');
if (bottomNav) {
  const tabs = [...bottomNav.querySelectorAll('a')];
  const sections = tabs.map(t => document.querySelector(t.getAttribute('href'))).filter(Boolean);
  function updateTab() {
    let current = sections[0];
    const y = window.scrollY + 120;
    for (const s of sections) {
      if (s.offsetTop <= y) current = s;
    }
    tabs.forEach(t => t.classList.toggle('active', t.getAttribute('href') === '#' + current.id));
  }
  let tabFrame = 0;
  const queueTab = () => { if (!tabFrame) tabFrame = requestAnimationFrame(() => { tabFrame = 0; updateTab(); }); };
  window.addEventListener('scroll', queueTab, {passive: true});
  window.addEventListener('load', queueTab);
  tabs.forEach(t => t.addEventListener('click', () => setTimeout(updateTab, 400)));
}

// Product catalogue: category filtering plus progressive reveal without a network request.
const catalogue = document.querySelector('#product-catalog');
if (catalogue) {
  const cards = [...catalogue.querySelectorAll('.catalog-card')];
  const filters = [...document.querySelectorAll('.catalog-filters [data-filter]')];
  const more = document.querySelector('#catalog-more');
  const status = document.querySelector('#catalog-status');
  let activeCategory = 'all';
  const visibleLimit = 8;
  function renderCatalog(reset = false, announce = false) {
    if (reset) catalogue.dataset.shown = String(visibleLimit);
    const shown = Number(catalogue.dataset.shown || visibleLimit);
    let eligible = 0;
    for (const card of cards) {
      const matches = activeCategory === 'all' || card.dataset.category === activeCategory;
      card.hidden = !matches || eligible >= shown;
      if (matches) eligible++;
    }
    more.hidden = eligible <= shown;
    const visible = Math.min(shown, eligible);
    const categoryName = activeCategory === 'all' ? 'all categories' : activeCategory;
    if (announce) status.textContent = `Showing ${visible} of ${eligible} products in ${categoryName}.`;
  }
  filters.forEach(button => button.addEventListener('click', () => {
    activeCategory = button.dataset.filter;
    filters.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    renderCatalog(true, true);
  }));
  more.addEventListener('click', () => {
    catalogue.dataset.shown = String(Number(catalogue.dataset.shown || visibleLimit) + 4);
    renderCatalog(false, true);
  });
  renderCatalog(true);
}
