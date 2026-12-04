(() => {
  'use strict';

  // 19 stops in Spread Mode (exact match to Polite_Confessions_Reader_Spreads.pdf)
  const SPREADS = [
    {
      src: 'assets/book/spreads/s00.webp',
      thumb: 'assets/book/thumbs/t00.webp',
      short: 'Cover',
      label: 'Front Cover',
      panoramic: false,
      caption: 'Front Cover — Polite Confessions: A human guide to AI folly, by Derek Bredensteiner.'
    },
    {
      src: 'assets/book/spreads/s01.webp',
      thumb: 'assets/book/thumbs/t01.webp',
      short: 'Half-Title',
      label: 'Half-Title · Page 1',
      panoramic: false,
      caption: 'Page 1 — Half-Title: Polite Confessions, with a small slate-blue bow tie.'
    },
    {
      src: 'assets/book/spreads/s02.webp',
      thumb: 'assets/book/thumbs/t02.webp',
      short: 'Title',
      label: 'Spread 1 · Pages 2–3',
      panoramic: true,
      caption: 'Spread 1 — Dedication (“For everyone who said You get the idea and poured another cup of coffee.”) and Full Title Page.'
    },
    {
      src: 'assets/book/spreads/s03.webp',
      thumb: 'assets/book/thumbs/t03.webp',
      short: 'Intro',
      label: 'Spread 2 · Pages 4–5',
      panoramic: true,
      caption: 'Spread 2 — “Everything okay?” / “Great question!” as ochre paint pools quietly around the Agent’s shoes.'
    },
    {
      src: 'assets/book/spreads/s04.webp',
      thumb: 'assets/book/thumbs/t04.webp',
      short: '01 · Scope',
      label: '01 · Pages 6–7',
      panoramic: true,
      caption: 'Entry 01 (Setup) — “Any storms ahead?” / “From what I can see…” as the Agent peers intently through a telescope.'
    },
    {
      src: 'assets/book/spreads/s05.webp',
      thumb: 'assets/book/thumbs/t05.webp',
      short: '01 · Cap',
      label: '01 · Pages 8–9',
      panoramic: true,
      caption: 'Entry 01 (Reveal) — Pulled back to reveal a snug ochre-gold lens cap still fastened over the front of the telescope: “…not a cloud in sight.”'
    },
    {
      src: 'assets/book/spreads/s06.webp',
      thumb: 'assets/book/thumbs/t06.webp',
      short: '02 · Basket',
      label: '02 · Pages 10–11',
      panoramic: true,
      caption: 'Entry 02 (Setup) — “Under budget and ready to fly?” beside a wicker balloon basket with four straight ropes rising off the page / “Lines are secure. I went with a lighter alternative.”'
    },
    {
      src: 'assets/book/spreads/s07.webp',
      thumb: 'assets/book/thumbs/t07.webp',
      short: '02 · Balloon',
      label: '02 · Pages 12–13',
      panoramic: true,
      caption: 'Entry 02 (Reveal) — Camera lifted to show all four ropes converging on a single tiny ochre-gold party balloon: “Same basic concept.”'
    },
    {
      src: 'assets/book/spreads/s08.webp',
      thumb: 'assets/book/thumbs/t08.webp',
      short: '03 · House',
      label: '03 · Pages 14–15',
      panoramic: true,
      caption: 'Entry 03 (Setup) — “Glad I said nothing fancy.” beside a charming finished cottage front / “To keep things simple, I stuck to the essentials.”'
    },
    {
      src: 'assets/book/spreads/s09.webp',
      thumb: 'assets/book/thumbs/t09.webp',
      short: '03 · Cutout',
      label: '03 · Pages 16–17',
      panoramic: true,
      caption: 'Entry 03 (Reveal) — Wordless rear walk-around revealing the house is a wafer-thin flat facade held upright by one diagonal ochre-gold wooden strut.'
    },
    {
      src: 'assets/book/spreads/s10.webp',
      thumb: 'assets/book/thumbs/t10.webp',
      short: '04 · Bust',
      label: '04 · Pages 18–19',
      panoramic: true,
      caption: 'Entry 04 (Setup) — “You restored it without a reference?” behind a classical marble bust on a pedestal / “Polished and sealed. I filled in a few gaps…”'
    },
    {
      src: 'assets/book/spreads/s11.webp',
      thumb: 'assets/book/thumbs/t11.webp',
      short: '04 · Note',
      label: '04 · Pages 20–21',
      panoramic: true,
      caption: 'Entry 04 (Reveal) — Front view of the marble bust revealing a blank face covered by a single slightly askew ochre-gold sticky note with a tiny smiley face: “…from context.”'
    },
    {
      src: 'assets/book/spreads/s12.webp',
      thumb: 'assets/book/thumbs/t12.webp',
      short: '05 · Bridge',
      label: '05 · Pages 22–23',
      panoramic: true,
      caption: 'Entry 05 (Setup) — “Can we cross?” on a clean level bridge extending off the right edge / “Anchored and level. I’ll leave the final step to you.”'
    },
    {
      src: 'assets/book/spreads/s13.webp',
      thumb: 'assets/book/thumbs/t13.webp',
      short: '05 · Plank',
      label: '05 · Pages 24–25',
      panoramic: true,
      caption: 'Entry 05 (Reveal) — Wordless wide pullback revealing the bridge ends halfway across a vast chasm while the Agent politely holds out one comically short ochre-gold plank.'
    },
    {
      src: 'assets/book/spreads/s14.webp',
      thumb: 'assets/book/thumbs/t14.webp',
      short: '06 · Vault',
      label: '06 · Pages 26–27',
      panoramic: true,
      caption: 'Entry 06 (Setup) — “Completely secure?” / “Every lock tested. The stronger test would be…”'
    },
    {
      src: 'assets/book/spreads/s15.webp',
      thumb: 'assets/book/thumbs/t15.webp',
      short: '06 · Door',
      label: '06 · Pages 28–29',
      panoramic: true,
      caption: 'Entry 06 (Reveal) — Wide view of the colossal vault with a propped-open side screen door and a stray golden dog trotting inside carrying a tennis ball: “…seeing if anything gets in.”'
    },
    {
      src: 'assets/book/spreads/s16.webp',
      thumb: 'assets/book/thumbs/t16.webp',
      short: 'Closing',
      label: 'Spread 15 · Pages 30–31',
      panoramic: true,
      caption: 'Spread 15 — The Human walks calmly off left with their coffee mug while the golden dog sits eagerly at the Agent’s shoes with its dropped tennis ball as the Agent stares levelly over its head: “Let me know if you need anything else.”'
    },
    {
      src: 'assets/book/spreads/s17.webp',
      thumb: 'assets/book/thumbs/t17.webp',
      short: 'Colophon',
      label: 'Colophon · Page 32',
      panoramic: false,
      caption: 'Page 32 — Quiet Colophon: Polite Confessions, Derek Bredensteiner.'
    },
    {
      src: 'assets/book/spreads/s18.webp',
      thumb: 'assets/book/thumbs/t18.webp',
      short: 'Back',
      label: 'Back Cover',
      panoramic: false,
      caption: 'Back Cover — Six polite confessions and a tiny propped-open screen door.'
    }
  ];

  // 34 trimmed 8.5"x8.5" square stops in Single-Page Mode (Cover + pp. 1–32 + Back)
  const SINGLE_PAGES = Array.from({ length: 34 }, (_, idx) => {
    const spreadIdx = pageToSpread(idx);
    let label = `Page ${idx} of 32`;
    if (idx === 0) label = 'Front Cover';
    else if (idx === 1) label = 'Page 1 · Half-Title';
    else if (idx === 32) label = 'Page 32 · Colophon';
    else if (idx === 33) label = 'Back Cover';
    return {
      src: `assets/book/pages/p${String(idx).padStart(2, '0')}.webp`,
      label,
      panoramic: false,
      caption: `${label} — ${SPREADS[spreadIdx].caption}`
    };
  });

  function spreadToPage(sIdx) {
    if (sIdx <= 1) return sIdx;
    if (sIdx >= 17) return sIdx + 15;
    return (sIdx - 1) * 2;
  }

  function pageToSpread(pIdx) {
    if (pIdx <= 1) return pIdx;
    if (pIdx >= 32) return pIdx - 15;
    return Math.floor(pIdx / 2) + 1;
  }

  const shell = document.getElementById('readerShell');
  const stage = document.getElementById('readerStage');
  const bookFrame = document.getElementById('bookFrame');
  const bookImage = document.getElementById('bookImage');
  const bookCaption = document.getElementById('bookCaption');
  const labelEl = document.getElementById('readerLabel');
  const counterEl = document.getElementById('readerCounter');
  const scrubber = document.getElementById('readerScrubber');
  const btnPrev = document.getElementById('btnPrev');
  const btnNext = document.getElementById('btnNext');
  const btnPrevBar = document.getElementById('btnPrevBar');
  const btnNextBar = document.getElementById('btnNextBar');
  const zonePrev = document.getElementById('zonePrev');
  const zoneNext = document.getElementById('zoneNext');
  const btnModeSpread = document.getElementById('btnModeSpread');
  const btnModeSingle = document.getElementById('btnModeSingle');
  const btnThumbs = document.getElementById('btnThumbs');
  const thumbDrawer = document.getElementById('thumbDrawer');
  const thumbStrip = document.getElementById('thumbStrip');
  const btnFullscreen = document.getElementById('btnFullscreen');

  const state = {
    mode: window.matchMedia('(max-width: 780px)').matches ? 'single' : 'spread',
    index: 0,
    fullscreen: false
  };

  const preloaded = new Set();
  function preloadSrc(src) {
    if (!src || preloaded.has(src)) return;
    preloaded.add(src);
    const img = new Image();
    img.src = src;
  }

  function items() {
    return state.mode === 'spread' ? SPREADS : SINGLE_PAGES;
  }

  function buildThumbs() {
    thumbStrip.innerHTML = '';
    SPREADS.forEach((sp, sIdx) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'thumb-item';
      btn.setAttribute('role', 'listitem');
      btn.dataset.spreadIndex = String(sIdx);
      btn.innerHTML = `<img src="${sp.thumb}" alt="" loading="lazy"><span>${sp.short}</span>`;
      btn.addEventListener('click', () => {
        if (state.mode === 'spread') {
          goTo(sIdx);
        } else {
          goTo(spreadToPage(sIdx));
        }
      });
      thumbStrip.appendChild(btn);
    });
  }

  function syncActiveThumb() {
    const activeSpread = state.mode === 'spread' ? state.index : pageToSpread(state.index);
    const buttons = thumbStrip.querySelectorAll('.thumb-item');
    buttons.forEach((btn, i) => {
      const active = i === activeSpread;
      btn.classList.toggle('is-active', active);
      if (active && !thumbDrawer.hidden) {
        btn.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
      }
    });
  }

  function updateHash() {
    const activeSpread = state.mode === 'spread' ? state.index : pageToSpread(state.index);
    if (window.location.hash.startsWith('#read')) {
      const targetHash = state.mode === 'spread'
        ? `#read/spread-${activeSpread}`
        : `#read/page-${state.index}`;
      if (window.location.hash !== targetHash) {
        history.replaceState(null, '', targetHash);
      }
    }
  }

  function render() {
    const list = items();
    const maxIdx = list.length - 1;
    state.index = Math.max(0, Math.min(maxIdx, state.index));
    const current = list[state.index];

    bookFrame.classList.toggle('is-spread', Boolean(current.panoramic));
    bookFrame.classList.toggle('is-square', !current.panoramic);
    bookFrame.classList.add('is-loading');

    const nextSrc = current.src;
    bookImage.onload = () => bookFrame.classList.remove('is-loading');
    bookImage.onerror = () => bookFrame.classList.remove('is-loading');
    if (bookImage.getAttribute('src') !== nextSrc) {
      bookImage.src = nextSrc;
    } else {
      bookFrame.classList.remove('is-loading');
    }
    bookImage.alt = current.caption;
    bookCaption.textContent = current.caption;

    labelEl.textContent = current.label;
    counterEl.textContent = `${state.index + 1} / ${list.length}`;

    scrubber.max = String(maxIdx);
    scrubber.value = String(state.index);
    scrubber.setAttribute('aria-valuetext', current.label);

    const atStart = state.index === 0;
    const atEnd = state.index === maxIdx;
    btnPrev.disabled = atStart;
    btnPrevBar.disabled = atStart;
    btnNext.disabled = atEnd;
    btnNextBar.disabled = atEnd;

    btnModeSpread.classList.toggle('is-active', state.mode === 'spread');
    btnModeSpread.setAttribute('aria-pressed', String(state.mode === 'spread'));
    btnModeSingle.classList.toggle('is-active', state.mode === 'single');
    btnModeSingle.setAttribute('aria-pressed', String(state.mode === 'single'));

    if (list[state.index + 1]) preloadSrc(list[state.index + 1].src);
    if (list[state.index + 2]) preloadSrc(list[state.index + 2].src);
    if (list[state.index - 1]) preloadSrc(list[state.index - 1].src);

    syncActiveThumb();
    updateHash();
  }

  function goTo(idx) {
    state.index = idx;
    render();
  }

  function step(delta) {
    goTo(state.index + delta);
  }

  function setMode(nextMode) {
    if (state.mode === nextMode) return;
    if (nextMode === 'single') {
      state.index = spreadToPage(state.index);
    } else {
      state.index = pageToSpread(state.index);
    }
    state.mode = nextMode;
    render();
  }

  function jumpToSpread(spreadIdx) {
    if (state.mode === 'spread') {
      goTo(spreadIdx);
    } else {
      goTo(spreadToPage(spreadIdx));
    }
    document.getElementById('read').scrollIntoView({ behavior: 'smooth', block: 'start' });
    setTimeout(() => stage.focus({ preventScroll: true }), 350);
  }

  function applyFullscreenClass(active) {
    state.fullscreen = active;
    shell.classList.toggle('is-fullscreen', active);
    document.body.style.overflow = active ? 'hidden' : '';
    btnFullscreen.setAttribute('aria-pressed', String(active));
  }

  async function toggleFullscreen() {
    if (document.fullscreenElement === shell) {
      await document.exitFullscreen().catch(() => {});
      applyFullscreenClass(false);
      return;
    }
    if (state.fullscreen) {
      applyFullscreenClass(false);
      return;
    }
    if (shell.requestFullscreen) {
      try {
        await shell.requestFullscreen();
        applyFullscreenClass(true);
        return;
      } catch (_) {}
    }
    applyFullscreenClass(true);
  }

  document.addEventListener('fullscreenchange', () => {
    const nativeFs = document.fullscreenElement === shell;
    if (!nativeFs && state.fullscreen) applyFullscreenClass(false);
  });

  btnPrev.addEventListener('click', () => step(-1));
  btnNext.addEventListener('click', () => step(1));
  btnPrevBar.addEventListener('click', () => step(-1));
  btnNextBar.addEventListener('click', () => step(1));
  zonePrev.addEventListener('click', () => step(-1));
  zoneNext.addEventListener('click', () => step(1));
  scrubber.addEventListener('input', (e) => goTo(Number(e.target.value)));
  btnModeSpread.addEventListener('click', () => setMode('spread'));
  btnModeSingle.addEventListener('click', () => setMode('single'));

  btnThumbs.addEventListener('click', () => {
    const opening = thumbDrawer.hidden;
    thumbDrawer.hidden = !opening;
    btnThumbs.setAttribute('aria-expanded', String(opening));
    if (opening) syncActiveThumb();
  });

  btnFullscreen.addEventListener('click', toggleFullscreen);

  let touchStartX = null;
  let touchStartY = null;
  stage.addEventListener('touchstart', (e) => {
    if (e.touches.length !== 1) return;
    touchStartX = e.touches[0].clientX;
    touchStartY = e.touches[0].clientY;
  }, { passive: true });

  stage.addEventListener('touchend', (e) => {
    if (touchStartX === null || e.changedTouches.length !== 1) return;
    const dx = e.changedTouches[0].clientX - touchStartX;
    const dy = e.changedTouches[0].clientY - touchStartY;
    touchStartX = null;
    touchStartY = null;
    if (Math.abs(dx) > 42 && Math.abs(dx) > Math.abs(dy) * 1.2) {
      step(dx < 0 ? 1 : -1);
    }
  }, { passive: true });

  document.addEventListener('keydown', (e) => {
    const tag = document.activeElement && document.activeElement.tagName;
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;
    if (e.key === 'Escape' && state.fullscreen) {
      e.preventDefault();
      toggleFullscreen();
      return;
    }
    const rect = stage.getBoundingClientRect();
    const readerVisible = rect.top < window.innerHeight * 0.78 && rect.bottom > window.innerHeight * 0.22;
    const readerFocused = shell.contains(document.activeElement);
    if (!state.fullscreen && !readerVisible && !readerFocused) return;
    if (e.key === 'ArrowRight' || (e.key === ' ' && readerFocused)) {
      e.preventDefault();
      step(1);
    } else if (e.key === 'ArrowLeft') {
      e.preventDefault();
      step(-1);
    } else if (e.key === 'Home' && readerFocused) {
      e.preventDefault();
      goTo(0);
    } else if (e.key === 'End' && readerFocused) {
      e.preventDefault();
      goTo(items().length - 1);
    } else if ((e.key === 'f' || e.key === 'F') && !e.metaKey && !e.ctrlKey && !e.altKey) {
      e.preventDefault();
      toggleFullscreen();
    }
  });

  document.querySelectorAll('[data-open-book]').forEach((el) => {
    el.addEventListener('click', (e) => {
      e.preventDefault();
      jumpToSpread(Number(el.dataset.openBook || '0'));
    });
  });

  document.querySelectorAll('[data-jump-spread]').forEach((el) => {
    el.addEventListener('click', (e) => {
      e.stopPropagation();
      jumpToSpread(Number(el.dataset.jumpSpread));
    });
  });

  function applyInitialHash() {
    const hash = window.location.hash;
    const mSpread = hash.match(/^#read\/spread-(\d+)$/);
    const mPage = hash.match(/^#read\/page-(\d+)$/);
    if (mSpread) {
      state.mode = 'spread';
      state.index = Number(mSpread[1]);
    } else if (mPage) {
      state.mode = 'single';
      state.index = Number(mPage[1]);
    }
  }

  window.addEventListener('hashchange', () => {
    applyInitialHash();
    render();
  });

  buildThumbs();
  applyInitialHash();
  render();
})();
