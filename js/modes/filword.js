// "Сүз эзлә" — a very simple Tatar word search (филворд) for pre-readers.
// Words hide only left→right or top→bottom in a small grid (4×4 … 6×6), 3 words per board.
// The pictures of the hidden words are shown above the grid; tapping a picture says the word
// and makes its first letter blink (a built-in hint). Swipe across the letters, or tap them one by one.
// Uses single words of 2–6 letters from the pack; multi-word phrases are skipped.
// pack.settings: filwordBoards (default 2), filwordWords (words per board, default 3)
import { h, shuffle, wait, replayClass } from '../core/dom.js';
import { sfx } from '../core/audio.js';
import { burst } from '../core/fx.js';

const FILL = 'АӘБВГДЕЗИЙКЛМНҢОӨПРСТУҮХЧШЫЯ';
const COLORS = ['#ffd23f', '#8fd6ae', '#9ccfff', '#ffb3c6', '#d7b8ff', '#ffc08a'];
const upper = (s) => s.toUpperCase();
const usable = (it) => /^[\p{L}]{2,6}$/u.test(it.tt);

export function canPlay(pack) { return pack.items.filter(usable).length >= 2; }

/** Place words in an n×n grid (→ or ↓ only). Returns { grid, placed } or null. */
function build(words, n) {
  const grid = Array.from({ length: n }, () => Array(n).fill(''));
  const placed = [];
  for (const w of words) {
    const letters = [...upper(w.tt)];
    let ok = false;
    for (let t = 0; t < 200 && !ok; t++) {
      const down = Math.random() < 0.5;
      const r0 = Math.floor(Math.random() * (down ? n - letters.length + 1 : n));
      const c0 = Math.floor(Math.random() * (down ? n : n - letters.length + 1));
      const cells = letters.map((_, k) => (down ? [r0 + k, c0] : [r0, c0 + k]));
      // no sharing cells: kids find words more easily when they don't cross
      if (cells.every(([r, c]) => grid[r][c] === '')) {
        cells.forEach(([r, c], k) => { grid[r][c] = letters[k]; });
        placed.push({ item: w, cells });
        ok = true;
      }
    }
    if (!ok) return null;
  }
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) {
    if (!grid[r][c]) grid[r][c] = FILL[Math.floor(Math.random() * FILL.length)];
  }
  return { grid, placed };
}

export default {
  id: 'filword',
  title: { tt: 'Сүз эзлә', ru: 'Найди слово' },
  emoji: '🔎',
  minItems: 2,

  start({ pack, stage, ui, finish }) {
    const pool = shuffle(pack.items.filter(usable));
    const perBoard = Math.min(pool.length, pack.settings.filwordWords ?? 3);
    const boards = Math.max(1, Math.min(pack.settings.filwordBoards ?? 2, Math.floor(pool.length / perBoard)));
    const total = boards * perBoard;
    let board = 0;
    let found = 0;
    let alive = true;

    ui.progress(0, total);

    function render() {
      const words = pool.slice(board * perBoard, board * perBoard + perBoard);
      const longest = Math.max(...words.map((w) => [...w.tt].length));
      let n = Math.max(4, longest);
      let res = null;
      for (let t = 0; t < 30 && !res; t++) {
        res = build(words, n);
        if (!res && t % 10 === 9 && n < 6) n++;
      }
      const { grid, placed } = res;
      let left = placed.length;
      let sel = [];        // [r, c] list
      let busy = false;

      const cellEls = grid.map((row, r) => row.map((ch, c) => {
        const el = h('div', { class: 'fw-cell', lang: 'tt' }, ch);
        el._rc = [r, c];
        return el;
      }));
      const gridEl = h('div', { class: `fw-grid fw-${n}`, style: { gridTemplateColumns: `repeat(${n}, 1fr)` } }, cellEls.flat());

      const cards = placed.map((p) => {
        const el = h('button', { class: 'fw-word', type: 'button', 'aria-label': p.item.tt, onclick: () => hint(p) },
          h('img', { src: p.item.imageUrl, alt: '', draggable: 'false' }),
          h('span', { class: 'fw-label' }, upper(p.item.tt)));
        p.card = el;
        return el;
      });

      stage.replaceChildren(
        h('div', { class: 'prompt-label' }, 'Сүзне тап', h('span', { class: 'ru-hint' }, ' · найди слово'),
          boards > 1 ? h('span', { class: 'count' }, ` ${board + 1} / ${boards}`) : null),
        h('div', { class: 'fw-words' }, cards),
        gridEl,
      );

      function hint(p) {
        ui.speak(p.item);
        if (p.done) return;
        const [r, c] = p.cells[0];
        replayClass(cellEls[r][c], 'fw-hint');
      }

      const key = (cells) => cells.map(([r, c]) => `${r},${c}`).join(';');
      const paint = () => {
        cellEls.flat().forEach((e) => e.classList.remove('sel'));
        sel.forEach(([r, c]) => cellEls[r][c].classList.add('sel'));
      };
      // straight line from a to b (→ or ↓ only); null if not on such a line
      const line = (a, b) => {
        if (a[0] === b[0] && b[1] >= a[1]) return Array.from({ length: b[1] - a[1] + 1 }, (_, k) => [a[0], a[1] + k]);
        if (a[1] === b[1] && b[0] >= a[0]) return Array.from({ length: b[0] - a[0] + 1 }, (_, k) => [a[0] + k, a[1]]);
        return null;
      };
      const isPrefix = (cells) => placed.some((p) => !p.done && key(p.cells.slice(0, cells.length)) === key(cells));
      const match = (cells) => placed.find((p) => !p.done && key(p.cells) === key(cells));
      const cellAt = (x, y) => document.elementFromPoint(x, y)?.closest('.fw-cell');

      async function check(final) {
        const p = match(sel);
        if (p) return win(p);
        if (final && sel.length > 1 && !isPrefix(sel)) fail();
      }

      function fail() {
        sfx.wrong();
        sel.forEach(([r, c]) => replayClass(cellEls[r][c], 'shake'));
        setTimeout(() => { if (alive) { sel = []; paint(); } }, 380);
      }

      async function win(p) {
        busy = true;
        p.done = true;
        const color = COLORS[placed.indexOf(p) % COLORS.length];
        sel = [];
        paint();
        p.cells.forEach(([r, c], k) => {
          const e = cellEls[r][c];
          e.classList.add('found');
          e.style.setProperty('--fw', color);
          e.style.animationDelay = `${k * 70}ms`;
          replayClass(e, 'pop-in');
        });
        p.card.classList.add('done');
        p.card.style.setProperty('--fw', color);
        sfx.correct();
        burst(p.card, { count: 8 });
        ui.addStar(p.card);
        found++;
        left--;
        ui.progress(found, total);
        await Promise.all([ui.speak(p.item), wait(900)]);
        if (!alive) return;
        busy = false;
        if (left) return;
        sfx.win();
        await wait(1200);
        if (!alive) return;
        board++;
        if (board < boards) render();
        else finish({ stars: found, total });
      }

      // pointer: press on a letter and slide; a short press = tap (tap letters one after another)
      gridEl.addEventListener('pointerdown', (e) => {
        const cell = e.target.closest('.fw-cell');
        if (!cell || busy || !alive) return;
        e.preventDefault();
        gridEl.setPointerCapture?.(e.pointerId);
        const start = cell._rc;
        let dragged = false;
        sfx.tap();
        // tapping: extend the current selection if this cell continues the line, otherwise start again
        const ext = sel.length ? line(sel[0], start) : null;
        const prevSel = sel;
        sel = ext && ext.length === sel.length + 1 && key(ext.slice(0, sel.length)) === key(sel) ? ext : [start];
        paint();

        const move = (ev) => {
          const c = cellAt(ev.clientX, ev.clientY);
          if (!c) return;
          const l = line(start, c._rc);
          if (l && l.length > 1) { dragged = true; sel = l; paint(); }
        };
        const end = () => {
          gridEl.removeEventListener('pointermove', move);
          gridEl.removeEventListener('pointerup', end);
          gridEl.removeEventListener('pointercancel', end);
          if (!alive || busy) return;
          if (dragged) return check(true);
          // tap mode: check for a whole word; a wrong continuation restarts quietly
          if (sel.length > 1 && !isPrefix(sel)) { sel = prevSel.length ? [start] : sel; }
          if (sel.length > 1 && !isPrefix(sel)) { fail(); return; }
          check(false);
          paint();
        };
        gridEl.addEventListener('pointermove', move);
        gridEl.addEventListener('pointerup', end);
        gridEl.addEventListener('pointercancel', end);
      });
    }

    render();
    return () => { alive = false; };
  },
};
