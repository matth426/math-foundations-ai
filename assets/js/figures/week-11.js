/* Week 11 figures: random variables (11.1), expected value and variance (11.2), Bernoulli and Binomial (11.3), Normal and others (11.4) */
(function () {
  'use strict';
  const { add, C, seg, clamp, lerp, keys, snap, num, txt } = MFIG;

  const f1 = v => v.toFixed(1);
  const rect = (x, y, w, h, c, e) => w <= 0 || h <= 0 ? '' : '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(h) + '" fill="' + c + '"' + (e || '') + '/>';
  const line = (a, b, c, w, e) => '<path d="M' + f1(a[0]) + ' ' + f1(a[1]) + 'L' + f1(b[0]) + ' ' + f1(b[1]) + '" stroke="' + c + '" stroke-width="' + w + '" stroke-linecap="round"' + (e || '') + '/>';
  const circ = (x, y, r, c, e) => '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r) + '" fill="' + c + '"' + (e || '') + '/>';
  const text = (x, y, s, c, size, e) => '<text x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="middle" font-size="' + size + '" font-weight="600" fill="' + c + '"' + (e || '') + '>' + s + '</text>';
  const about = (v, d) => (Math.abs(v - +(+v).toFixed(d)) < 1e-9 ? '= ' : '\\approx ') + num(v, d);
  const choose = (n, k) => { let r = 1; for (let i = 1; i <= k; i++) r = r * (n - k + i) / i; return Math.round(r); };
  const binom = (n, k, p) => choose(n, k) * Math.pow(p, k) * Math.pow(1 - p, n - k);
  const area = (f, a, b) => { const n = 400, h = (b - a) / n; let s = f(a) + f(b); for (let i = 1; i < n; i++) s += f(a + i * h) * (i % 2 ? 4 : 2); return s * h / 3; };   // Simpson's rule
  const bell = (x, m, s) => Math.exp(-(x - m) * (x - m) / (2 * s * s)) / (s * Math.sqrt(2 * Math.PI));
  // Curve through fn from a to b in pixels; with a base line it becomes a filled area
  const trace = (fn, a, b, X, Y) => { let d = ''; for (let i = 0; i <= 160; i++) { const x = lerp(a, b, i / 160); d += (i ? 'L' : 'M') + f1(X(x)) + ' ' + f1(Y(fn(x))); } return d; };
  const curve = (fn, a, b, X, Y, c, w, e) => '<path d="' + trace(fn, a, b, X, Y) + '" fill="none" stroke="' + c + '" stroke-width="' + w + '" stroke-linejoin="round"' + (e || '') + '/>';
  const under = (fn, a, b, X, Y, c, o) => b - a < 1e-9 ? '' : '<path d="' + trace(fn, a, b, X, Y) + 'L' + f1(X(b)) + ' ' + f1(Y(0)) + 'L' + f1(X(a)) + ' ' + f1(Y(0)) + 'Z" fill="' + c + '" fill-opacity="' + (o || .5) + '"/>';
  const none = () => '';

  /* ---------- 11.1 ---------- */
  add('coins-map', {
    aria: 'All results of several coin flips as small cards. Each card falls into the column of its number of heads. The columns become the bars of the distribution.',
    view: { w: 500, h: 290 }, max: 620,
    state: { n: 3, g: 0 },
    base: none,
    draw(s, p) {
      const n = Math.round(s.n), all = 1 << n, cw = n === 4 ? 54 : 58, ch = n === 4 ? 23 : 26, gap = Math.min(96, 440 / (n + 1)), x0 = 250 - gap * n / 2, stack = [], per = n === 4 ? 8 : all;
      let o = line([26, 252], [474, 252], C.axis, 1.5);
      for (let k = 0; k <= n; k++) { o += text(x0 + k * gap, 270, k, C.ink, 15); stack.push(0); }
      for (let i = 0; i < all; i++) {
        const w = []; for (let j = n - 1; j >= 0; j--) w.push(i >> j & 1 ? 'T' : 'H');
        const h = w.filter(q => q === 'H').length, t = seg(s.g * (all + 4) / 5, i / 5, i / 5 + 1), pos = i % per, rows = Math.floor(i / per);
        const a = [250 + (pos - (Math.min(per, all) - 1) / 2) * (cw + 3), 14 + rows * (ch + 4)], b = [x0 + h * gap, 251 - (stack[h] + 1) * (ch + 2)]; stack[h]++;
        const x = lerp(a[0], b[0], t), y = lerp(a[1], b[1], t);
        o += rect(x - cw / 2, y, cw, ch, t > .5 ? '#F3DDB0' : '#FBF6EC', ' rx="5" stroke="' + (t > .5 ? C.fill : C.line) + '" stroke-width="1.4"') + text(x, y + ch * .7, w.join(''), t > .5 ? C.maroon : C.axis, n === 4 ? 12.5 : 14);
      }
      return o + p.label([250, 284], 'number of heads', C.axis, { size: 12 });
    },
    read(s) {
      const n = Math.round(s.n), q = []; for (let k = 0; k <= n; k++) q.push('P(X = ' + k + ') = \\frac{' + choose(n, k) + '}{' + (1 << n) + '}');
      return s.g < .98 ? 'Each result falls into the column of its number of heads.<br>&nbsp;' : '$' + q.join(' \\qquad ') + '$';
    },
    controls: [{ type: 'choice', label: 'Flips', options: [2, 3, 4].map(n => ({ t: String(n), from: { n, g: 0 }, to: { g: 1 }, ms: 2200, on: s => s.n === n })) }],
    anim: { dur: 5500, at(s, t) { s.n = 3; s.g = clamp((t - .1) / .8, 0, 1); } },
    tip: 'Try 4 flips. Which number of heads is the most likely?'
  });

  // Three densities, each drawn over its own range
  const SHAPES = {
    rise: { t: 'Rising', f: x => 2 * x, F: x => x * x, hi: 1, top: 2.3, d: 2, tex: 'f(x) = 2x', tick: .25 },
    flat: { t: 'Flat', f: () => .1, F: x => x / 10, hi: 10, top: .16, d: 1, tex: 'f(x) = \\frac{1}{10}', tick: 2 },
    fall: { t: 'Falling', f: x => Math.exp(-x), F: x => 1 - Math.exp(-x), hi: 5, top: 1.15, d: 1, tex: 'f(x) = e^{-x}', tick: 1 }
  };
  add('density', {
    aria: 'The graph of a density. The area above the interval from a to b is filled, and its size is the probability of the interval.',
    view: { w: 480, h: 250 }, max: 600,
    state: { k: 'rise', a: .5, b: .8 },
    base: none,
    draw(s, p) {
      const q = SHAPES[s.k], X = x => 44 + 400 * x / q.hi, Y = y => 214 - 180 * y / q.top, a = Math.min(s.a, s.b) * q.hi, b = Math.max(s.a, s.b) * q.hi;
      let o = line([30, 214], [464, 214], C.axis, 1.5) + line([44, 20], [44, 214], C.axis, 1.5);
      for (let v = 0; v <= q.hi + 1e-9; v += q.tick) o += text(X(v), 232, txt(v), C.axis, 12, ' style="font-weight:400"');
      o += under(q.f, a, b, X, Y, C.shade, .75) + curve(q.f, 0, q.hi, X, Y, C.maroon, 3);
      if (s.k !== 'fall') o += line([X(q.hi), Y(q.f(q.hi))], [X(q.hi), 214], C.maroon, 1.6, ' stroke-dasharray="5 5"');
      o += line([X(a), 214], [X(a), Y(q.f(a))], C.orange, 2.4) + line([X(b), 214], [X(b), Y(q.f(b))], C.orange, 2.4);
      return o + (b - a > .001 * q.hi ? p.label([(X(a) + X(b)) / 2, 196], num(q.F(b) - q.F(a), 3), C.ink, { size: 15 }) : '');
    },
    read(s) {
      const q = SHAPES[s.k], a = Math.min(s.a, s.b) * q.hi, b = Math.max(s.a, s.b) * q.hi, v = q.F(b) - q.F(a);
      if (b - a < 1e-6) return '$P(X = ' + num(a, q.d) + ') = 0$<br>A single value has no width, so there is no area.';
      return '$' + q.tex + ' \\qquad P(' + num(a, q.d) + ' \\le X \\le ' + num(b, q.d) + ') ' + about(v, 3) + '$<br>The probability is the filled area.';
    },
    controls: [
      { type: 'choice', label: 'Density', options: Object.keys(SHAPES).map(k => ({ t: SHAPES[k].t, to: { k }, ms: 40, on: s => s.k === k })) },
      { type: 'range', key: 'a', label: 'From', min: 0, max: 1, step: .05, fmt: (v, s) => txt(v * SHAPES[s.k].hi, 2) },
      { type: 'range', key: 'b', label: 'To', min: 0, max: 1, step: .05, fmt: (v, s) => txt(v * SHAPES[s.k].hi, 2) }],
    anim: { dur: 6500, at(s, t) { s.k = 'rise'; s.a = snap(keys(t, [[0, 0], [.55, 0], [.85, .5], [1, .5]]), .01); s.b = snap(keys(t, [[0, 0], [.45, 1], [.6, 1], [.85, .8], [1, .8]]), .01); } },
    tip: 'Move both ends to the same value. What is left of the area?'
  });

  /* ---------- 11.2 ---------- */
  const LOADS = { fair: [1, 1, 1, 1, 1, 1].map(v => v / 6), six: [.1, .1, .1, .1, .1, .5], two: [.5, 0, 0, 0, 0, .5], low: [.4, .3, .15, .1, .05, 0] };
  const mean = q => q.reduce((u, v, i) => u + v * (i + 1), 0);
  add('balance-point', {
    aria: 'Bars for the values 1 to 6 stand on a beam. The beam rests on one support that can be moved. It is level when the support is at the expected value.',
    view: { w: 460, h: 260 }, max: 560,
    state: { k: 'fair', c: 1.5 },
    base: none,
    draw(s, p) {
      const q = LOADS[s.k], m = mean(q), X = v => 55 + 70 * (v - 1), y = 186, x = X(s.c), most = 57 * Math.asin(56 / (m > s.c ? 440 - x : x - 20)), turn = Math.abs(m - s.c) < .026 ? 0 : clamp((m - s.c) * 7, -Math.min(13, most), Math.min(13, most));   // the low end stays inside the frame
      let o = '';
      q.forEach((v, i) => { o += rect(X(i + 1) - 19, y - 4 - 230 * v, 38, 230 * v, v ? C.shade : C.line, ' stroke="' + C.orange + '" stroke-width="1.5"') + text(X(i + 1), y + 21, i + 1, C.ink, 15); });
      o = '<g transform="rotate(' + turn.toFixed(2) + ' ' + f1(x) + ' ' + y + ')">' + o + rect(20, y - 4, 420, 8, turn ? C.maroon : C.green, ' rx="4"') + '</g>';
      return o + '<path d="M' + f1(x) + ' ' + (y + 4) + 'l-17 42h34z" fill="' + C.fill + '" stroke="' + C.ink + '" stroke-width="1.4"/>' + p.label([x, y + 60], txt(s.c, 2), C.ink, { size: 14 });
    },
    read(s) {
      const m = mean(LOADS[s.k]), d = m - s.c;
      return Math.abs(d) < .026 ? '$E(X) = ' + num(m, 2) + '$<br><b>Balanced.</b> The support is at the expected value.' : 'The support is at ' + num(s.c, 2) + '.<br>The beam tips to the ' + (d > 0 ? 'right, so move the support to the right.' : 'left, so move the support to the left.');
    },
    controls: [
      { type: 'choice', label: 'Weights', options: [['Fair die', 'fair'], ['Many sixes', 'six'], ['Only 1 and 6', 'two'], ['Mostly small', 'low']].map(q => ({ t: q[0], to: { k: q[1] }, ms: 40, on: s => s.k === q[1] })) },
      { type: 'range', key: 'c', label: 'Support', min: 1, max: 6, step: .05, fmt: v => txt(v, 2) }],
    anim: { dur: 6000, at(s, t) { s.k = 'fair'; s.c = snap(keys(t, [[0, 1.5], [.1, 1.5], [.5, 5], [.6, 5], [.92, 3.5], [1, 3.5]]), .01); } },
    tip: 'Choose "Many sixes" and find the new balance point.'
  });

  add('spread', {
    aria: 'Three bars: one at the mean 3 and one on each side. A band shows the distance of one standard deviation on both sides of the mean.',
    view: { w: 480, h: 250 }, max: 580,
    state: { d: 1, q: .2 },
    base: none,
    draw(s, p) {
      const X = v => 60 + 60 * v, y = 200, H = v => 165 * v, sd = Math.sqrt(2 * s.q) * s.d;
      let o = rect(X(3 - sd), 22, 120 * sd, 178, C.fill, ' fill-opacity=".2"') + line([X(3 - sd), 22], [X(3 - sd), 200], C.gold, 1.6, ' stroke-dasharray="5 5"') + line([X(3 + sd), 22], [X(3 + sd), 200], C.gold, 1.6, ' stroke-dasharray="5 5"');
      o += line([30, y], [450, y], C.axis, 1.5); for (let i = 0; i <= 6; i++) o += text(X(i), y + 18, i, C.axis, 13);
      [[3, 1 - 2 * s.q, C.maroon], [3 - s.d, s.q, C.orange], [3 + s.d, s.q, C.orange]].forEach(b => { o += rect(X(b[0]) - 17, y - H(b[1]), 34, H(b[1]), b[2], ' fill-opacity=".85"') + (b[1] > .001 ? p.label([X(b[0]), y - H(b[1]) - 15], txt(b[1], 2), b[2], { size: 13 }) : ''); });
      return o + p.label([X(3), 232], '\u03BC', C.maroon, { size: 17 }) + (sd > .25 ? p.label([X(3 - sd), 232], '\u03BC \u2212 \u03C3', C.gold, { size: 14 }) + p.label([X(3 + sd), 232], '\u03BC + \u03C3', C.gold, { size: 14 }) : '');
    },
    read(s) {
      const v = 2 * s.q * s.d * s.d;
      return '$\\text{Var}(X) = 2 \\cdot ' + num(s.d, 2) + '^2 \\cdot ' + num(s.q, 2) + ' ' + about(v, 2) + ' \\qquad \\sigma ' + about(Math.sqrt(v), 2) + '$<br>The mean is always 3.';
    },
    controls: [
      { type: 'range', key: 'd', label: 'Distance of the outer values', min: 1, max: 3, step: .5, fmt: v => txt(v, 1) },
      { type: 'range', key: 'q', label: 'Probability of each', min: 0, max: .5, step: .05, fmt: v => txt(v, 2) }],
    anim: { dur: 6500, at(s, t) { s.d = snap(keys(t, [[0, 1], [.15, 1], [.5, 2], [1, 2]]), .05); s.q = snap(keys(t, [[0, .2], [.6, .2], [.9, .4], [1, .4]]), .01); } },
    tip: 'Which matters more: twice the distance, or twice the probability?'
  });

  /* ---------- 11.3 ---------- */
  add('tries', {
    aria: 'The sixteen results of four tries as rows of four dots, sorted into five columns by the number of successes. A filled dot is a success.',
    view: { w: 500, h: 250 }, max: 620,
    state: { p: .25, k: 0 },
    base: p => circ(170, 236, 6, C.maroon) + p.label([206, 231], 'success', C.axis, { size: 12 }) + circ(276, 236, 5.4, '#fff', ' stroke="' + C.maroon + '" stroke-width="1.8"') + p.label([306, 231], 'failure', C.axis, { size: 12 }),
    draw(s, p) {
      const k = Math.round(s.k), up = [0, 0, 0, 0, 0]; let o = '';
      for (let i = 0; i < 16; i++) {
        const w = [8, 4, 2, 1].map(b => i & b ? 0 : 1), h = w.reduce((u, v) => u + v), x = 58 + 96 * h, y = 180 - 28 * up[h]++, on = h === k, c = on ? C.maroon : '#B9A9A0';
        o += rect(x - 41, y - 12, 82, 24, on ? '#F3DDB0' : '#FBF6EC', ' rx="6" stroke="' + (on ? C.fill : C.line) + '" stroke-width="1.4"') + w.map((v, j) => circ(x - 27 + 18 * j, y, v ? 6 : 5.2, v ? c : '#fff', ' stroke="' + c + '" stroke-width="1.8"')).join('');
      }
      for (let j = 0; j <= 4; j++) o += text(58 + 96 * j, 212, 'k = ' + j, j === k ? C.maroon : C.axis, 14);
      return o + p.label([58 + 96 * k, 180 - 28 * up[k] - 8], txt(binom(4, k, s.p), 3), C.ink, { size: 15 });
    },
    read(s) {
      const k = Math.round(s.k), n = choose(4, k), q = num(1 - s.p, 2), one = Math.pow(s.p, k) * Math.pow(1 - s.p, 4 - k);
      return '$P(X = ' + k + ') = ' + n + ' \\cdot ' + num(s.p, 2) + '^{' + k + '} \\cdot ' + q + '^{' + (4 - k) + '} ' + about(n * one, 3) + '$<br>' + (n === 1 ? 'There is only 1 such list.' : 'There are ' + n + ' lists, and each has the probability ' + num(one, 4) + '.');
    },
    controls: [
      { type: 'choice', label: 'Successes', options: [0, 1, 2, 3, 4].map(k => ({ t: String(k), to: { k }, ms: 40, on: s => Math.round(s.k) === k })) },
      { type: 'range', key: 'p', label: '$p$', min: .05, max: .95, step: .05, fmt: v => txt(v, 2) }],
    anim: { dur: 6500, at(s, t) { s.p = .25; s.k = t < .15 ? 0 : t < .3 ? 1 : t < .45 ? 2 : t < .6 ? 3 : t < .75 ? 4 : 2; } },
    tip: 'Set $p$ to 0.5. Now all 16 lists have the same probability.'
  });

  const MODES = { eq: ['Exactly', '=', (i, k) => i === k], le: ['At most', '\\le', (i, k) => i <= k], ge: ['At least', '\\ge', (i, k) => i >= k] };
  add('binom', {
    aria: 'Bars of the Binomial distribution. The bars that belong to the question are dark. A triangle under the axis marks the mean.',
    view: { w: 500, h: 256 }, max: 640,
    state: { n: 20, p: .3, k: 6, m: 'eq' },
    base: none,
    draw(s, p) {
      const n = Math.round(s.n), k = Math.min(n, Math.round(s.k)), W = 440 / (n + 1), X = v => 30 + W * (v + .5), q = []; for (let i = 0; i <= n; i++) q.push(binom(n, i, s.p));
      const top = Math.max.apply(null, q), y = 200, step = n > 20 ? 5 : n > 10 ? 2 : 1; let o = '';
      q.forEach((v, i) => { const on = MODES[s.m][2](i, k); o += rect(X(i) - W * .42, y - 165 * v / top, W * .84, 165 * v / top, on ? C.maroon : C.shade, on ? '' : ' fill-opacity=".7"') + (i % step ? '' : text(X(i), y + 17, i, C.axis, 12)); });
      const x = X(n * s.p);
      return o + line([26, y], [474, y], C.axis, 1.5) + '<path d="M' + f1(x) + ' ' + (y + 21) + 'l-7 13h14z" fill="' + C.fill + '" stroke="' + C.ink + '"/>' + p.label([x, y + 41], 'mean ' + txt(n * s.p, 2), C.gold, { size: 13 });
    },
    read(s) {
      const n = Math.round(s.n), k = Math.min(n, Math.round(s.k)); let v = 0; for (let i = 0; i <= n; i++) if (MODES[s.m][2](i, k)) v += binom(n, i, s.p);
      return '$P(X ' + MODES[s.m][1] + ' ' + k + ') \\approx ' + num(v, 3) + '$<br>$np = ' + num(n * s.p, 2) + ' \\qquad \\sigma \\approx ' + num(Math.sqrt(n * s.p * (1 - s.p)), 2) + '$';
    },
    controls: [
      { type: 'choice', label: 'Question', options: Object.keys(MODES).map(m => ({ t: MODES[m][0], to: { m }, ms: 40, on: s => s.m === m })) },
      { type: 'range', key: 'k', label: '$k$', min: 0, max: 30, step: 1, fmt: (v, s) => String(Math.min(Math.round(v), Math.round(s.n))) },
      { type: 'range', key: 'n', label: '$n$', min: 1, max: 30, step: 1, fmt: v => String(Math.round(v)) },
      { type: 'range', key: 'p', label: '$p$', min: .05, max: .95, step: .05, fmt: v => txt(v, 2) }],
    anim: { dur: 6500, at(s, t) { s.n = 20; s.m = 'eq'; s.p = snap(keys(t, [[0, .1], [.1, .1], [.55, .8], [.65, .8], [.95, .3], [1, .3]]), .01); s.k = Math.round(20 * s.p); } },
    tip: 'Choose "At least" and find a $k$ with a probability of about one half.'
  });

  const vote = (n, p) => { let v = 0; for (let k = (n + 1) / 2; k <= n; k++) v += binom(n, k, p); return v; };
  add('vote', {
    aria: 'A curve that shows how often the majority is right, against how often one model is right. The dashed line is a single model.',
    view: { w: 440, h: 300 }, max: 500,
    state: { n: 3, p: .8 },
    base(p) {
      let g = ''; const X = v => 56 + 360 * v, Y = v => 252 - 230 * v;
      for (let v = 0; v <= 1.001; v += .25) g += '<path d="M56 ' + Y(v) + 'H416M' + X(v) + ' 22V252" stroke="' + C.grid + '"/><text x="48" y="' + (Y(v) + 4) + '" text-anchor="end">' + txt(v) + '</text><text x="' + X(v) + '" y="269" text-anchor="middle">' + txt(v) + '</text>';
      return '<g font-size="12" fill="' + C.axis + '">' + g + '</g>' + line([56, 252], [416, 252], C.axis, 1.5) + line([56, 22], [56, 252], C.axis, 1.5) + line([56, 252], [416, 22], C.axis, 1.6, ' stroke-dasharray="6 5"') + p.label([236, 285], 'one model is right', C.axis, { size: 13 }) + p.label([118, 12], 'the majority is right', C.maroon, { size: 13 });
    },
    draw(s, p) {
      const n = Math.round(s.n), X = v => 56 + 360 * v, Y = v => 252 - 230 * v, v = vote(n, s.p);
      return curve(x => vote(n, x), 0, 1, X, Y, C.maroon, 3) + line([X(s.p), 252], [X(s.p), Y(v)], C.orange, 1.8, ' stroke-dasharray="4 4"') + p.dot([X(s.p), Y(s.p)], { r: 4.5, c: '#fff' }) + p.dot([X(s.p), Y(v)], { r: 6 }) + p.label([X(s.p) + (s.p > .5 ? -34 : 34), Y(v) - 6], txt(v, 3), C.ink, { size: 14 });
    },
    read(s) {
      const n = Math.round(s.n), v = vote(n, s.p);
      return '$\\text{one model: } ' + num(s.p, 2) + ' \\qquad \\text{majority of } ' + n + '\\text{: } ' + num(v, 3) + '$<br>' + (n === 1 ? 'One model has nobody to vote with.' : Math.abs(s.p - .5) < .001 ? 'At 0.5 voting changes nothing.' : s.p > .5 ? 'Voting helps.' : 'Voting makes it worse.');
    },
    controls: [
      { type: 'choice', label: 'Models', options: [1, 3, 5, 11, 21].map(n => ({ t: String(n), to: { n }, ms: 40, on: s => Math.round(s.n) === n })) },
      { type: 'range', key: 'p', label: 'One model is right', min: .05, max: .95, step: .05, fmt: v => txt(v, 2) }],
    anim: { dur: 6500, at(s, t) { s.n = t < .3 ? 1 : t < .45 ? 3 : t < .6 ? 5 : t < .75 ? 21 : 5; s.p = snap(keys(t, [[0, .3], [.28, .8], [1, .8]]), .01); } },
    tip: 'Compare 0.45 and 0.55 with 21 models.'
  });

  /* ---------- 11.4 ---------- */
  const axis = (X, y, a, b, st, fmt) => { let o = line([X(a) - 8, y], [X(b) + 8, y], C.axis, 1.5); for (let v = a; v <= b + 1e-9; v += st) o += line([X(v), y], [X(v), y + 4], C.axis, 1.2) + text(X(v), y + 18, fmt ? fmt(v) : txt(v), C.axis, 12); return o; };
  add('bell', {
    aria: 'The Normal density for the chosen mean and standard deviation. The dashed curve is the standard Normal density.',
    view: { w: 500, h: 250 }, max: 620,
    state: { m: 0, s: 1 },
    base: () => axis(v => 250 + 36 * v, 212, -6, 6, 1) + curve(x => bell(x, 0, 1), -6, 6, v => 250 + 36 * v, y => 212 - 220 * y, C.axis, 1.6, ' stroke-dasharray="5 5"'),
    draw(s, p) {
      const X = v => 250 + 36 * v, Y = y => 212 - 220 * y, f = x => bell(x, s.m, s.s), top = f(s.m);
      return under(f, Math.max(-6.4, s.m - s.s), Math.min(6.4, s.m + s.s), X, Y, C.shade, .55) + curve(f, -6.4, 6.4, X, Y, C.maroon, 3) + line([X(s.m), 212], [X(s.m), Y(top)], C.orange, 2, ' stroke-dasharray="4 4"')
        + line([X(s.m), Y(f(s.m + s.s))], [X(s.m + s.s), Y(f(s.m + s.s))], C.orange, 2.4) + p.label([X(s.m + s.s / 2), Y(f(s.m + s.s)) - 14], '\u03C3', C.orange, { size: 16 }) + p.label([X(s.m), 236], '\u03BC', C.maroon, { size: 17 });
    },
    read: s => '$\\mu = ' + num(s.m, 1) + ' \\qquad \\sigma = ' + num(s.s, 2) + ' \\qquad \\text{top: } ' + num(bell(s.m, s.m, s.s), 3) + '$<br>' + (s.s > 1.001 ? 'Wider and lower than the dashed curve. The area is still 1.' : s.s < .999 ? 'Narrower and higher than the dashed curve. The area is still 1.' : 'Same shape as the dashed curve. The area is 1.'),
    controls: [
      { type: 'range', key: 'm', label: '$\\mu$', min: -3, max: 3, step: .5, fmt: v => txt(v, 1) },
      { type: 'range', key: 's', label: '$\\sigma$', min: .5, max: 2.5, step: .1, fmt: v => txt(v, 1) }],
    anim: { dur: 7500, at(s, t) { s.m = snap(keys(t, [[0, 0], [.18, 2.5], [.36, -2.5], [.5, 0], [.86, 0], [1, 1.5]]), .05); s.s = snap(keys(t, [[0, 1], [.5, 1], [.66, .6], [.86, 2], [1, 2]]), .02); } },
    tip: 'Make the bell twice as wide. How high is it now?'
  });

  const N = z => .5 + area(x => bell(x, 0, 1), 0, z);
  add('bell-area', {
    aria: 'A bell curve of test scores with the mean 70. The area between two scores is filled. A second scale shows the z-scores.',
    view: { w: 500, h: 262 }, max: 640,
    state: { a: -1, b: 1 },
    base: p => axis(v => 250 + 62 * v, 194, -3, 3, 1, v => txt(70 + 8 * v)) + axis(v => 250 + 62 * v, 228, -3, 3, 1) + p.label([20, 206], 'score', C.axis, { size: 12 }) + p.label([20, 240], 'z', C.axis, { size: 14 }),
    draw(s, p) {
      const X = v => 250 + 62 * v, Y = y => 194 - 420 * y, f = x => bell(x, 0, 1), a = Math.min(s.a, s.b), b = Math.max(s.a, s.b);
      return under(f, a, b, X, Y, C.shade, .8) + curve(f, -3.6, 3.6, X, Y, C.maroon, 3) + line([X(a), 194], [X(a), Y(f(a))], C.orange, 2.4) + line([X(b), 194], [X(b), Y(f(b))], C.orange, 2.4) + (b - a > .3 ? p.label([X((a + b) / 2), 166], txt(N(b) - N(a), 3), C.ink, { size: 16 }) : '');
    },
    read(s) {
      const a = Math.min(s.a, s.b), b = Math.max(s.a, s.b);
      return '$P(' + num(70 + 8 * a, 1) + ' \\le X \\le ' + num(70 + 8 * b, 1) + ') \\approx ' + num(N(b) - N(a), 3) + '$<br>z-scores: from ' + txt(a, 2) + ' to ' + txt(b, 2);
    },
    controls: [
      { type: 'choice', label: '$\\mu \\pm$', options: [1, 2, 3].map(k => ({ t: '$' + (k > 1 ? k : '') + '\\sigma$', to: { a: -k, b: k }, ms: 800, on: s => Math.abs(s.a + k) < .001 && Math.abs(s.b - k) < .001 })) },
      { type: 'range', key: 'a', label: 'From', min: -3.5, max: 3.5, step: .125, fmt: v => txt(70 + 8 * v, 0) },
      { type: 'range', key: 'b', label: 'To', min: -3.5, max: 3.5, step: .125, fmt: v => txt(70 + 8 * v, 0) }],
    anim: { dur: 6500, at(s, t) { const k = keys(t, [[0, .05], [.2, 1], [.32, 1], [.46, 2], [.58, 2], [.7, 3], [.8, 3], [.95, 1], [1, 1]]); s.a = -k; s.b = k; } },
    tip: 'Find the share of scores between 66 and 78.'
  });

  const POST = ['cat', 'dog', 'rabbit', 'other'];
  const KIND = {
    uni: { t: 'Uniform', lab: 'Largest value', min: 1, max: 10, step: .5, v: 10 },
    exp: { t: 'Exponential', lab: '$\\lambda$', min: .2, max: 2, step: .1, v: 1 },
    poi: { t: 'Poisson', lab: '$\\lambda$', min: .5, max: 8, step: .5, v: 3 },
    cat: { t: 'Categorical' }
  };
  const pois = (k, l) => { let r = Math.exp(-l); for (let i = 1; i <= k; i++) r *= l / i; return r; };
  add('gallery', {
    aria: 'The graph of the chosen distribution: a flat line, a falling curve, bars for counts, or bars for four labels. A triangle marks the mean.',
    view: { w: 480, h: 252 }, max: 600,
    state: { k: 'exp', u: 10, e: 1, l: 3 },
    base: none,
    draw(s, p) {
      const X = v => 40 + 34 * v, y = 200, tri = m => '<path d="M' + f1(X(m)) + ' ' + (y + 22) + 'l-7 13h14z" fill="' + C.fill + '" stroke="' + C.ink + '"/>' + p.label([X(m) + 48, y + 26], 'mean ' + txt(m, 2), C.gold, { size: 13 });
      if (s.k === 'cat') return [.62, .25, .08, .05].map((v, i) => rect(66 + 96 * i, y - 240 * v, 60, 240 * v, C.shade, ' stroke="' + C.orange + '" stroke-width="1.5"') + p.label([96 + 96 * i, y - 240 * v - 14], txt(v, 2), C.maroon, { size: 14 }) + text(96 + 96 * i, y + 19, POST[i], C.ink, 14)).join('') + line([40, y], [448, y], C.axis, 1.5);
      const ax = axis(X, y, 0, 12, 1);
      if (s.k === 'uni') { const h = Math.min(160, 160 * 2 / s.u); return rect(X(0), y - h, 34 * s.u, h, C.shade, ' fill-opacity=".6"') + '<path d="M' + X(0) + ' ' + y + 'V' + f1(y - h) + 'H' + f1(X(s.u)) + 'V' + y + '" fill="none" stroke="' + C.maroon + '" stroke-width="3"/>' + (s.u < 2 ? p.label([X(s.u) + 70, 60], 'higher than drawn', C.axis, { size: 12 }) : '') + ax + tri(s.u / 2); }
      if (s.k === 'exp') { const f = x => s.e * Math.exp(-s.e * x), Y = v => y - 88 * v; return under(f, 0, 12.4, X, Y, C.shade, .6) + curve(f, 0, 12.4, X, Y, C.maroon, 3) + ax + tri(1 / s.e); }
      let o = ''; for (let k = 0; k <= 12; k++) o += rect(X(k) - 13, y - 270 * pois(k, s.l), 26, 270 * pois(k, s.l), C.shade, ' stroke="' + C.orange + '" stroke-width="1.5"');
      return o + ax + tri(s.l);
    },
    read(s) {
      if (s.k === 'uni') return '$f(x) = \\frac{1}{' + num(s.u, 1) + '} \\qquad E(X) = ' + num(s.u / 2, 2) + ' \\qquad \\sigma \\approx ' + num(s.u / Math.sqrt(12), 2) + '$<br>Every value in the range is equally likely.';
      if (s.k === 'exp') return '$f(x) = ' + (Math.abs(s.e - 1) < .001 ? 'e^{-x}' : num(s.e, 1) + ' \\cdot e^{-' + num(s.e, 1) + 'x}') + ' \\qquad E(X) = \\sigma ' + about(1 / s.e, 2) + '$<br>Time until the next event. Short waits are the most likely.';
      if (s.k === 'poi') return '$E(X) = \\text{Var}(X) = ' + num(s.l, 1) + ' \\qquad P(X = 0) \\approx ' + num(Math.exp(-s.l), 3) + '$<br>Number of events in a fixed time.';
      return '$0.62 + 0.25 + 0.08 + 0.05 = 1$<br>One of several labels. Labels are not numbers, so there is no mean.';
    },
    controls: [
      { type: 'choice', label: 'Distribution', options: Object.keys(KIND).map(k => ({ t: KIND[k].t, to: { k }, ms: 40, on: s => s.k === k })) }]
      .concat([['u', 'uni'], ['e', 'exp'], ['l', 'poi']].map(q => ({ type: 'range', key: q[0], label: KIND[q[1]].lab, min: KIND[q[1]].min, max: KIND[q[1]].max, step: KIND[q[1]].step, fmt: v => txt(v, 1), when: s => s.k === q[1] }))),
    anim: { dur: 8000, at(s, t) {
      s.u = snap(keys(t, [[0, 10], [.2, 4], [1, 10]]), .5); s.l = snap(keys(t, [[0, 1], [.28, 1], [.48, 6], [1, 3]]), .5); s.e = snap(keys(t, [[0, .3], [.76, .3], [.95, 1], [1, 1]]), .1);
      s.k = t < .25 ? 'uni' : t < .5 ? 'poi' : t < .72 ? 'cat' : 'exp'; if (t >= 1) { s.u = 10; s.l = 3; }
    } },
    tip: 'For the Poisson distribution, compare a small and a large $\\lambda$.'
  });
})();
