{
  const all = (sel, el = document) => [...el.querySelectorAll(sel)];
  const video = (id) => document.getElementById('v-' + id);
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const held = new Set(); // recordings the reader paused

  // Recordings: they play while in view, light up their captions, and can be paused
  const label = (id) => {
    const b = document.querySelector(`.pause[data-for="${id}"]`);
    if (b) b.textContent = video(id).paused ? 'Play' : 'Pause';
  };
  const mark = (id, t) => {
    const items = all(`.steps[data-for="${id}"] li`);
    const now = items.findLastIndex ? items.findLastIndex((li) => t >= +li.dataset.t) : 0;
    items.forEach((li, i) => li.classList.toggle('on', i === now));
  };
  const play = (v) => v.play().catch(() => {});
  const seen = new IntersectionObserver((entries) => {
    for (const { target: v, isIntersecting } of entries) {
      if (!isIntersecting) v.pause();
      else if (!still && !held.has(v.id)) play(v);
    }
  }, { threshold: 0.35 });
  for (const v of all('video')) {
    const id = v.id.slice(2);
    if (id === 'sofa') continue; // follows the computer's recording, below
    v.addEventListener('timeupdate', () => mark(id, v.currentTime));
    v.addEventListener('play', () => label(id));
    v.addEventListener('pause', () => label(id));
    label(id);
    mark(id, 0);
    seen.observe(v);
  }
  for (const b of all('.pause')) {
    b.addEventListener('click', () => {
      const v = video(b.dataset.for);
      if (v.paused) { held.delete(v.id); play(v); } else { held.add(v.id); v.pause(); }
    });
  }
  const desk = video('desk'), sofa = video('sofa');
  if (desk && sofa) {
    desk.addEventListener('play', () => { sofa.currentTime = desk.currentTime; play(sofa); });
    desk.addEventListener('pause', () => sofa.pause());
    desk.addEventListener('timeupdate', () => {
      if (Math.abs(sofa.currentTime - desk.currentTime) > 0.2) sofa.currentTime = desk.currentTime;
    });
  }

  // Tabs
  for (const list of all('.tabs')) {
    const tabs = all('[role=tab]', list);
    const show = (tab) => tabs.forEach((t) => {
      const on = t === tab;
      t.setAttribute('aria-selected', on);
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).classList.toggle('off', !on);
    });
    list.addEventListener('click', (e) => { const t = e.target.closest('[role=tab]'); if (t) show(t); });
    list.addEventListener('keydown', (e) => {
      const i = tabs.indexOf(document.activeElement), n = tabs.length;
      const to = { ArrowRight: (i + 1) % n, ArrowLeft: (i + n - 1) % n, Home: 0, End: n - 1 }[e.key];
      if (i < 0 || to === undefined) return;
      e.preventDefault();
      show(tabs[to]);
      tabs[to].focus();
    });
    if (list.closest('#install') && /Win|Linux/.test(navigator.platform) && !/Android/.test(navigator.userAgent)) {
      show(document.getElementById(/Win/.test(navigator.platform) ? 't-win' : 't-linux'));
    }
  }

  // Copy buttons
  for (const box of all('.cmd')) {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'copy';
    b.textContent = 'Copy';
    b.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(box.querySelector('pre').textContent); b.textContent = 'Copied'; }
      catch { b.textContent = 'Select the text to copy it'; }
      setTimeout(() => { b.textContent = 'Copy'; }, 1800);
    });
    box.append(b);
  }

  // Latest release: the build can be hours behind, so ask GitHub. Without an answer the built line stays.
  const release = document.getElementById('release');
  if (release) {
    fetch('https://api.github.com/repos/gchen19/uptelier/releases/latest')
      .then((r) => (r.ok ? r.json() : {}))
      .then(({ tag_name: tag = '', html_url: url = '' }) => {
        if (!/^v\d[\w.+-]*$/.test(tag) || !url.startsWith('https://github.com/gchen19/uptelier/releases/')) return;
        release.textContent = tag;
        release.href = url;
      })
      .catch(() => {});
  }
}
