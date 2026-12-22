/* Week 14 figures: floating-point numbers (14.1), round-off and truncation (14.2), bisection (14.3), Newton-Raphson (14.4) */
(function () {
  'use strict';
  const { add, C, clamp, lerp, keys, snap, num, txt } = MFIG;

  const f1 = v => v.toFixed(1);
  const rect = (x, y, w, h, c, e) => w <= 0 || h <= 0 ? '' : '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(h) + '" fill="' + c + '"' + (e || '') + '/>';
  const line = (a, b, c, w, e) => '<path d="M' + f1(a[0]) + ' ' + f1(a[1]) + 'L' + f1(b[0]) + ' ' + f1(b[1]) + '" stroke="' + c + '" stroke-width="' + w + '" stroke-linecap="round"' + (e || '') + '/>';
  const text = (x, y, s, c, size, e) => '<text x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="middle" font-size="' + size + '" font-weight="600" fill="' + c + '"' + (e || '') + '>' + s + '</text>';
  const poly = (pts, c, w, e) => pts.length < 2 ? '' : '<path d="M' + pts.map(q => f1(q[0]) + ' ' + f1(q[1])).join('L') + '" fill="none" stroke="' + c + '" stroke-width="' + w + '" stroke-linejoin="round" stroke-linecap="round"' + (e || '') + '/>';
  const none = () => '';
  const whole = v => String(Math.round(v));
  // 10^k as an SVG label, and a small number in scientific notation for KaTeX
  const pow = k => '10<tspan font-size="75%" dy="-5">' + (k < 0 ? '\u2212' : '') + Math.abs(k) + '</tspan>';
  const sci = v => { if (v === 0) return '0'; if (v >= .001 && v < 1e4) return num(v, 5); const q = v.toExponential(1).split('e'); return q[0] + ' \\times 10^{' + +q[1] + '}'; };

  /* ---------- 14.1 ---------- */
  const digits = (x, k) => { let o = [], r = x; for (let i = 0; i < k; i++) { r *= 2; const d = r >= 1 ? 1 : 0; o.push(d); r -= d; } return o; };
  add('binary-point', {
    aria: 'Twelve tiles for the binary places one half, one quarter, one eighth and so on. A tile with the digit 1 is dark. Below, a bar shows how close the sum of the dark tiles comes to the number.',
    view: { w: 500, h: 214 }, max: 640,
    state: { x: .1, k: 8 },
    base: none,
    draw(s, p) {
      const k = Math.round(s.k), d = digits(s.x, 12); let o = text(24, 63, '0.', C.ink, 22), v = 0;
      d.forEach((q, i) => {
        const on = i < k, x = 42 + 37.4 * i, one = on && q;
        if (one) v += Math.pow(2, -i - 1);
        o += rect(x, 34, 33, 42, one ? C.maroon : on ? '#FBF6EC' : '#fff', ' rx="7" stroke="' + (one ? C.maroon : C.line) + '" stroke-width="1.4"') + text(x + 16.5, 62, on ? q : '', one ? '#fff' : C.ink, 20) + text(x + 16.5, 95, '1/' + Math.pow(2, i + 1), on ? C.axis : '#C9BFB0', i > 8 ? 10 : 11.5);
      });
      const X = q => 42 + 400 * q / s.x;
      return o + rect(42, 132, 400, 26, '#FBF6EC', ' rx="5" stroke="' + C.line + '"') + rect(42, 132, X(v) - 42, 26, C.shade, ' rx="5"') + line([442, 122], [442, 168], C.orange, 2.4, ' stroke-dasharray="5 4"') + p.label([442, 184], txt(s.x, 3), C.orange, { size: 15 }) + p.label([42, 184], '0', C.axis, { size: 14 }) + p.label([240, 184], 'sum of the dark tiles', C.axis, { size: 12 });
    },
    read(s) { const k = Math.round(s.k), v = digits(s.x, k).reduce((a, q, i) => a + q * Math.pow(2, -i - 1), 0), m = s.x - v; return '$0.' + digits(s.x, k).join('') + '_2 = ' + num(v, 12) + '$<br>' + (Math.abs(m) < 1e-12 ? 'Nothing is missing. This number is stored exactly.' : 'Still missing: $' + sci(m) + '$'); },
    controls: [{ type: 'range', key: 'k', label: 'Binary places', min: 1, max: 12, step: 1, fmt: whole }, { type: 'choice', label: 'Number', options: [.1, .3, .375, .625].map(x => ({ t: String(x), from: () => ({ x }), to: { x }, ms: 40, on: s => s.x === x })) }],
    anim: { dur: 6500, at(s, t) { s.x = .1; s.k = Math.round(lerp(1, 12, clamp((t - .06) / .86, 0, 1))); } },
    tip: 'Choose 0.375 or 0.625. How many places do you need until nothing is missing?'
  });

  const toyGap = (x, q) => Math.pow(2, Math.max(-2, Math.min(2, Math.floor(Math.log2(x) + 1e-9))) - q);
  const toy = (x, q) => { const g = toyGap(x, q); return Math.min(Math.round(x / g) * g, 8 - Math.pow(2, 2 - q)); };
  add('gaps', {
    aria: 'A number line from 0 to 8 with a mark for every number that a tiny computer can store. The marks are close together near 0 and far apart near 8. A point shows a real number, and an arrow leads to the nearest mark.',
    view: { w: 500, h: 190 }, max: 640,
    state: { q: 2, x: 5.4 },
    base: none,
    draw(s, p) {
      const q = Math.round(s.q), X = v => 26 + 56 * v, r = toy(s.x, q); let o = '';
      [[.25, '#F8F2E7'], [.5, '#FBE9D8'], [1, '#F8F2E7'], [2, '#FBE9D8'], [4, '#F8F2E7']].forEach(b => { o += rect(X(b[0]), 66, 56 * b[0], 62, b[1]); });
      o += line([X(0), 128], [X(8), 128], C.axis, 1.6);
      for (let e = -2; e <= 2; e++) for (let i = 0; i < Math.pow(2, q); i++) { const v = Math.pow(2, e) * (1 + i / Math.pow(2, q)); o += line([X(v), i ? 100 : 78], [X(v), 128], i ? C.orange : C.maroon, i ? 1.8 : 3); }
      for (let v = 0; v <= 8; v++) o += text(X(v), 148, v, C.axis, 13);
      return o + line([X(s.x), 46], [X(r), 74], C.ink, 2) + p.dot([X(r), 78], { r: 5, c: C.maroon }) + p.dot([X(s.x), 42], { r: 6 }) + p.label([X(s.x), 22], txt(s.x, 2), C.ink, { size: 15 }) + p.label([250, 176], 'long marks: powers of 2', C.axis, { size: 12 });
    },
    read(s) { const q = Math.round(s.q), r = toy(s.x, q); return '$' + num(s.x, 2) + ' \\text{ is stored as } ' + num(r, 5) + ' \\qquad \\text{gap here: } ' + num(toyGap(s.x, q), 5) + '$<br>Rounding error: $' + num(Math.abs(r - s.x), 5) + '$'; },
    controls: [{ type: 'range', key: 'x', label: 'Real number', min: .25, max: 7, step: .05, fmt: v => txt(v, 2) }, { type: 'choice', label: 'Binary digits after the point', options: [1, 2, 3, 4].map(q => ({ t: String(q), from: () => ({ q }), to: { q }, ms: 40, on: s => Math.round(s.q) === q })) }],
    anim: { dur: 7000, at(s, t) { s.q = 2; s.x = snap(keys(t, [[0, .3], [.1, .3], [.8, 6.9], [.96, 5.4], [1, 5.4]]), .05); } },
    tip: 'Move the number from left to right and watch the gap. Then give the computer more digits.'
  });

  /* ---------- 14.2 ---------- */
  const FACT = [1]; for (let i = 1; i <= 12; i++) FACT.push(FACT[i - 1] * i);
  const partial = n => { let v = 0; for (let i = 0; i <= n; i++) v += 1 / FACT[i]; return v; };
  add('truncate', {
    aria: 'A bar made of blocks with the lengths 1, 1, one half, one sixth and so on. It grows towards a dashed line at e. Below, a scale of powers of ten shows the size of the missing part and the limit from the theorem.',
    view: { w: 500, h: 236 }, max: 640,
    state: { n: 6 },
    base(p) {
      let o = rect(30, 40, 150 * Math.E, 44, '#FBE9D8', ' rx="4"') + line([30 + 150 * Math.E, 28], [30 + 150 * Math.E, 96], C.orange, 2.2, ' stroke-dasharray="5 4"') + p.label([30 + 150 * Math.E, 16], 'e', C.orange, { size: 17 });
      for (let i = 0; i <= 2; i++) o += line([30 + 150 * i, 84], [30 + 150 * i, 90], C.axis, 1.4) + text(30 + 150 * i, 105, i, C.axis, 12);
      o += line([40, 176], [460, 176], C.axis, 1.5);
      for (let k = 0; k >= -6; k--) o += line([460 + 70 * k, 172], [460 + 70 * k, 180], C.axis, 1.4) + text(460 + 70 * k, 198, pow(k), C.axis, 13);
      return o + p.label([250, 222], 'size of the missing part', C.axis, { size: 12 });
    },
    draw(s, p) {
      const n = Math.round(s.n), X = v => 460 + 70 * Math.log10(v); let o = '', a = 0;
      for (let i = 0; i <= n; i++) { const w = 150 / FACT[i]; o += rect(30 + 150 * a, 40, w, 44, [C.maroon, C.orange, C.fill][i % 3], w > 6 ? ' stroke="#fff" stroke-width="1.5"' : ''); if (w > 40) o += text(30 + 150 * a + w / 2, 68, i < 2 ? '1' : '1/' + FACT[i], '#fff', 15); a += 1 / FACT[i]; }
      const m = Math.E - partial(n), l = 1 / (n * FACT[n]);
      return o + line([X(l), 160], [X(l), 176], C.gold, 3) + p.label([X(l), 134], 'limit', C.gold, { size: 13, dx: 16 }) + p.dot([X(m), 176], { r: 6.5, c: C.maroon });
    },
    read(s) { const n = Math.round(s.n), l = 1 / (n * FACT[n]); return '$\\text{sum} \\approx ' + num(partial(n), 7) + ' \\qquad \\text{missing} \\approx ' + sci(Math.E - partial(n)) + '$<br>Limit from the theorem: $\\frac{1}{' + n + ' \\cdot ' + n + '!} \\approx ' + sci(l) + '$'; },
    controls: [{ type: 'range', key: 'n', label: 'Last term $\\frac{1}{n!}$, $n$', min: 1, max: 8, step: 1, fmt: whole }],
    anim: { dur: 6000, at(s, t) { s.n = Math.round(keys(t, [[0, 1], [.1, 1], [.7, 8], [.82, 8], [.96, 6], [1, 6]])); } },
    tip: 'In the bar you see nothing new after $n = 5$. Look at the scale below it.'
  });

  add('drift', {
    aria: 'A graph of the error of a clock against the number of ticks. The error is a straight line that starts at 0. With fewer stored decimals the line is steeper.',
    view: { w: 500, h: 286 }, max: 620,
    state: { t: 9000, d: 2 },
    base(p) {
      let o = '';
      for (let v = 0; v <= 30; v += 10) o += line([60, 226 - 6 * v], [470, 226 - 6 * v], C.grid, 1.2) + text(42, 230 - 6 * v, v, C.axis, 12);
      for (let v = 0; v <= 10000; v += 2500) o += text(60 + .041 * v, 245, v.toLocaleString('en-US'), C.axis, 12);
      return o + line([60, 226], [470, 226], C.axis, 1.5) + line([60, 226], [60, 20], C.axis, 1.5) + p.label([128, 20], 'error in seconds', C.maroon, { size: 13 }) + p.label([265, 270], 'number of ticks', C.axis, { size: 12 });
    },
    draw(s, p) {
      const X = t => 60 + .041 * t, Y = e => 226 - 6 * e, r = d => Math.pow(10, -d) / 3; let o = '';
      [2, 3, 4].forEach(d => { o += line([60, 226], [X(10000), Y(10000 * r(d))], C.line, 2); });
      return o + line([60, 226], [X(s.t), Y(s.t * r(s.d))], C.maroon, 3.4) + line([X(s.t), Y(s.t * r(s.d))], [X(s.t), 226], C.axis, 1.5, ' stroke-dasharray="4 4"') + p.dot([X(s.t), Y(s.t * r(s.d))], { r: 6.5 }) + p.label([X(s.t), Y(s.t * r(s.d))], num(s.t * r(s.d), 2) + ' s', C.maroon, { size: 14, dx: -34, dy: -14 });
    },
    read(s) { const t = Math.round(s.t); return '$\\frac{1}{3} - 0.' + '3'.repeat(s.d) + ' \\approx ' + sci(Math.pow(10, -s.d) / 3) + ' \\qquad \\text{after } ' + t.toLocaleString('en-US').replace(',', '{,}') + ' \\text{ ticks: } ' + num(t * Math.pow(10, -s.d) / 3, 3) + '$ seconds<br>One more decimal makes the error 10 times smaller.'; },
    controls: [{ type: 'range', key: 't', label: 'Ticks', min: 0, max: 10000, step: 100, fmt: v => Math.round(v).toLocaleString('en-US') }, { type: 'choice', label: 'Stored value', options: [2, 3, 4].map(d => ({ t: '0.' + '3'.repeat(d), from: () => ({ d }), to: { d }, ms: 40, on: s => s.d === d })) }],
    anim: { dur: 5500, at(s, t) { s.d = 2; s.t = snap(lerp(0, 9000, clamp((t - .06) / .86, 0, 1)), 100); } },
    tip: 'With 0.33, how many ticks does it take until the clock is wrong by 10 seconds?'
  });

  const six = v => v.toPrecision(6);
  add('cancel', {
    aria: 'Two rows of digits: the square root of x plus 1 and the square root of x, each with 6 significant digits. Equal digits at the front are gray, because they cancel. The other digits are dark.',
    view: { w: 500, h: 196 }, max: 620,
    state: { k: 4 },
    base: p => p.label([62, 58], '\u221A(x + 1)', C.ink, { size: 17 }) + p.label([62, 116], '\u221Ax', C.ink, { size: 17 }),
    draw(s, p) {
      const x = Math.pow(10, Math.round(s.k)), a = six(Math.sqrt(x + 1)), b = six(Math.sqrt(x)); let o = '', same = true, n = 0, px = 128;
      for (let i = 0; i < a.length; i++) {
        if (a[i] === '.') { o += text(px + 5, 74, '.', C.ink, 26) + text(px + 5, 132, '.', C.ink, 26); px += 14; continue; }
        if (a[i] !== b[i]) same = false;
        if (same) n++;
        [a[i], b[i]].forEach((d, j) => { o += rect(px, 38 + 58 * j, 40, 46, same ? '#F3EDE2' : C.maroon, ' rx="7"') + text(px + 20, 69 + 58 * j, d, same ? '#A89E90' : '#fff', 23); });
        px += 46;
      }
      return o + p.label([250, 174], n + (n === 1 ? ' digit cancels, ' : ' digits cancel, ') + (6 - n) + (6 - n === 1 ? ' is left' : ' are left'), C.orange, { size: 15 });
    },
    read(s) { const x = Math.pow(10, Math.round(s.k)), a = +six(Math.sqrt(x + 1)), b = +six(Math.sqrt(x)), t = 1 / (Math.sqrt(x + 1) + Math.sqrt(x)), d = +(a - b).toFixed(6), g = +six(1 / +six(a + b)); return '$\\text{difference: } ' + num(d, 6) + ' \\qquad \\text{without subtraction: } ' + num(g, 8) + '$<br>Relative error of the difference: about ' + num(100 * Math.abs(d - t) / t, 2) + '%'; },
    controls: [{ type: 'range', key: 'k', label: '$x$', min: 1, max: 6, step: 1, fmt: v => Math.pow(10, Math.round(v)).toLocaleString('en-US') }],
    anim: { dur: 6500, at(s, t) { s.k = Math.round(keys(t, [[0, 1], [.12, 1], [.72, 6], [.86, 6], [.97, 5], [1, 5]])); } },
    tip: 'Move $x$ to 1,000,000. What does the difference say now?'
  });

  /* ---------- 14.3 ---------- */
  const EQ = { a: [x => x * x * x - x - 2, 'x^3 - x - 2'], b: [x => x * x - 2, 'x^2 - 2'], c: [x => 5 - x * x * x, '5 - x^3'] };
  const halves = (f, k) => { let a = 1, b = 2; for (let i = 0; i < k; i++) { const m = (a + b) / 2; if (f(a) * f(m) <= 0) b = m; else a = m; } return [a, b]; };
  add('bisect', {
    aria: 'The graph of a function that crosses the x-axis between 1 and 2. A light band shows the current interval, and a dashed line its midpoint. With every step the band becomes half as wide.',
    view: { x: [.7, 2.3], y: [-3.4, 5], w: 480, sy: .115 }, max: 620,
    state: { k: 3, f: 'a' },
    base: p => p.grid({ ticks: false }) + [1, 1.5, 2].map(v => p.label([v, 0], txt(v), C.axis, { size: 12, dy: 16 })).join(''),
    draw(s, p) {
      const f = EQ[s.f][0], k = Math.round(s.k), [a, b] = halves(f, k), m = (a + b) / 2;
      return rect(p.X(a), 11, p.X(b) - p.X(a), p.H - 22, C.fill, ' fill-opacity=".28"') + p.line([a, -3.2], [a, 4.9], C.orange, { w: 1.6 }) + p.line([b, -3.2], [b, 4.9], C.orange, { w: 1.6 }) + p.dash([m, -3.2], [m, 4.9], C.ink)
        + p.curve(f, .7, 2.3, C.maroon) + p.dot([a, f(a)], { r: 5, c: f(a) < 0 ? C.maroon : C.fill }) + p.dot([b, f(b)], { r: 5, c: f(b) < 0 ? C.maroon : C.fill }) + p.dot([m, f(m)], { r: 4, c: '#fff' }) + p.label([a, -2.9], 'a', C.orange, { dx: -12 }) + p.label([b, -2.9], 'b', C.orange, { dx: 12 });
    },
    read(s) { const f = EQ[s.f][0], k = Math.round(s.k), [a, b] = halves(f, k), m = (a + b) / 2, L = f(a) * f(m) <= 0; return '$a = ' + num(a, 7) + ' \\qquad b = ' + num(b, 7) + ' \\qquad f(m) \\approx ' + num(f(m), 4) + '$<br>$f(a)$ is ' + (f(a) < 0 ? 'negative' : 'positive') + ' and $f(m)$ is ' + (f(m) < 0 ? 'negative' : 'positive') + ', so keep the ' + (L ? 'left' : 'right') + ' half.'; },
    controls: [{ type: 'range', key: 'k', label: 'Steps done', min: 0, max: 7, step: 1, fmt: whole }, { type: 'choice', label: '$f(x)$', options: Object.keys(EQ).map(q => ({ t: '$' + EQ[q][1] + '$', from: () => ({ f: q, k: 0 }), to: { k: 0 }, ms: 40, on: s => s.f === q })) }],
    anim: { dur: 7500, at(s, t) { s.f = 'a'; s.k = Math.round(keys(t, [[0, 0], [.1, 0], [.8, 6], [.9, 6], [.98, 3], [1, 3]])); } },
    tip: 'Choose another function. Decide which half to keep, before you move the slider.'
  });

  const logAxis = (p, hi, lo, X1, steps, st) => { let o = ''; for (let k = hi; k >= lo; k -= 2) o += line([64, 26 + 12 * (hi - k)], [474, 26 + 12 * (hi - k)], C.grid, 1.2) + text(38, 31 + 12 * (hi - k), pow(k), C.axis, 12); const y = 26 + 12 * (hi - lo); for (let i = 0; i <= steps; i += st) o += text(X1(i), y + 18, i, C.axis, 12); return o + line([64, y], [474, y], C.axis, 1.5) + p.label([269, y + 40], 'step', C.axis, { size: 12 }); };
  add('halving', {
    aria: 'A graph with the step on the horizontal axis and the length of the interval on a scale of powers of ten. The points fall along a straight line. A dashed line marks the length that you want.',
    view: { w: 500, h: 220 }, max: 620,
    state: { e: 3 },
    base: p => logAxis(p, 0, -12, i => 64 + 10 * i, 40, 5),
    draw(s, p) {
      const e = Math.round(s.e), n = Math.ceil(e * Math.log2(10)), X = i => 64 + 10 * i, Y = k => 26 - 12 * k; let o = line([64, Y(-e)], [474, Y(-e)], C.gold, 2, ' stroke-dasharray="6 5"');
      for (let i = 0; i <= 40; i++) { const y = -i * Math.log10(2); if (y >= -12) o += '<circle cx="' + X(i) + '" cy="' + f1(Y(y)) + '" r="3.4" fill="' + (i <= n ? C.maroon : C.line) + '"/>'; }
      return o + line([X(n), Y(-n * Math.log10(2))], [X(n), Y(-12)], C.orange, 1.8, ' stroke-dasharray="4 4"') + p.dot([X(n), Y(-n * Math.log10(2))], { r: 6.5 }) + p.label([X(n), Y(-n * Math.log10(2))], n + ' steps', C.orange, { size: 14, dx: 42, dy: -10 });
    },
    read(s) { const e = Math.round(s.e), n = Math.ceil(e * Math.log2(10)); return '$n > \\log_2 10^{' + e + '} \\approx ' + num(e * Math.log2(10), 2) + ' \\qquad n = ' + n + '$<br>Then the length is $2^{-' + n + '} \\approx ' + sci(Math.pow(2, -n)) + '$.'; },
    controls: [{ type: 'range', key: 'e', label: 'Decimals you want', min: 1, max: 11, step: 1, fmt: whole }],
    anim: { dur: 5500, at(s, t) { s.e = Math.round(keys(t, [[0, 1], [.1, 1], [.65, 11], [.78, 11], [.96, 3], [1, 3]])); } },
    tip: 'How many more steps do you need for 6 decimals than for 3?'
  });

  /* ---------- 14.4 ---------- */
  // k steps of Newton-Raphson, drawn one after the other. A part of a step first goes up to the curve, then down the tangent line.
  const steps = (f, d, x, k) => { const r = [x]; for (let i = 0; i < k; i++) r.push(x = x - f(x) / d(x)); return r; };
  function slide(p, f, d, x0, k) {
    const q = steps(f, d, x0, Math.ceil(k - 1e-6)); let o = '';
    for (let i = 0; i < k - 1e-6; i++) {
      const t = Math.min(1, k - i), up = clamp(t / .35, 0, 1), dn = clamp((t - .35) / .65, 0, 1), y = f(q[i]);
      o += p.dash([q[i], 0], [q[i], y * up], C.axis);
      if (dn) o += p.line([q[i], y], [lerp(q[i], q[i + 1], dn), lerp(y, 0, dn)], C.orange, { w: 2.6 });
      if (up === 1) o += p.dot([q[i], y], { r: 4.5, c: C.maroon });
    }
    const n = Math.floor(k + 1e-6);
    for (let i = 0; i <= n; i++) o += p.dot([q[i], 0], { r: i === n ? 6.5 : 4 });
    return o;
  }
  const sq = x => x * x - 2, sqd = x => 2 * x;
  add('newton', {
    aria: 'The graph of x squared minus 2. From a start on the x-axis, a dashed line goes up to the curve, and the tangent line leads down to the next guess. The guesses come close to the root very quickly.',
    view: { x: [-.3, 4.2], y: [-3, 14.5], w: 480, sy: .165 }, max: 640,
    state: { x: 3.5, k: 3 },
    base: p => p.grid({ ticks: false }) + [1, 2, 3, 4].map(v => p.label([v, 0], txt(v), C.axis, { size: 12, dy: 16 })).join('') + p.curve(sq, -.3, 4.1, C.maroon) + p.label([3.62, 12.4], 'f(x) = x\u00B2 \u2212 2', C.maroon, { size: 14, dx: -64 }),
    draw(s, p) { return slide(p, sq, sqd, s.x, s.k) + p.label([s.x, 0], 'start', C.ink, { size: 13, dy: 32 }); },
    read(s) { const n = Math.floor(s.k + 1e-6), q = steps(sq, sqd, s.x, n); return '$' + q.map((v, i) => 'x_' + i + ' ' + (i ? '\\approx ' + num(v, i > 2 ? 8 : 4) : '= ' + num(v, 2))).join(' \\qquad ') + '$<br>Error: $' + sci(Math.abs(q[n] - Math.SQRT2)) + '$'; },
    controls: [{ type: 'range', key: 'x', label: 'Start $x_0$', min: .3, max: 4, step: .1, fmt: v => txt(v, 1) }, { type: 'choice', label: 'Steps', options: [0, 1, 2, 3, 4].map(k => ({ t: String(k), to: { k }, ms: 900, on: s => Math.abs(s.k - k) < 1e-6 })) }],
    anim: { dur: 8000, at(s, t) { s.x = 3.5; s.k = t < .06 ? 0 : t > .94 ? 3 : 3 * (t - .06) / .88; } },
    tip: 'Set the start to 0.5. Where does the first step go, and why?'
  });

  const ERR = (() => { let a = 1, b = 2; const r = []; for (let i = 1; i <= 20; i++) { const m = (a + b) / 2; r.push([i, Math.abs(m - Math.SQRT2)]); if (sq(m) > 0) b = m; else a = m; } return r; })();
  add('race', {
    aria: 'The errors of both methods on a scale of powers of ten. The bisection points fall slowly to the right. The Newton-Raphson points fall steeply, and after about five steps they reach the limit of floating-point numbers.',
    view: { w: 500, h: 294 }, max: 640,
    state: { k: 20, x: 1 },
    base: p => logAxis(p, 2, -16, i => 64 + 20 * i, 20, 5),
    draw(s, p) {
      const X = i => 64 + 20 * i, Y = v => 26 + 12 * (2 - Math.log10(Math.max(v, 1e-16))), k = Math.round(s.k);
      const nw = steps(sq, sqd, s.x, 12).map((v, i) => [i, Math.abs(v - Math.SQRT2)]), stop = nw.findIndex(q => q[1] < 1e-15), good = nw.slice(0, stop < 0 ? 13 : stop + 1), A = ERR.filter(q => q[0] <= k), B = good.filter(q => q[0] <= k);
      const show = (q, c) => poly(q.map(v => [X(v[0]), Y(v[1])]), c, 2.6) + q.map(v => '<circle cx="' + X(v[0]) + '" cy="' + f1(Y(v[1])) + '" r="4.4" fill="' + c + '" stroke="#fff" stroke-width="1.2"/>').join('');
      return show(A, C.fill) + show(B, C.maroon) + p.label([400, 86], 'bisection', C.gold, { size: 14 }) + p.label([X(good[good.length - 1][0]) + 70, 206], 'Newton\u2013Raphson', C.maroon, { size: 14, dx: 10 });
    },
    read(s) { const k = Math.round(s.k), n = steps(sq, sqd, s.x, Math.min(k, 12)), e = Math.abs(n[n.length - 1] - Math.SQRT2); return 'After ' + k + (k === 1 ? ' step:' : ' steps:') + '<br>$\\text{bisection: } ' + sci(ERR[k - 1][1]) + ' \\qquad \\text{Newton\u2013Raphson: } ' + (e < 1e-15 ? '\\text{as exact as a float can be}' : sci(e)) + '$'; },
    controls: [{ type: 'range', key: 'k', label: 'Step', min: 1, max: 20, step: 1, fmt: whole }, { type: 'choice', label: 'Newton starts at', options: [1, 2, 100].map(x => ({ t: String(x), from: () => ({ x }), to: { x }, ms: 40, on: s => s.x === x })) }],
    anim: { dur: 6500, at(s, t) { s.x = 1; s.k = Math.round(lerp(1, 20, clamp((t - .06) / .86, 0, 1))); } },
    tip: 'Start Newton at 100. When does it overtake bisection?'
  });

  const cu = x => x * x * x - 2 * x + 2, cud = x => 3 * x * x - 2;
  const STARTS = [[-2.6, 'a good start', 'The guesses come close to the root.'], [0, 'a circle', 'The guesses jump between 0 and 1 forever.'], [.82, 'almost flat', 'The tangent line is almost horizontal, so the next guess is far outside of the picture.']];
  add('newton-fail', {
    aria: 'The graph of x cubed minus 2 x plus 2 with one root near minus 1.77. Three starts are possible: one finds the root, one jumps between 0 and 1, and one has an almost flat tangent line that leaves the picture.',
    view: { x: [-3.1, 2.3], y: [-11, 7], w: 480, sy: .2 }, max: 640,
    state: { x: 0, k: 4 },
    base: p => p.grid({ ticks: false }) + [-3, -2, -1, 1, 2].map(v => p.label([v, 0], txt(v), C.axis, { size: 12, dy: 16 })).join('') + p.curve(cu, -3, 2.2, C.maroon),
    draw(s, p) { return slide(p, cu, cud, s.x, s.k) + p.label([s.x, 0], 'start', C.ink, { size: 13, dy: 32 }); },
    read(s) { const n = Math.floor(s.k + 1e-6), q = steps(cu, cud, s.x, n); return '$' + q.map(v => num(v, 2)).join(' \\to ') + '$<br>' + (n ? STARTS.find(v => v[0] === s.x)[2] : 'Watch the first step.'); },
    controls: [{ type: 'choice', label: 'Start', options: STARTS.map(v => ({ t: '$' + num(v[0]) + '$: ' + v[1], from: () => ({ x: v[0], k: 0 }), to: { k: v[0] === .82 ? 1 : 4 }, ms: v[0] === .82 ? 2200 : 5000, on: s => s.x === v[0] })) }],
    anim: { dur: 7500, at(s, t) { s.x = 0; s.k = t < .06 ? 0 : t > .94 ? 4 : 4 * (t - .06) / .88; } },
    tip: 'Try all three starts. Only one of them goes straight to the root.'
  });
})();
