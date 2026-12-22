/* Week 16 figures: the modeling cycle (16.1), formulation (16.2), difference equations (16.3), Markov chains (16.4) */
(function () {
  'use strict';
  const { add, C, clamp, keys, snap, num, txt, vec, mat } = MFIG;

  const f1 = v => v.toFixed(1);
  const rect = (x, y, w, h, c, e) => w <= 0 || h <= 0 ? '' : '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(h) + '" fill="' + c + '"' + (e || '') + '/>';
  const line = (a, b, c, w, e) => '<path d="M' + f1(a[0]) + ' ' + f1(a[1]) + 'L' + f1(b[0]) + ' ' + f1(b[1]) + '" stroke="' + c + '" stroke-width="' + w + '" stroke-linecap="round"' + (e || '') + '/>';
  const text = (x, y, s, c, size, e) => '<text x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="middle" font-size="' + size + '" font-weight="600" fill="' + c + '"' + (e || '') + '>' + s + '</text>';
  const poly = (pts, c, w, e) => pts.length < 2 ? '' : '<path d="M' + pts.map(q => f1(q[0]) + ' ' + f1(q[1])).join('L') + '" fill="none" stroke="' + c + '" stroke-width="' + w + '" stroke-linejoin="round" stroke-linecap="round"' + (e || '') + '/>';
  const dots = (pts, c, r) => pts.map(q => '<circle cx="' + f1(q[0]) + '" cy="' + f1(q[1]) + '" r="' + r + '" fill="' + c + '" stroke="#fff" stroke-width="1.2"/>').join('');
  // Curved arrow from a to b with the control point q
  const bend = (a, q, b, c, w, e) => { const L = Math.hypot(b[0] - q[0], b[1] - q[1]), x = (b[0] - q[0]) / L, y = (b[1] - q[1]) / L, h = 7 + w; return '<g' + (e || '') + '><path d="M' + a.map(f1).join(' ') + 'Q' + q.map(f1).join(' ') + ' ' + f1(b[0] - x * h * .7) + ' ' + f1(b[1] - y * h * .7) + '" fill="none" stroke="' + c + '" stroke-width="' + w + '"/><path d="M' + b.map(f1).join(' ') + 'L' + f1(b[0] - x * h - y * h * .55) + ' ' + f1(b[1] - y * h + x * h * .55) + 'L' + f1(b[0] - x * h + y * h * .55) + ' ' + f1(b[1] - y * h - x * h * .55) + 'Z" fill="' + c + '"/></g>'; };
  const whole = v => String(Math.round(v));
  const thousands = v => Math.round(v).toLocaleString('en-US');

  /* ---------- 16.1 ---------- */
  const BOX = [['Formulation', 'make the model', 28, 26], ['Solution', 'compute', 352, 26], ['Validation', 'compare with reality', 352, 186], ['Interpretation', 'answer the question', 28, 186]];
  const TOUR = [
    [0, 'Assume the same time for each person: $T = 1.2n$.'],
    [1, 'With 5 people in front of you: $T = 1.2 \\cdot 5 = 6$ minutes.'],
    [2, 'The errors are 0.9, 0.7, 0.9 and 0.7 minutes. All are positive, so something is missing. <b>Go back!</b>'],
    [0, 'Your own order takes time, too: $T = 0.8 + 1.2n$.'],
    [1, 'With 5 people in front of you: $T = 0.8 + 6 = 6.8$ minutes.'],
    [2, 'On two new days, the errors are only 0.1 and $-0.1$ minutes. <b>Good enough.</b>'],
    [3, 'With 10 minutes of time: join the line if at most 7 people are in front of you.']];
  add('cycle', {
    aria: 'Four boxes in a circle: formulation, solution, validation and interpretation. Arrows lead from one to the next. An extra arrow goes from validation back to formulation.',
    view: { w: 560, h: 274 }, max: 680,
    state: { k: 7 },
    base: () => '',
    draw(s, p) {
      const k = Math.round(s.k) - 1, on = TOUR[k][0], hot = i => k > 0 && i === (TOUR[k - 1][0] === 2 && on === 0 ? 3 : TOUR[k - 1][0]);
      const ar = (i, a, q, b) => bend(a, q, b, hot(i) ? C.orange : '#CDBFA9', hot(i) ? 4.5 : 3);
      return ar(0, [212, 52], [280, 34], [346, 52]) + ar(1, [442, 92], [458, 138], [442, 182]) + ar(2, [346, 220], [280, 240], [214, 220]) + ar(3, [350, 188], [268, 158], [214, 88])
        + BOX.map((b, i) => rect(b[2], b[3], 180, 62, i === on ? C.maroon : '#FBF6EC', ' rx="14" stroke="' + (i === on ? C.maroon : C.line) + '" stroke-width="1.6"') + text(b[2] + 90, b[3] + 28, b[0], i === on ? '#fff' : C.maroon, 18) + text(b[2] + 90, b[3] + 48, b[1], i === on ? '#F3E7C0' : C.axis, 12.5)).join('')
        + p.label([324, 128], 'not good enough', C.axis, { size: 12.5 }) + p.label([90, 137], 'Round ' + (k < 3 ? 1 : 2), C.gold, { size: 19 });
    },
    read: s => { const q = TOUR[Math.round(s.k) - 1]; return '<b>' + BOX[q[0]][0] + ':</b> ' + q[1]; },
    controls: [{ type: 'range', key: 'k', label: 'Step', min: 1, max: 7, step: 1, fmt: v => Math.round(v) + ' of 7' }],
    anim: { dur: 11000, at(s, t) { s.k = Math.min(7, 1 + Math.floor(t * 7.2)); } },
    tip: 'Stop at step 3. What would you change in the model?'
  });

  const QN = [[2, 3.3], [5, 6.7], [8, 10.5], [10, 12.7]], NEW = [[4, 5.7], [12, 15.1]];
  add('queue', {
    aria: 'Four measured waiting times against the number of people in the line, and a straight line for the model. Short vertical bars show the errors.',
    view: { x: [-1, 13.6], y: [-2, 17], w: 500, sy: .52 }, max: 640,
    state: { a: .8, b: 1.2, d: 0 },
    base: p => p.grid({ x: 2, y: 5 }) + p.label([11, 0], 'people in front of you', C.axis, { size: 12, dy: 31 }) + p.label([1.4, 16.2], 'minutes', C.axis, { size: 12 }),
    draw(s, p) {
      const L = n => s.a + s.b * n, all = QN.concat(s.d ? NEW : []);
      return p.line([0, L(0)], [13.4, L(13.4)], C.maroon) + all.map(q => p.line(q, [q[0], L(q[0])], C.orange, { w: 5, o: .75 })).join('') + QN.map(q => p.dot(q, { r: 5.5 })).join('') + (s.d ? NEW.map(q => p.dot(q, { r: 5.5, c: C.shade })).join('') : '');
    },
    read(s) {
      const e = (s.d ? QN.concat(NEW) : QN).map(q => q[1] - s.a - s.b * q[0]), m = e.reduce((v, q) => v + Math.abs(q), 0) / e.length, lo = Math.min.apply(null, e), hi = Math.max.apply(null, e);
      return '$T = ' + num(s.a, 1) + ' + ' + num(s.b, 2) + 'n \\qquad \\text{mean absolute error: } ' + num(m, 2) + '$<br>' + (lo > .02 ? 'All errors are positive. The model is too low everywhere.' : hi < -.02 ? 'All errors are negative. The model is too high everywhere.' : 'The errors have different signs.');
    },
    controls: [{ type: 'range', key: 'a', label: 'Fixed time', min: 0, max: 3, step: .1, fmt: v => txt(v, 1) }, { type: 'range', key: 'b', label: 'Time per person', min: .5, max: 2, step: .05, fmt: v => txt(v, 2) }, { type: 'choice', label: 'Data', options: [['four days', 0], ['with two new days', 1]].map(q => ({ t: q[0], from: () => ({ d: q[1] }), to: s => ({ a: s.a }), ms: 40, on: s => s.d === q[1] })) }],
    anim: { dur: 6500, at(s, t) { s.d = 0; s.b = snap(keys(t, [[0, .6], [.1, .6], [.45, 1.2], [1, 1.2]]), .05); s.a = snap(keys(t, [[0, 0], [.6, 0], [.92, .8], [1, .8]]), .1); } },
    tip: 'Set the fixed time to 0. How small can you make the error with the other slider?'
  });

  /* ---------- 16.2 ---------- */
  const px = v => 64 + 1.6 * v, py = v => 232 - .0225 * v;
  add('ticket', {
    aria: 'The income against the ticket price, a parabola that opens downward with its top at 130 pesos. A gray area on the left marks the prices for which too many people would come.',
    view: { w: 500, h: 284 }, max: 640,
    state: { p: 140, c: 60 },
    base(p) { let o = ''; for (let v = 0; v <= 8000; v += 2000) o += line([64, py(v)], [480, py(v)], C.grid, 1.2) + text(36, py(v) + 4, thousands(v), C.axis, 12); for (let v = 0; v <= 250; v += 50) o += text(px(v), 250, v, C.axis, 12); return o + p.label([272, 270], 'ticket price in pesos', C.axis, { size: 12 }); },
    draw(s, p) {
      const g = clamp(2 * (130 - s.c), 0, 260), r = v => v * (130 - .5 * v), pts = []; for (let v = 0; v <= 260; v += 4) pts.push([px(v), py(r(v))]);
      const best = Math.max(130, g), ok = 130 - .5 * s.p <= s.c + 1e-9;
      return rect(64, 22, px(g) - 64, 210, C.axis, ' fill-opacity=".16"') + line([64, 232], [480, 232], C.axis, 1.5) + poly(pts, C.maroon, 3) + (g > 56 ? p.label([(64 + px(g)) / 2, 34], 'too many guests', C.axis, { size: 13 }) : '')
        + line([px(best), 232], [px(best), py(r(best))], C.gold, 2, ' stroke-dasharray="5 4"') + p.label([px(best), py(r(best))], 'best', C.gold, { size: 13, dy: -17 }) + line([px(s.p), 232], [px(s.p), py(r(s.p))], ok ? C.orange : C.axis, 3) + p.dot([px(s.p), py(r(s.p))], { r: 7, c: ok ? C.orange : '#CDBFA9' });
    },
    read(s) { const g = 130 - .5 * s.p, best = Math.max(130, 2 * (130 - s.c)); return '$\\text{guests: } ' + num(g, 1) + ' \\qquad \\text{income: } ' + num(s.p * g, 0) + ' \\text{ pesos}$<br>' + (g > s.c + 1e-9 ? 'Not allowed: there are only ' + s.c + ' seats.' : Math.abs(s.p - best) < 1 ? '<b>This is the best price</b> for ' + s.c + ' seats.' : 'Allowed, but there is a better price.'); },
    controls: [{ type: 'range', key: 'p', label: 'Price', min: 0, max: 260, step: 10, fmt: whole }, { type: 'range', key: 'c', label: 'Seats', min: 30, max: 100, step: 5, fmt: whole }],
    anim: { dur: 7500, at(s, t) { s.p = snap(keys(t, [[0, 20], [.08, 20], [.42, 130], [.72, 130], [.9, 140], [1, 140]]), 10); s.c = snap(keys(t, [[0, 100], [.5, 100], [.68, 60], [1, 60]]), 5); } },
    tip: 'How many seats do you need so that the constraint does not matter any more?'
  });

  const FEAS = []; for (let x = 0; x <= 6; x++) for (let y = 0; y <= 5; y++) if (x + 2 * y <= 10 && 3 * x + 2 * y <= 18) FEAS.push([x, y]);
  add('bakery', {
    aria: 'A plane with trays of cookies on the horizontal axis and trays of brownies on the vertical axis. Two lines, one for the oven and one for the flour, cut off a shaded area of allowed choices. A dashed line joins the points with the same profit.',
    view: { x: [-.7, 8.6], y: [-.9, 6.6], w: 480, sy: .82 }, max: 600,
    state: { q: [4, 3] },
    base: p => p.grid() + p.poly([[0, 0], [6, 0], [4, 3], [0, 5]], C.fill, { f: .2 }) + p.eq(1, 2, 10, C.maroon, { w: 2.6 }) + p.eq(3, 2, 18, C.orange, { w: 2.6 }) + FEAS.map(q => p.dot(q, { r: 3, c: '#fff' })).join('') + p.label([7.4, 1.95], 'oven', C.maroon, { size: 15 }) + p.label([1.75, 6.2], 'flour', C.orange, { size: 15, dx: 34 }) + p.label([7.5, 0], 'cookies', C.axis, { size: 12, dy: 31 }) + p.label([0, 6.2], 'brownies', C.axis, { size: 12, dx: 34, dy: -4 }),
    draw(s, p) { const x = Math.round(s.q[0]), y = Math.round(s.q[1]), ok = x + 2 * y <= 10 && 3 * x + 2 * y <= 18; return (x + y ? p.eq(120, 200, 120 * x + 200 * y, C.ink, { w: 1.8, dash: '6 5' }) : '') + p.dot([x, y], { r: 8, c: ok ? C.fill : '#CDBFA9' }); },
    read(s) {
      const x = Math.round(s.q[0]), y = Math.round(s.q[1]), o = x + 2 * y, f = 3 * x + 2 * y, ok = o <= 10 && f <= 18;
      return '$(' + x + ', ' + y + ') \\qquad \\text{oven: } ' + o + ' \\text{ of } 10 \\qquad \\text{flour: } ' + f + ' \\text{ of } 18$<br>' + (ok ? 'Profit: <b>' + (120 * x + 200 * y) + ' pesos</b>' + (x === 4 && y === 3 ? '. This is the best choice.' : '') : 'Not feasible: ' + (o > 10 ? 'not enough oven time' : '') + (o > 10 && f > 18 ? ' and ' : '') + (f > 18 ? 'not enough flour' : '') + '.');
    },
    controls: [0, 1].map(i => ({ type: 'choice', label: ['Cookies', 'Brownies'][i], options: [-1, 1].map(d => ({ t: d < 0 ? 'one less' : 'one more', from: () => ({}), to: s => ({ q: s.q.map((v, j) => j === i ? clamp(Math.round(v) + d, 0, i ? 6 : 8) : Math.round(v)) }), ms: 160 })) })),
    handles: [{ label: 'Your choice', step: 1, at: s => s.q, set(s, x, y) { s.q = [clamp(Math.round(x), 0, 8), clamp(Math.round(y), 0, 6)]; }, text: s => Math.round(s.q[0]) + ' trays of cookies and ' + Math.round(s.q[1]) + ' trays of brownies' }],
    anim: { dur: 8000, at(s, t) { const R = [[1, 1], [3, 1], [6, 0], [6, 2], [3, 3], [0, 5], [2, 4], [4, 3]]; s.q = R[Math.min(7, Math.floor(t * 8.6))].slice(); } },
    tip: 'All points on the dashed line bring the same profit. Try to push this line up, but stay in the shaded area.'
  });

  /* ---------- 16.3 ---------- */
  const SX = n => 58 + 20.5 * n, SY = v => 214 - .42 * v;
  add('steps', {
    aria: 'The values of a difference equation for the steps 0 to 20, joined by thin lines, and a dashed horizontal line at the fixed point.',
    view: { w: 500, h: 292 }, max: 640,
    state: { a: .7, b: 60, x: 50 },
    base(p) { let o = ''; for (let v = -100; v <= 400; v += 100) o += line([54, SY(v)], [482, SY(v)], v ? C.grid : C.axis, v ? 1.2 : 1.5) + text(32, SY(v) + 4, txt(v), C.axis, 12); for (let n = 0; n <= 20; n += 5) o += text(SX(n), 274, n, C.axis, 12); return o + p.label([210, 270], 'step n', C.axis, { size: 12 }); },
    draw(s, p) {
      const q = [s.x], F = Math.abs(1 - s.a) < 1e-9 ? null : s.b / (1 - s.a); for (let n = 0; n < 20; n++) q.push(s.a * q[n] + s.b);
      const inside = v => v >= -115 && v <= 470, pts = []; for (let n = 0; n <= 20 && inside(q[n]); n++) pts.push([SX(n), SY(q[n])]);
      return (F !== null && inside(F) ? line([54, SY(F)], [482, SY(F)], C.orange, 2, ' stroke-dasharray="6 5"') + p.label([440, SY(F)], 'fixed point', C.orange, { size: 13, dy: F > 420 ? 16 : -14 }) : '') + poly(pts, C.maroon, 1.6, ' opacity=".6"') + pts.map(v => p.dot(v, { r: 5 })).join('');
    },
    read(s) {
      const a = +s.a.toFixed(2), b = Math.round(s.b), F = a === 1 ? null : b / (1 - a), here = F !== null && Math.abs(F - s.x) < .01;
      return '$x_{n+1} = ' + num(a, 2) + '\\,x_n + ' + b + (F === null ? '' : ' \\qquad \\text{fixed point: } ' + num(F, 1)) + '$<br>' + (a === 1 ? (b ? 'Adds ' + b + ' in every step. There is no fixed point.' : 'Nothing changes.') : here ? 'The start is the fixed point, so nothing changes.' : Math.abs(a) < 1 ? (a < 0 ? 'Settles, with jumps from side to side.' : a === 0 ? 'Settles after one step.' : 'Settles from one side.') : a > 1 ? 'Runs away from the fixed point.' : a === -1 ? 'Jumps between two values forever.' : 'Jumps from side to side, and the jumps grow.');
    },
    controls: [{ type: 'range', key: 'a', label: '$a$', min: -1.1, max: 1.1, step: .1, fmt: v => txt(v, 1) }, { type: 'range', key: 'b', label: '$b$', min: 0, max: 200, step: 10, fmt: whole }, { type: 'range', key: 'x', label: 'Start $x_0$', min: 0, max: 400, step: 10, fmt: whole }],
    anim: { dur: 8000, at(s, t) { s.b = 60; s.a = .7; s.x = snap(keys(t, [[0, 0], [.05, 0], [.6, 400], [.7, 400], [.95, 50], [1, 50]]), 10); } },
    tip: 'Keep $a = 0.7$ and move the start. Does the fixed point change? Then try $a = -0.7$.'
  });

  const DX = n => 58 + 20.5 * n, DY = v => 232 - .2 * v;
  add('spread', {
    aria: 'The number of students who know a video, day by day. One curve grows faster at first and then flattens at 800. The other one, without a limit, leaves the picture.',
    view: { w: 500, h: 284 }, max: 640,
    state: { r: .6, n: 20 },
    base(p) { let o = ''; for (let v = 0; v <= 1000; v += 200) o += line([54, DY(v)], [482, DY(v)], v ? C.grid : C.axis, v ? 1.2 : 1.5) + text(32, DY(v) + 4, v, C.axis, 12); for (let n = 0; n <= 20; n += 5) o += text(DX(n), 250, n, C.axis, 12); return o + p.label([210, 270], 'day', C.axis, { size: 12 }) + line([54, DY(800)], [482, DY(800)], C.orange, 2, ' stroke-dasharray="6 5"') + p.label([106, DY(800)], 'all 800 students', C.orange, { size: 13, dy: -14 }); },
    draw(s, p) {
      const n = Math.round(s.n), a = [10], b = [10]; for (let i = 0; i < n; i++) { a.push(a[i] + s.r * a[i] * (1 - a[i] / 800)); b.push(b[i] * (1 + s.r)); }
      const free = []; for (let i = 0; i <= n && b[i] < 1080; i++) free.push([DX(i), DY(b[i])]);
      const lim = a.map((v, i) => [DX(i), DY(v)]);
      return poly(free, C.fill, 2.2, ' stroke-dasharray="6 5"') + dots(free, C.fill, 4) + poly(lim, C.maroon, 2.4) + dots(lim, C.maroon, 4.6);
    },
    read(s) { const n = Math.round(s.n); let a = 10, b = 10, top = 10; for (let i = 0; i < n; i++) { a += s.r * a * (1 - a / 800); b *= 1 + s.r; top = Math.max(top, a); } return 'After ' + n + (n === 1 ? ' day:' : ' days:') + '<br>$\\text{with the limit: } ' + num(a, 0) + ' \\qquad \\text{without: } ' + '\\text{' + (b < 1e6 ? thousands(b) : 'more than a million') + '}' + '$' + (top > 801 ? '<br><b>Impossible:</b> the model passes 800 students.' : ''); },
    controls: [{ type: 'range', key: 'r', label: 'Growth rate $r$', min: .1, max: 2.8, step: .1, fmt: v => txt(v, 1) }, { type: 'range', key: 'n', label: 'Days', min: 0, max: 20, step: 1, fmt: whole }],
    anim: { dur: 6500, at(s, t) { s.r = .6; s.n = Math.round(20 * clamp((t - .05) / .85, 0, 1)); } },
    tip: 'Hide the end: set the days to 4. Can you tell the two models apart? Then try $r = 2.2$.'
  });

  /* ---------- 16.4 ---------- */
  const WX = n => 292 + 21 * n, WY = v => 222 - 190 * v;
  add('weather', {
    aria: 'On the left, two circles for sunny and rainy with arrows for the four transition probabilities. On the right, the probability of a sunny day for 12 days, once for a sunny start and once for a rainy start. Both lines meet at the steady state.',
    view: { w: 560, h: 270 }, max: 680,
    state: { a: .8, c: .4, n: 12 },
    base(p) { let o = ''; [0, .5, 1].forEach(v => { o += line([286, WY(v)], [548, WY(v)], v ? C.grid : C.axis, v ? 1.2 : 1.5) + text(268, WY(v) + 4, v, C.axis, 12); }); for (let n = 0; n <= 12; n += 3) o += text(WX(n), 240, n, C.axis, 12); return o + p.label([418, 256], 'day', C.axis, { size: 12 }) + p.label([418, 14], 'P(sunny)', C.axis, { size: 12 }); },
    draw(s, p) {
      const F = s.c / (1 - s.a + s.c), w = v => 1.2 + 5 * v, run = q => { const r = [[WX(0), WY(q)]]; for (let i = 1; i <= Math.round(s.n); i++) { q = s.a * q + s.c * (1 - q); r.push([WX(i), WY(q)]); } return r; }, u = run(1), v = run(0);
      return bend([86, 100], [66, 135], [86, 172], C.orange, w(1 - s.a)) + bend([124, 172], [144, 135], [124, 100], C.maroon, w(s.c))
        + '<path d="M86 41C66 4 144 4 124 41" fill="none" stroke="' + C.maroon + '" stroke-width="' + f1(w(s.a)) + '"/><path d="M86 231C66 270 144 270 124 231" fill="none" stroke="' + C.orange + '" stroke-width="' + f1(w(1 - s.c)) + '"/>'
        + '<circle cx="105" cy="68" r="33" fill="' + C.fill + '"/><circle cx="105" cy="204" r="33" fill="' + C.axis + '"/>' + text(105, 73, 'sunny', C.ink, 15) + text(105, 209, 'rainy', '#fff', 15)
        + p.label([172, 26], txt(s.a, 2), C.maroon, { size: 14 }) + p.label([48, 134], txt(1 - s.a, 2), C.orange, { size: 14 }) + p.label([168, 134], txt(s.c, 2), C.maroon, { size: 14 }) + p.label([172, 246], txt(1 - s.c, 2), C.orange, { size: 14 })
        + line([286, WY(F)], [548, WY(F)], C.ink, 1.6, ' stroke-dasharray="6 5"') + poly(u, C.fill, 2.6) + dots(u, C.fill, 5) + poly(v, C.axis, 2.6) + dots(v, C.axis, 5);
    },
    read(s) { const F = s.c / (1 - s.a + s.c); let u = 1, v = 0; for (let i = 0; i < Math.round(s.n); i++) { u = s.a * u + s.c * (1 - u); v = s.a * v + s.c * (1 - v); } return '$M = ' + mat([[s.a, s.c], [1 - s.a, 1 - s.c]], 2) + ' \\qquad \\text{steady state: } ' + vec([F, 1 - F], 3) + '$<br>After ' + Math.round(s.n) + ' days, $P(\\text{sunny})$ is ' + num(u, 3) + ' (sunny start) or ' + num(v, 3) + ' (rainy start).'; },
    controls: [{ type: 'range', key: 'a', label: 'Sunny stays sunny', min: .05, max: .95, step: .05, fmt: v => txt(v, 2) }, { type: 'range', key: 'c', label: 'Rainy turns sunny', min: .05, max: .95, step: .05, fmt: v => txt(v, 2) }, { type: 'range', key: 'n', label: 'Days', min: 0, max: 12, step: 1, fmt: whole }],
    anim: { dur: 7000, at(s, t) { s.a = .8; s.c = .4; s.n = Math.round(12 * clamp((t - .08) / .8, 0, 1)); } },
    tip: 'Make both states sticky: 0.95 and 0.05. How long does the chain remember its start now?'
  });

  // Small random number generator (mulberry32) with a seed, so that everybody sees the same cats
  const rng = a => () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const CM = [[.7, .2, .1], [.6, .2, .2], [.1, .2, .7]];   // one list per present state: sleep, eat, play
  const CATS = [1602, 1608, 1612].map(q => { const r = rng(q), a = []; let s = 0; for (let i = 0; i < 240; i++) { a.push(s); const u = r(); s = u < CM[s][0] ? 0 : u < CM[s][0] + CM[s][1] ? 1 : 2; } return a; });
  const CC = [C.maroon, C.fill, C.shade], CN = ['sleep', 'eat', 'play'], ST = [.5, .2, .3];
  add('cat', {
    aria: 'Ten rows of 24 small squares, one square for each hour. The color shows if the cat sleeps, eats or plays. Three bars on the right show the share of the hours, with dashed lines at 0.5, 0.2 and 0.3.',
    view: { w: 560, h: 250 }, max: 680,
    state: { n: 240, r: 0 },
    base(p) { let o = ''; for (let i = 0; i < 240; i++) o += rect(24 + 13.6 * (i % 24), 30 + 18 * Math.floor(i / 24), 12, 15, '#F8F2E7', ' rx="2.5"'); return o + text(187, 20, '24 hours in each row', C.axis, 12) + line([392, 208], [544, 208], C.axis, 1.5) + [0, 1, 2].map(k => text(420 + 48 * k, 226, CN[k], C.ink, 14)).join(''); },
    draw(s, p) {
      const n = Math.round(s.n), a = CATS[s.r].slice(0, n), c = [0, 0, 0]; let o = '';
      a.forEach((k, i) => { c[k]++; o += rect(24 + 13.6 * (i % 24), 30 + 18 * Math.floor(i / 24), 12, 15, CC[k], ' rx="2.5"'); });
      return o + c.map((v, k) => rect(401 + 48 * k, 208 - 172 * v / n, 38, 172 * v / n, CC[k], ' rx="3"') + line([398 + 48 * k, 208 - 172 * ST[k]], [442 + 48 * k, 208 - 172 * ST[k]], C.ink, 2.2, ' stroke-dasharray="5 4"')).join('');
    },
    read(s) { const n = Math.round(s.n), c = [0, 0, 0]; CATS[s.r].slice(0, n).forEach(k => c[k]++); return 'After ' + n + (n === 1 ? ' hour:' : ' hours:') + ' $' + c.map((v, k) => '\\text{' + CN[k] + ' } ' + num(v / n, 2)).join(' \\qquad ') + '$<br>Steady state: $' + ST.map((v, k) => '\\text{' + CN[k] + ' } ' + v).join(' \\qquad ') + '$'; },
    controls: [{ type: 'range', key: 'n', label: 'Hours', min: 1, max: 240, step: 1, fmt: whole }, { type: 'choice', label: 'Cat', options: [0, 1, 2].map(r => ({ t: String(r + 1), from: () => ({ r, n: 1 }), to: { n: 240 }, ms: 2600, on: s => s.r === r })) }],
    anim: { dur: 7500, at(s, t) { s.r = 0; s.n = Math.round(1 + 239 * clamp((t - .04) / .88, 0, 1)); } },
    tip: 'Compare the three cats after one day (24 hours) and after ten days.'
  });
})();
