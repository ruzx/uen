// "Кибет" — toy shop. A child customer asks: "Миңа туп кирәк" (I need a ball);
// the player drags (or taps) the toy from the shelf into the customer's basket.
// Later rounds ask for two toys: "Миңа туп һәм шар кирәк".
//
// pack.phrases (optional, spoken between the words): mina "Миңа", kirak "кирәк", ham "һәм", rahmat "Рәхмәт!"
// pack.settings: shelf (toys on the shelf, default 6), rounds (default 8),
//                doubleFrom (round index where two-toy orders start; default 60 % of rounds),
//                customers (picture paths relative to the pack folder; default: the pack cover)
import { h, shuffle, sample, wait, replayClass } from '../core/dom.js';
import { sfx } from '../core/audio.js';
import { burst } from '../core/fx.js';
import { speakButton } from '../core/widgets.js';

// The same game is also registered as "Букча җыю" (pack the school bag): only the labels and the
// basket look change. pack.settings.exclude: item ids that are never asked for (e.g. the bag itself).
function makeShop({ id, title, emoji, label, basket }) {
  return {
  id, title, emoji,
  minItems: 3,

  start({ pack: rawPack, stage, ui, finish }) {
    const skip = new Set(rawPack.settings.exclude || []);
    const pack = { ...rawPack, items: rawPack.items.filter((i) => !skip.has(i.id)) };
    const P = pack.phrases || {};
    const rounds = pack.settings.rounds ?? 8;
    const shelfN = Math.min(pack.items.length, pack.settings.shelf ?? 6);
    const doubleFrom = pack.items.length >= 3 ? (pack.settings.doubleFrom ?? Math.ceil(rounds * 0.6)) : Infinity;
    const customers = (pack.settings.customers || []).map((c) => new URL(c, pack.baseUrl).href);
    if (!customers.length && pack.coverUrl) customers.push(pack.coverUrl);

    let alive = true;
    let sayId = 0;
    let round = 0;
    let earned = 0;
    let pool = [];

    // speak several parts in a row; a newer say() cancels the rest of an older one
    async function say(parts) {
      const id = ++sayId;
      for (const p of parts) {
        if (!alive || id !== sayId) return;
        if (p) await ui.speak(p);
      }
    }

    function nextTargets(n) {
      const out = [];
      while (out.length < n) {
        if (!pool.length) pool = shuffle(pack.items);
        const it = pool.pop();
        if (!out.includes(it)) out.push(it);
      }
      return out;
    }

    function render() {
      const targets = nextTargets(round >= doubleFrom ? 2 : 1);
      const left = [...targets];
      const shelfItems = shuffle([...targets, ...sample(pack.items.filter((i) => !targets.includes(i)), shelfN - targets.length)]);
      let missed = false;
      let busy = false;

      ui.progress(round, rounds);

      const request = targets.length === 1
        ? [P.mina, targets[0], P.kirak]
        : [P.mina, targets[0], P.ham, targets[1], P.kirak];
      const ask = () => say(request);

      const word = (t) => h('span', { class: 'w w-noun' }, t.tt);
      const sentence = h('div', { class: 'shop-say', lang: 'tt' },
        (P.mina?.tt ?? 'Миңа') + ' ', word(targets[0]),
        targets[1] ? [' ' + (P.ham?.tt ?? 'һәм') + ' ', word(targets[1])] : null,
        ' ' + (P.kirak?.tt ?? 'кирәк'));
      const ruHint = h('div', { class: 'phrase-ru', lang: 'ru' }, `нужно: ${targets.map((t) => t.ru).join(' и ')}`);

      const slots = targets.map(() => h('div', { class: 'shop-slot' }));
      const customer = h('img', { class: 'shop-customer', src: customers[round % customers.length] || '', alt: '', draggable: 'false' });
      const counter = h('div', { class: 'shop-counter' },
        h('div', { class: 'shop-person' }, customer),
        h('div', { class: 'shop-side' },
          h('div', { class: 'shop-bubble', onclick: ask }, sentence, ruHint, speakButton((e) => { e.stopPropagation(); ask(); })),
          h('div', { class: `shop-basket ${basket}` }, slots)));

      const toys = shelfItems.map((it) => {
        const el = h('button', { class: 'shop-toy', type: 'button', 'aria-label': it.tt },
          h('img', { src: it.imageUrl, alt: '', draggable: 'false' }));
        el._item = it;
        enableDrag(el);
        return el;
      });

      stage.replaceChildren(
        h('div', { class: 'prompt-label' }, label[0], h('span', { class: 'ru-hint' }, ` · ${label[1]}`),
          h('span', { class: 'count' }, ` ${round + 1} / ${rounds}`)),
        h('div', { class: 'shop' }, counter, h('div', { class: `shelf shelf-${shelfN}` }, toys)),
      );
      replayClass(customer, 'shop-enter');
      ask();

      function enableDrag(el) {
        el.addEventListener('pointerdown', (e) => {
          if (busy || !alive || el.classList.contains('given')) return;
          e.preventDefault();
          const r = el.getBoundingClientRect();
          const ghost = el.cloneNode(true);
          ghost.classList.add('shop-ghost');
          Object.assign(ghost.style, { left: `${r.left}px`, top: `${r.top}px`, width: `${r.width}px`, height: `${r.height}px` });
          document.body.append(ghost);
          el.classList.add('lifted');
          const sx = e.clientX;
          const sy = e.clientY;
          let moved = false;
          const overCounter = (x, y) => !!document.elementFromPoint(x, y)?.closest('.shop-counter');
          const move = (ev) => {
            if (Math.hypot(ev.clientX - sx, ev.clientY - sy) > 8) moved = true;
            ghost.style.transform = `translate(${ev.clientX - sx}px, ${ev.clientY - sy}px) rotate(-5deg)`;
            counter.classList.toggle('over', moved && overCounter(ev.clientX, ev.clientY));
          };
          const end = (ev) => {
            window.removeEventListener('pointermove', move);
            window.removeEventListener('pointerup', end);
            window.removeEventListener('pointercancel', end);
            counter.classList.remove('over');
            el.classList.remove('lifted');
            const ok = ev.type === 'pointerup';
            const dropped = ok && moved && overCounter(ev.clientX, ev.clientY);
            ghost.style.visibility = 'hidden';
            ghost.remove();
            if (ok && (dropped || !moved)) give(el); // a tap gives the toy too
          };
          window.addEventListener('pointermove', move);
          window.addEventListener('pointerup', end);
          window.addEventListener('pointercancel', end);
        });
      }

      function flyTo(from, to, src) {
        return new Promise((resolve) => {
          const a = from.getBoundingClientRect();
          const b = to.getBoundingClientRect();
          const g = h('img', { class: 'shop-fly', src, alt: '' });
          Object.assign(g.style, { left: `${a.left}px`, top: `${a.top}px`, width: `${a.width}px`, height: `${a.height}px` });
          document.body.append(g);
          from.classList.add('given');
          requestAnimationFrame(() => requestAnimationFrame(() =>
            Object.assign(g.style, { left: `${b.left}px`, top: `${b.top}px`, width: `${b.width}px`, height: `${b.height}px` })));
          setTimeout(() => { g.remove(); resolve(); }, 460);
        });
      }

      async function give(el) {
        if (busy || !alive) return;
        const it = el._item;
        if (!left.includes(it)) {
          missed = true;
          sfx.wrong();
          replayClass(el, 'shake');
          ask();
          return;
        }
        busy = true;
        sfx.correct();
        const slot = slots[targets.length - left.length];
        left.splice(left.indexOf(it), 1);
        await flyTo(el, slot, it.imageUrl);
        if (!alive) return;
        slot.append(h('img', { src: it.imageUrl, alt: '' }));
        slot.classList.add('filled');
        replayClass(slot, 'pop-in');
        if (left.length) { busy = false; say([it]); return; }

        // order complete
        replayClass(customer, 'shop-happy');
        burst(customer, { chars: ['💛', '✨', '⭐'] });
        if (!missed) { earned++; ui.addStar(customer); }
        await Promise.all([say([P.rahmat]), wait(1300)]);
        if (!alive) return;
        customer.classList.add('shop-leave');
        await wait(450);
        if (!alive) return;
        round++;
        if (round < rounds) render();
        else { ui.progress(rounds, rounds); finish({ stars: earned, total: rounds }); }
      }
    }

    render();
    return () => {
      alive = false;
      sayId++;
      document.querySelectorAll('.shop-ghost, .shop-fly').forEach((e) => e.remove());
    };
  },
};
}

export default makeShop({ id: 'kibet', title: { tt: 'Кибет', ru: 'Магазин' }, emoji: '🛒', label: ['Кибет', 'магазин'], basket: 'basket' });
export const bukcha = makeShop({ id: 'bukcha', title: { tt: 'Букча җыю', ru: 'Собери портфель' }, emoji: '🎒', label: ['Букча җыю', 'собираем портфель'], basket: 'bag' });
