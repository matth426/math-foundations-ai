/* Week 17 figures: one change at a time (17.1), derivatives (17.2), many uncertain inputs (17.3), report and presentation (17.4) */
(function () {
  'use strict';
  const { add, C, clamp, keys, seg, snap, num, txt } = MFIG;

  const f1 = v => v.toFixed(1);
  const rect = (x, y, w, h, c, e) => w <= 0 || h <= 0 ? '' : '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(h) + '" fill="' + c + '"' + (e || '') + '/>';
  const line = (a, b, c, w, e) => '<path d="M' + f1(a[0]) + ' ' + f1(a[1]) + 'L' + f1(b[0]) + ' ' + f1(b[1]) + '" stroke="' + c + '" stroke-width="' + w + '" stroke-linecap="round"' + (e || '') + '/>';
  const text = (x, y, s, c, size, e) => '<text x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="middle" font-size="' + size + '" font-weight="600" fill="' + c + '"' + (e || '') + '>' + s + '</text>';
  const poly = (pts, c, w, e) => pts.length < 2 ? '' : '<path d="M' + pts.map(q => f1(q[0]) + ' ' + f1(q[1])).join('L') + '" fill="none" stroke="' + c + '" stroke-width="' + w + '" stroke-linejoin="round" stroke-linecap="round"' + (e || '') + '/>';
  const END = ' text-anchor="end"', START = ' text-anchor="start"';
  const side = (x, y, s, c, size, a) => text(x, y, s, c, size).replace(' text-anchor="middle"', a);
  const whole = v => String(Math.round(v));
  const signed = (v, d) => (v > 0 ? '+' : '') + num(v, d);

  /* ---------- 17.1 ---------- */
  add('whatif', {
    aria: 'The waiting time against the number of people in the line. A dashed line shows the old model, a solid line shows the changed model, and a horizontal line marks the limit of 10 minutes.',
    view: { x: [-1, 11.6], y: [-2, 17], w: 500, sy: .5 }, max: 640,
    state: { a: .8, b: 1.2, n: 7 },
    base: p => p.grid({ x: 1, y: 5 }) + p.label([9.4, 0], 'people in front of you', C.axis, { size: 12, dy: 31 }) + p.label([1.3, 16.2], 'minutes', C.axis, { size: 12 }) + p.line([0, 10], [11.5, 10], C.orange, { w: 2.4 }) + p.label([1.4, 10], '10-minute limit', C.orange, { size: 13, dy: -13 }),
    draw(s, p) {
      const T = n => s.a + s.b * n, late = T(s.n) > 10 + 1e-9;
      return p.dash([0, .8], [11.5, .8 + 1.2 * 11.5], C.axis) + p.line([0, T(0)], [11.5, T(11.5)], C.maroon) + p.line([s.n, 0], [s.n, T(s.n)], late ? C.orange : C.fill, { w: 4, o: .8 }) + p.dot([s.n, T(s.n)], { r: 7, c: late ? C.orange : C.fill });
    },
    read(s) { const t = s.a + s.b * s.n, max = Math.floor((10 - s.a) / s.b + 1e-9); return '$T = ' + num(s.a, 1) + ' + ' + num(s.b, 2) + ' \\cdot ' + Math.round(s.n) + ' = ' + num(t, 2) + ' \\text{ minutes}$<br>' + (t > 10 + 1e-9 ? '<b>Late!</b>' : 'On time.') + ' With these numbers, you can join the line if at most ' + max + ' people are in front of you.'; },
    controls: [{ type: 'range', key: 'a', label: 'Your own order', min: .4, max: 2, step: .1, fmt: v => txt(v, 1) }, { type: 'range', key: 'b', label: 'Time per person', min: .8, max: 1.6, step: .05, fmt: v => txt(v, 2) }, { type: 'range', key: 'n', label: 'People', min: 1, max: 11, step: 1, fmt: whole }],
    anim: { dur: 8500, at(s, t) { s.n = 7; s.a = snap(keys(t, [[0, .8], [.1, .8], [.28, 1], [.42, 1], [.55, .8], [1, .8]]), .1); s.b = snap(keys(t, [[0, 1.2], [.6, 1.2], [.88, 1.4], [1, 1.4]]), .05); } },
    tip: 'Set the time per person back to 1.2. How long may your own order take before you are late?'
  });

  const PR = (N, p, c, R) => N * (p - c) - R;
  const BASE = [100, 25, 10, 600], NAME = ['cups', 'price', 'cost', 'rent'];
  const SETS = [[[70, 130], [23, 27], [9, 12], [550, 650]], [[90, 110], [22.5, 27.5], [9, 11], [540, 660]]];
  const run = (i, v) => { const q = BASE.slice(); q[i] = v; return PR.apply(null, q); };
  const TX = v => 78 + .285 * (v - 200);
  add('tornado', {
    aria: 'A tornado chart with four horizontal bars, one for each input. A vertical line marks the baseline profit of 900 pesos. The longest bar is at the top.',
    view: { w: 500, h: 264 }, max: 640,
    state: { m: 0, g: 1 },
    base(p) { let o = ''; for (let v = 200; v <= 1600; v += 200) o += line([TX(v), 22], [TX(v), 212], C.grid, 1.2) + text(TX(v), 230, v, C.axis, 12); return o + p.label([278, 250], 'profit in pesos', C.axis, { size: 12 }); },
    draw(s, p) {
      const m = Math.round(s.m), row = SETS[m].map((r, i) => ({ i, r, a: run(i, r[0]), b: run(i, r[1]) })).sort((u, v) => Math.abs(v.b - v.a) - Math.abs(u.b - u.a));
      return row.map((q, k) => {
        const g = clamp(s.g * 4 - k, 0, 1), y = 34 + 44 * k, X = v => TX(900 + (v - 900) * g), up = q.b > q.a;
        return rect(X(Math.min(q.a, q.b)), y, X(900) - X(Math.min(q.a, q.b)), 30, C.shade) + rect(X(900), y, X(Math.max(q.a, q.b)) - X(900), 30, C.maroon) + side(66, y + 20, NAME[q.i], C.ink, 14, END)
          + (g > .98 ? p.label([TX(Math.min(q.a, q.b)), y + 15], txt(up ? q.r[0] : q.r[1], 1), C.axis, { size: 12.5, dx: -19, dy: -1 }) + p.label([TX(Math.max(q.a, q.b)), y + 15], txt(up ? q.r[1] : q.r[0], 1), C.axis, { size: 12.5, dx: 19, dy: -1 }) : '');
      }).join('') + line([TX(900), 20], [TX(900), 212], C.ink, 2);
    },
    read(s) { const q = SETS[Math.round(s.m)].map((r, i) => [Math.abs(run(i, r[1]) - run(i, r[0])), NAME[i]]).sort((u, v) => v[0] - u[0]); return 'Swings: $' + q.map(v => '\\text{' + v[1] + ' } ' + num(v[0], 0)).join(' \\qquad ') + '$'; },
    controls: [{ type: 'choice', label: 'Ranges', options: [['realistic', 0], ['10% for all', 1]].map(q => ({ t: q[0], from: () => ({ m: q[1], g: 0 }), to: { g: 1 }, ms: 1600, on: s => s.m === q[1] })) }],
    anim: { dur: 5000, at(s, t) { s.m = 0; s.g = clamp((t - .06) / .8, 0, 1); } },
    tip: 'The small numbers at the ends are the low and the high input. Switch the ranges. Which bar is at the top now?'
  });

  /* ---------- 17.2 ---------- */
  const EL = [15 / 9, 25 / 9, -10 / 9, -6 / 9], COL = [C.maroon, C.orange, C.gold, C.axis];
  const SX = v => 252 + 9.4 * v, SY = v => 214 - .112 * v;
  add('spider', {
    aria: 'Four straight lines through one common point, the baseline. Each line shows the profit when one input changes by some percent. The line of the price is the steepest one.',
    view: { w: 500, h: 292 }, max: 640,
    state: { d: 10, k: 1 },
    base(p) { let o = ''; for (let v = 0; v <= 1600; v += 400) o += line([54, SY(v)], [450, SY(v)], v ? C.grid : C.axis, v ? 1.2 : 1.5) + side(46, SY(v) + 4, v, C.axis, 12, END); for (let v = -20; v <= 20; v += 10) o += text(SX(v), 252, (v > 0 ? '+' : '') + txt(v) + '%', C.axis, 12); return o + line([SX(0), 26], [SX(0), 236], C.line, 1.5) + p.label([252, 270], 'change of the input', C.axis, { size: 12 }); },
    draw(s, p) {
      const y = (i, d) => SY(900 * (1 + EL[i] * d / 100)), k = Math.round(s.k);
      return [0, 1, 2, 3].map(i => line([SX(-20), y(i, -20)], [SX(20), y(i, 20)], COL[i], i === k ? 4 : 2, i === k ? '' : ' opacity=".45"') + side(SX(20) + 6, y(i, 20) + [4, 4, 11, 0][i], NAME[i], COL[i], 13, START)).join('')
        + line([SX(s.d), SY(0)], [SX(s.d), y(k, s.d)], COL[k], 1.6, ' stroke-dasharray="5 4"') + p.dot([SX(s.d), y(k, s.d)], { r: 7 });
    },
    read(s) { const k = Math.round(s.k), d = Math.round(s.d), v = BASE[k] * (1 + d / 100); return '$\\text{' + NAME[k] + ': } ' + num(v, 1) + ' \\qquad \\text{profit: } ' + num(run(k, v), 0) + '$ (' + signed(EL[k] * d, 1).replace('-', '\u2212') + '%)<br>Relative sensitivity: $E \\approx ' + num(EL[k], 2) + '$'; },
    controls: [{ type: 'choice', label: 'Input', options: NAME.map((n, i) => ({ t: n, from: () => ({ k: i }), to: s => ({ d: s.d }), ms: 40, on: s => Math.round(s.k) === i })) }, { type: 'range', key: 'd', label: 'Change', min: -20, max: 20, step: 1, fmt: v => txt(v, 0) + '%' }],
    anim: { dur: 9000, at(s, t) { const i = Math.min(3, Math.floor(t * 4.001)), u = t * 4 - i; s.k = [0, 2, 3, 1][i]; s.d = Math.round(i === 3 ? keys(u, [[0, 0], [.3, -20], [.75, 10], [1, 10]]) : keys(u, [[0, 0], [.25, -20], [.75, 20], [1, 0]])); } },
    tip: 'Which line goes down, and why? Compare the profit for +10% in the price and +10% in the rent.'
  });

  const GX = n => 58 + 20.5 * n;
  add('growth', {
    aria: 'Two curves for the number of views of a video, day by day. They start together. The curve with the slightly larger growth factor moves away more and more.',
    view: { w: 500, h: 284 }, max: 640,
    state: { e: 1, n: 20 },
    base(p) { let o = ''; for (let n = 0; n <= 20; n += 5) o += text(GX(n), 250, n, C.axis, 12); return o + line([54, 232], [482, 232], C.axis, 1.5) + p.label([268, 270], 'day', C.axis, { size: 12 }) + p.label([86, 24], 'views', C.axis, { size: 12 }); },
    draw(s, p) {
      const n = Math.round(s.n), V = (e, i) => 500 * Math.pow(1.2 * (1 + e / 100), i), top = Math.max(V(s.e, n), V(0, n), 1200) * 1.06, Y = v => 232 - 200 * v / top;
      const step = [500, 1000, 2000, 5000, 10000, 20000, 50000].find(q => top / q <= 5) || 100000; let o = '';
      for (let v = step; v < top; v += step) o += line([54, Y(v)], [482, Y(v)], C.grid, 1.2) + side(50, Y(v) + 4, v >= 1000 ? txt(v / 1000, 1) + 'k' : v, C.axis, 12, END);
      const c = e => { const q = []; for (let i = 0; i <= n; i++) q.push([GX(i), Y(V(e, i))]); return q; }, a = c(0), b = c(s.e);
      return o + '<path d="M' + a.concat(b.slice().reverse()).map(q => f1(q[0]) + ' ' + f1(q[1])).join('L') + 'Z" fill="' + C.shade + '" fill-opacity=".45"/>' + poly(b, C.orange, 2.6) + poly(a, C.maroon, 2.6) + b.map(q => p.dot(q, { r: 3.6, c: C.orange })).join('') + a.map(q => p.dot(q, { r: 3.6, c: C.maroon })).join('');
    },
    read(s) { const n = Math.round(s.n), e = +s.e.toFixed(1), x = 100 * (Math.pow(1 + e / 100, n) - 1); return 'Factor $' + num(1.2 * (1 + e / 100), 4) + '$ and not $1.2$, after ' + n + (n === 1 ? ' day' : ' days') + '<br>Shortcut: ' + signed(n * e, 1).replace('-', '\u2212') + '%. Exact change of the views: <b>' + signed(x, 1).replace('-', '\u2212') + '%</b>.'; },
    controls: [{ type: 'range', key: 'e', label: 'Error in the factor', min: -5, max: 5, step: .5, fmt: v => txt(v, 1) + '%' }, { type: 'range', key: 'n', label: 'Days', min: 1, max: 20, step: 1, fmt: whole }],
    anim: { dur: 7500, at(s, t) { s.n = Math.max(1, Math.round(20 * clamp((t - .03) / .55, 0, 1))); s.e = snap(keys(t, [[0, 1], [.62, 1], [.92, 3], [1, 3]]), .5); } },
    tip: 'Keep the error at 1% and change the days. When is the shortcut still good?'
  });

  /* ---------- 17.3 ---------- */
  const AX = a => 58 + 440 * a, AY = v => 232 - .3 * v;
  add('settle', {
    aria: 'A curve that shows the fixed point for each value of a between 0 and 0.95. It is almost flat on the left and very steep on the right. A shaded band shows how an uncertain a becomes an uncertain fixed point.',
    view: { w: 500, h: 284 }, max: 640,
    state: { a: .7, u: .05 },
    base(p) { let o = ''; for (let v = 0; v <= 600; v += 200) o += line([54, AY(v)], [484, AY(v)], v ? C.grid : C.axis, v ? 1.2 : 1.5) + side(48, AY(v) + 4, v, C.axis, 12, END); [0, .2, .4, .6, .8].forEach(a => { o += text(AX(a), 250, a, C.axis, 12); }); const q = []; for (let a = 0; a <= .912; a += .004) q.push([AX(a), AY(60 / (1 - a))]); return o + p.label([268, 270], 'share a that stays', C.axis, { size: 12 }) + p.label([128, 24], 'fixed point 60 / (1 \u2212 a)', C.axis, { size: 12 }) + poly(q, C.maroon, 3); },
    draw(s, p) {
      const lo = s.a - s.u, hi = Math.min(s.a + s.u, .995), F = a => Math.min(60 / (1 - a), 720), y1 = AY(F(lo)), y2 = AY(F(hi));
      return rect(AX(lo), y2, AX(Math.min(hi, .96)) - AX(lo), 232 - y2, C.fill, ' fill-opacity=".25"') + rect(54, y2, AX(lo) - 54, y1 - y2, C.orange, ' fill-opacity=".28"') + rect(54, y2, 9, Math.max(2, y1 - y2), C.orange) + p.dot([AX(s.a), AY(F(s.a))], { r: 6.5 });
    },
    read(s) { const a = +s.a.toFixed(2), u = +s.u.toFixed(2), F = v => 60 / (1 - v), hi = a + u; return '$a = ' + num(a, 2) + ' \\pm ' + num(u, 2) + ' \\qquad E_a = ' + num(a / (1 - a), 2) + '$<br>' + (hi > .999 ? 'The fixed point lies above ' + whole(F(a - u)) + ', and there may be none at all.' : 'The fixed point is ' + whole(F(a)) + ', but it can be anything from <b>' + whole(F(a - u)) + ' to ' + whole(F(hi)) + '</b>.'); },
    controls: [{ type: 'range', key: 'a', label: '$a$', min: .1, max: .9, step: .05, fmt: v => txt(v, 2) }, { type: 'range', key: 'u', label: 'Uncertainty', min: 0, max: .1, step: .01, fmt: v => '\u00B1' + txt(v, 2) }],
    anim: { dur: 8000, at(s, t) { s.u = .05; s.a = snap(keys(t, [[0, .2], [.08, .2], [.55, .85], [.7, .85], [.92, .7], [1, .7]]), .01); } },
    tip: 'Keep the uncertainty at 0.05 and move $a$ from 0.2 to 0.85. The gold band stays the same. What happens to the orange one?'
  });

  // Small random number generator (mulberry32) with a seed, so that everybody sees the same fairs
  const rng = a => () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const FAIR = (() => { const r = rng(17), o = []; for (let i = 0; i < 2000; i++) o.push([r(), r(), r(), r()]); return o; })();
  const CLOUD = [-1, 0, 1, 2, 3].map(k => FAIR.map(u => PR.apply(null, u.map((v, i) => { const q = SETS[0][i]; return q[0] + (q[1] - q[0]) * (i === k ? .5 : v); }))));
  const HX = v => 40 + .245 * v;
  add('cloud', {
    aria: 'A histogram of 2,000 simulated profits between about 150 and 1700 pesos. It is a wide hill around 850. The middle 90 percent are darker.',
    view: { w: 500, h: 270 }, max: 640,
    state: { k: -1, n: 2000 },
    base(p) { let o = line([40, 222], [484, 222], C.axis, 1.5); for (let v = 0; v <= 1800; v += 300) o += text(HX(v), 240, v, C.axis, 12); return o + p.label([262, 260], 'profit in pesos', C.axis, { size: 12 }); },
    draw(s, p) {
      const v = CLOUD[Math.round(s.k) + 1].slice(0, Math.round(s.n)), h = Array(36).fill(0), q = v.slice().sort((a, b) => a - b), lo = q[Math.floor(.05 * q.length)], hi = q[Math.min(q.length - 1, Math.floor(.95 * q.length))];
      v.forEach(x => h[clamp(Math.floor(x / 50), 0, 35)]++);
      const top = Math.max(.115, Math.max.apply(null, h) / v.length);
      return h.map((c, i) => rect(HX(50 * i) + .8, 222 - 178 * c / v.length / top, 10.7, 178 * c / v.length / top, 50 * i + 25 > lo && 50 * i + 25 < hi ? C.fill : '#EADFC0')).join('')
        + [lo, hi].map(x => line([HX(x), 222], [HX(x), 34], C.maroon, 2, ' stroke-dasharray="5 4"') + p.label([HX(x), 24], whole(x), C.maroon, { size: 13 })).join('');
    },
    read(s) { const v = CLOUD[Math.round(s.k) + 1].slice(0, Math.round(s.n)), m = v.reduce((a, b) => a + b, 0) / v.length, sd = Math.sqrt(v.reduce((a, b) => a + (b - m) * (b - m), 0) / v.length); return '$\\text{' + v.length + (v.length === 1 ? ' run' : ' runs') + '} \\qquad \\text{mean: } ' + num(m, 0) + ' \\qquad \\text{spread: } ' + num(sd, 0) + '$<br>' + (s.k < 0 ? 'All four inputs are uncertain.' : 'We know the <b>' + NAME[Math.round(s.k)] + '</b> exactly. The other three are uncertain.'); },
    controls: [{ type: 'choice', label: 'Known exactly', options: ['nothing'].concat(NAME).map((n, i) => ({ t: n, from: () => ({ k: i - 1, n: 2000 }), to: { n: 2000 }, ms: 40, on: s => Math.round(s.k) === i - 1 })) }, { type: 'range', key: 'n', label: 'Runs', min: 20, max: 2000, step: 20, fmt: whole }],
    anim: { dur: 6500, at(s, t) { s.k = -1; s.n = Math.max(20, 20 * Math.round(100 * Math.pow(clamp((t - .04) / .82, 0, 1), 1.8))); } },
    tip: 'Try the rent first, and then the cups. For which one is it worth asking more people?'
  });

  /* ---------- 17.4 ---------- */
  const PART = [
    ['Question and answer', 'With 10 minutes of time, join the line if at most 7 people are in front of you.'],
    ['Formulation', '$T = 0.8 + 1.2n$. We assume one cashier and the same time for each person.'],
    ['Solution', '$0.8 + 1.2n \\le 10$ gives $n \\le 7.67$, so 7 people.'],
    ['Validation', 'On two new days, the mean absolute error was only 0.1 minutes.'],
    ['Sensitivity', 'You can count the people, so the time per person is the weak point. With 1.4 minutes and not 1.2, you are late.'],
    ['Limitations', 'Measured at lunch, with one cashier and at most 12 people. Do not use it for other cases.'],
    ['Sources and team', 'Our own measurements on six days. Ana and Ben counted, Carl wrote the code, Dina made the graphs.']];
  const small = [
    () => side(330, 118, 'How long will I wait?', C.ink, 15, START).replace('font-weight="600"', 'font-weight="500"') + rect(330, 136, 180, 44, C.maroon, ' rx="10"') + text(420, 164, 'at most 7 people', '#fff', 17),
    () => [['n', 'people'], ['T', 'minutes'], ['1.2', 'min per person']].map((q, i) => rect(330, 84 + 40 * i, 48, 30, '#F3E7C0', ' rx="7"') + text(354, 104 + 40 * i, q[0], C.maroon, 15) + side(390, 104 + 40 * i, q[1], C.ink, 14, START)).join(''),
    () => text(420, 118, '0.8 + 1.2 n \u2264 10', C.ink, 19) + text(420, 156, 'n \u2264 7.67', C.maroon, 22),
    p => line([330, 196], [512, 196], C.axis, 1.6) + line([330, 196], [330, 70], C.axis, 1.6) + line([330, 189], [508, 84], C.maroon, 3) + [[360, 170], [402, 148], [444, 120], [472, 107]].map(q => p.dot(q, { r: 4.6, c: C.ink })).join('') + [[388, 154], [500, 88]].map(q => p.dot(q, { r: 5.4, c: C.shade })).join(''),
    () => [['people', 120], ['each', 104], ['own order', 20]].map((q, i) => side(392, 101 + 40 * i, q[0], C.ink, 13, END) + rect(462 - q[1] / 2, 82 + 40 * i, q[1], 28, i === 1 ? C.maroon : C.shade)).join('') + line([462, 74], [462, 200], C.ink, 1.8),
    p => p.dot([350, 98], { r: 4, c: C.orange }) + p.dot([350, 132], { r: 4, c: C.orange }) + p.dot([350, 166], { r: 4, c: C.orange }) + ['one cashier', 'only at lunch', 'up to 12 people'].map((q, i) => side(366, 103 + 34 * i, q, C.ink, 15, START)).join(''),
    () => [0, 1, 2, 3].map(i => '<circle cx="' + (352 + 45 * i) + '" cy="112" r="13" fill="' + [C.maroon, C.fill, C.orange, C.shade][i] + '"/><path d="M' + (332 + 45 * i) + ' 162q0 -30 20 -30t20 30z" fill="' + [C.maroon, C.fill, C.orange, C.shade][i] + '"/>').join('')];
  add('report', {
    aria: 'A page with seven headings of a report on the left. The present part is marked, and a small picture on the right shows its content.',
    view: { w: 560, h: 262 }, max: 680,
    state: { k: 7 },
    base: () => rect(22, 16, 276, 230, '#FBF6EC', ' rx="12" stroke="' + C.line + '" stroke-width="1.6"') + rect(316, 50, 212, 162, '#fff', ' rx="12" stroke="' + C.line + '" stroke-width="1.6"'),
    draw(s, p) { const k = Math.round(s.k) - 1; return PART.map((q, i) => (i === k ? rect(30, 23 + 31 * i, 260, 29, C.maroon, ' rx="8"') : '') + side(44, 43 + 31 * i, (i + 1) + '. ' + q[0], i === k ? '#fff' : i < k ? C.ink : '#B9AE9E', 15, START)).join('') + small[k](p); },
    read: s => { const q = PART[Math.round(s.k) - 1]; return '<b>' + q[0] + ':</b> ' + q[1]; },
    controls: [{ type: 'range', key: 'k', label: 'Part', min: 1, max: 7, step: 1, fmt: v => Math.round(v) + ' of 7' }],
    anim: { dur: 12000, at(s, t) { s.k = Math.min(7, 1 + Math.floor(t * 7.2)); } },
    tip: 'Write one sentence like this for each part of your own project. Then you have the skeleton of your report.'
  });

  add('axis', {
    aria: 'Two bars for the incomes 8450 and 8400 pesos. When the vertical axis starts at 0, they look almost the same. When it starts close to 8400, one bar looks many times as long as the other.',
    view: { w: 500, h: 270 }, max: 600,
    state: { z: 8390 },
    base: p => p.label([190, 256], 'no limit', C.ink, { size: 14 }) + p.label([350, 256], '60 seats', C.ink, { size: 14 }),
    draw(s, p) {
      const z = s.z, H = v => 190 * (v - z) / (8460 - z); let o = '';
      for (let i = 0; i <= 4; i++) { const v = z + (8460 - z) * i / 4; o += line([84, 236 - H(v)], [480, 236 - H(v)], i ? C.grid : C.axis, i ? 1.2 : 1.6) + side(76, 240 - H(v), whole(v), C.axis, 12, END); }
      return o + rect(140, 236 - H(8450), 100, H(8450), C.fill) + rect(300, 236 - H(8400), 100, H(8400), C.maroon) + p.label([190, 236 - H(8450)], '8450', C.ink, { size: 14, dy: -14 }) + p.label([350, 236 - H(8400)], '8400', C.maroon, { size: 14, dy: -14 });
    },
    read(s) { const r = (8450 - s.z) / (8400 - s.z); return 'The axis starts at $' + whole(s.z) + '$. The left bar looks $' + num(r, r < 1.1 ? 3 : 1) + '$ times as long.<br>' + (s.z === 0 ? '<b>This is the fair picture:</b> the real difference is less than 1%.' : r > 1.5 ? '<b>Misleading:</b> the real difference is less than 1%.' : 'The real difference is less than 1%.'); },
    controls: [{ type: 'range', key: 'z', label: 'Axis starts at', min: 0, max: 8390, step: 10, fmt: whole }],
    anim: { dur: 6500, at(s, t) { s.z = 10 * Math.round(keys(t, [[0, 0], [.12, 0], [.5, 8000], [.72, 8390], [1, 8390]]) / 10); } },
    tip: 'Move the start slowly back to 0. When do the two bars begin to look equal?'
  });
})();
