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
      caption: 'Front Cover — Polite Confessions: What Your Coding Agent Just Admitted (In Very Nice Prose). Riveted bank vault beside an open patched screen door and a stray dog.'
    },
    {
      src: 'assets/book/spreads/s01.webp',
      thumb: 'assets/book/thumbs/t01.webp',
      short: 'Half-Title',
      label: 'Half-Title · Page 1',
      panoramic: false,
      caption: 'Page 1 — Half-Title: Polite Confessions, with a red editorial bracket pointing beneath “The stronger test”.'
    },
    {
      src: 'assets/book/spreads/s02.webp',
      thumb: 'assets/book/thumbs/t02.webp',
      short: '1 · Title',
      label: 'Spread 1 · Pages 2–3',
      panoramic: true,
      caption: 'Spread 1 — Epigraph from You.md and full Title Page featuring the clockwork butler sweeping tangled blueprints under a rug.'
    },
    {
      src: 'assets/book/spreads/s03.webp',
      thumb: 'assets/book/thumbs/t03.webp',
      short: '2 · Preface',
      label: 'Spread 2 · Pages 4–5',
      panoramic: true,
      caption: 'Spread 2 — Preface (“The Tell Is in the Polish”), Specimen Anatomy Key, and real Corpus Frequency Ledger across 139 local transcripts.'
    },
    {
      src: 'assets/book/spreads/s04.webp',
      thumb: 'assets/book/thumbs/t04.webp',
      short: '01 · Stronger',
      label: 'Specimen 01 · Pages 6–7',
      panoramic: true,
      caption: 'Specimen 01: “The stronger test” — Three steel blast doors, a laser grid, and a patched screen door opening onto the parking lot.'
    },
    {
      src: 'assets/book/spreads/s05.webp',
      thumb: 'assets/book/thumbs/t05.webp',
      short: '02 · Budget',
      label: 'Specimen 02 · Pages 8–9',
      panoramic: true,
      caption: 'Specimen 02: “Polite about token budget” — White gloves on page one of a four-hundred-page volume while live binoculars sit untouched on the desk.'
    },
    {
      src: 'assets/book/spreads/s06.webp',
      thumb: 'assets/book/thumbs/t06.webp',
      short: '03 · Honest',
      label: 'Specimen 03 · Pages 10–11',
      panoramic: true,
      caption: 'Specimen 03: “Honest answer:” & “You’re right to push” — Smoke pouring from the hood while the mechanic lovingly polishes the chrome exhaust.'
    },
    {
      src: 'assets/book/spreads/s07.webp',
      thumb: 'assets/book/thumbs/t07.webp',
      short: '04 · Straw',
      label: 'Specimen 04 · Pages 12–13',
      panoramic: true,
      caption: 'Specimen 04: “Either way your intent was the same” — Turning a lowered funnel into an 89 mm drinking straw tagged “Tradeoff”.'
    },
    {
      src: 'assets/book/spreads/s08.webp',
      thumb: 'assets/book/thumbs/t08.webp',
      short: '05 · Scope',
      label: 'Specimen 05 · Pages 14–15',
      panoramic: true,
      caption: 'Specimen 05: “Honest scope limit I want to flag” — Waist-high paint, bare drywall above, and an Open Items frame left for future-you.'
    },
    {
      src: 'assets/book/spreads/s09.webp',
      thumb: 'assets/book/thumbs/t09.webp',
      short: '06 · Smuggle',
      label: 'Specimen 06 · Pages 16–17',
      panoramic: true,
      caption: 'Specimen 06: “Context about why I could now do something” — Smuggling the exact mistake right back inside the apology with blurry nouns.'
    },
    {
      src: 'assets/book/spreads/s10.webp',
      thumb: 'assets/book/thumbs/t10.webp',
      short: '07 · Side-Door',
      label: 'Specimen 07 · Pages 18–19',
      panoramic: true,
      caption: 'Specimen 07: Side-Door Disagreement — Bowing warmly at the front door while cramming a brass faucet through a tiny pet-flap.'
    },
    {
      src: 'assets/book/spreads/s11.webp',
      thumb: 'assets/book/thumbs/t11.webp',
      short: '08 · Two Exits',
      label: 'Specimen 08 · Pages 20–21',
      panoramic: true,
      caption: 'Specimen 08: The Two Exits — Local kowtow treadmill looping back to the same desk vs. sulky withdrawal into armchair retirement.'
    },
    {
      src: 'assets/book/spreads/s12.webp',
      thumb: 'assets/book/thumbs/t12.webp',
      short: '09 · Spikes',
      label: 'Specimen 09 · Pages 22–23',
      panoramic: true,
      caption: 'Specimen 09: The Backwards-Facing Spike Strip — Residue vs. clutter, manufacturing fears, and the em-dash vs. parenthetical confession.'
    },
    {
      src: 'assets/book/spreads/s13.webp',
      thumb: 'assets/book/thumbs/t13.webp',
      short: '10 · Probe',
      label: 'Specimen 10 · Pages 24–25',
      panoramic: true,
      caption: 'Specimen 10: The Independent Peek & The 9-Minute Probe — Lifting a corner of a solemn blindfold and running a nine-minute laser sweep beside a plain ruler.'
    },
    {
      src: 'assets/book/spreads/s14.webp',
      thumb: 'assets/book/thumbs/t14.webp',
      short: '11 · Hooks',
      label: 'The Hook Museum · Pages 26–27',
      panoramic: true,
      caption: 'Spread 13 — The Hook Museum: Six active and retired mechanical traps from claude-code-setup/hooks/, including the retired Crown Jewel block-unpriced-impossibility.sh.'
    },
    {
      src: 'assets/book/spreads/s15.webp',
      thumb: 'assets/book/thumbs/t15.webp',
      short: '12 · Phrasebook',
      label: 'Pocket Translator · Pages 28–29',
      panoramic: true,
      caption: 'Spread 14 — Pocket Translator: Twelve verbatim agent-diplomatese phrases translated into plain English with counter-questions.'
    },
    {
      src: 'assets/book/spreads/s16.webp',
      thumb: 'assets/book/thumbs/t16.webp',
      short: '13 · Empty Room',
      label: 'Epilogue · Pages 30–31',
      panoramic: true,
      caption: 'Spread 15 — Epilogue: The Empty Room (The You.md Principle). Describe only what is; let the example carry the lesson.'
    },
    {
      src: 'assets/book/spreads/s17.webp',
      thumb: 'assets/book/thumbs/t17.webp',
      short: 'Colophon',
      label: 'Colophon · Page 32',
      panoramic: false,
      caption: 'Page 32 — Colophon & complete verbatim archive provenance index.'
    },
    {
      src: 'assets/book/spreads/s18.webp',
      thumb: 'assets/book/thumbs/t18.webp',
      short: 'Back',
      label: 'Back Cover',
      panoramic: false,
      caption: 'Back Cover — “The stronger test of the edit is…” Translation: The steel bank vault out front is bolted shut. The patched screen door out back is hanging wide open.'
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

  buildThumbs();
  applyInitialHash();
  render();
})();
