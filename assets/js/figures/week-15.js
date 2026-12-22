/* Week 15 figures: numerical derivatives (15.1), trapezoidal rule (15.2), Simpson's rule (15.3), Monte Carlo (15.4) */
(function () {
  'use strict';
  const { add, C, clamp, lerp, keys, snap, num, txt } = MFIG;

  const f1 = v => v.toFixed(1);
  const rect = (x, y, w, h, c, e) => w <= 0 || h <= 0 ? '' : '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(h) + '" fill="' + c + '"' + (e || '') + '/>';
  const line = (a, b, c, w, e) => '<path d="M' + f1(a[0]) + ' ' + f1(a[1]) + 'L' + f1(b[0]) + ' ' + f1(b[1]) + '" stroke="' + c + '" stroke-width="' + w + '" stroke-linecap="round"' + (e || '') + '/>';
  const text = (x, y, s, c, size, e) => '<text x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="middle" font-size="' + size + '" font-weight="600" fill="' + c + '"' + (e || '') + '>' + s + '</text>';
  const poly = (pts, c, w, e) => pts.length < 2 ? '' : '<path d="M' + pts.map(q => f1(q[0]) + ' ' + f1(q[1])).join('L') + '" fill="none" stroke="' + c + '" stroke-width="' + w + '" stroke-linejoin="round" stroke-linecap="round"' + (e || '') + '/>';
  const dots = (pts, c, r) => pts.map(q => '<circle cx="' + f1(q[0]) + '" cy="' + f1(q[1]) + '" r="' + r + '" fill="' + c + '" stroke="#fff" stroke-width="1.2"/>').join('');
  const whole = v => String(Math.round(v));
  const pow = k => '10<tspan font-size="75%" dy="-5">' + (k < 0 ? '\u2212' : '') + Math.abs(k) + '</tspan>';
  const sci = v => { if (v === 0) return '0'; if (v >= .001 && v < 1e4) return num(v, 4); const q = v.toExponential(1).split('e'); return q[0] + ' \\times 10^{' + +q[1] + '}'; };
  const marks = (p, vs) => vs.map(v => p.label([v, 0], txt(v), C.axis, { size: 12, dy: 16 })).join('');
  const thousands = v => Math.round(v).toLocaleString('en-US');
  const tex = v => thousands(v).replace(/,/g, '{,}');

  /* ---------- 15.1 ---------- */
  const cube = x => x * x * x / 4 + .5, X0 = 1.6, SL = 3 * X0 * X0 / 4;
  const ENDS = { forward: h => [X0, X0 + h], backward: h => [X0 - h, X0], central: h => [X0 - h, X0 + h] };
  add('diffs', {
    aria: 'A curve with its tangent line at one point. A second line goes through two points of the curve: the point and its right neighbor, the point and its left neighbor, or both neighbors. When the step becomes smaller, this line comes closer to the tangent line.',
    view: { x: [-.2, 3.2], y: [-1.4, 7.4], w: 480, sy: .32 }, max: 620,
    state: { h: .8, m: 'central' },
    base: p => p.grid({ ticks: false }) + marks(p, [1, 2, 3]) + p.curve(cube, 0, 3.1, C.maroon) + p.line([X0 - 1.35, cube(X0) - 1.35 * SL], [X0 + 1.5, cube(X0) + 1.5 * SL], C.ink, { w: 2 }),
    draw(s, p) {
      const [a, b] = ENDS[s.m](s.h), k = (cube(b) - cube(a)) / (b - a), L = x => cube(a) + k * (x - a);
      return p.line([a - .45, L(a - .45)], [b + .45, L(b + .45)], C.orange, { w: 2.6 }) + p.dash([a, 0], [a, cube(a)]) + p.dash([b, 0], [b, cube(b)]) + p.dot([X0, cube(X0)], { r: 4.5, c: C.maroon }) + p.dot([a, cube(a)], { r: 6 }) + p.dot([b, cube(b)], { r: 6 }) + p.label([X0, 0], 'x', C.ink, { size: 15, dy: 30 });
    },
    read(s) { const [a, b] = ENDS[s.m](s.h), k = (cube(b) - cube(a)) / (b - a); return '$\\text{slope of the orange line: } ' + num(k, 4) + ' \\qquad \\text{true slope: } ' + num(SL, 4) + '$<br>Error: $' + num(Math.abs(k - SL), 4) + '$'; },
    controls: [{ type: 'range', key: 'h', label: 'Step $h$', min: .05, max: 1.2, step: .05, fmt: v => txt(v, 2) }, { type: 'choice', label: 'Difference', options: Object.keys(ENDS).map(m => ({ t: m, from: () => ({ m }), to: s => ({ h: s.h }), ms: 40, on: s => s.m === m })) }],
    anim: { dur: 9000, at(s, t) { s.m = t < .33 ? 'forward' : t < .66 ? 'backward' : 'central'; const q = t < .33 ? t / .33 : t < .66 ? (t - .33) / .33 : (t - .66) / .34; s.h = snap(keys(q, [[0, 1.2], [.15, 1.2], [.75, .4], [.85, .4], [1, .8]]), .05); } },
    tip: 'Choose a step and compare all three. Then make the step half as large. Which error becomes four times smaller?'
  });

  const VAL = (() => { const r = [[], []], e = Math.E; for (let i = 2; i <= 30; i++) { const h = Math.pow(10, -i / 2); r[0].push([i / 2, Math.abs((Math.exp(1 + h) - Math.exp(1)) / h - e)]); r[1].push([i / 2, Math.abs((Math.exp(1 + h) - Math.exp(1 - h)) / (2 * h) - e)]); } return r; })();
  const vx = k => 470 - 27 * (k - 1), vy = v => 30 - 17 * Math.log10(Math.max(v, 1e-12));
  add('valley', {
    aria: 'The error of the forward and the central difference against the step, both on scales of powers of ten. Both curves have the shape of a valley. The errors fall when the step becomes smaller, and then they rise again.',
    view: { w: 500, h: 292 }, max: 640,
    state: { k: 5 },
    base(p) {
      let o = '';
      for (let k = 0; k >= -12; k -= 2) o += line([64, 30 - 17 * k], [482, 30 - 17 * k], C.grid, 1.2) + text(36, 35 - 17 * k, pow(k), C.axis, 12);
      for (let k = 1; k <= 15; k += 2) o += text(vx(k), 254, pow(-k), C.axis, 12);
      o += line([64, 234], [482, 234], C.axis, 1.5) + p.label([272, 276], 'step h', C.axis, { size: 12 });
      return o + [[0, C.fill], [1, C.maroon]].map(q => poly(VAL[q[0]].map(v => [vx(v[0]), vy(v[1])]), q[1], 2.6) + dots(VAL[q[0]].map(v => [vx(v[0]), vy(v[1])]), q[1], 3.4)).join('') + p.label([366, 58], 'forward', C.gold, { size: 14 }) + p.label([426, 182], 'central', C.maroon, { size: 14, dx: 14 }) + p.label([142, 206], 'round-off', C.axis, { size: 13 }) + p.label([438, 222], 'truncation', C.axis, { size: 13 });
    },
    draw(s, p) { const i = Math.round(2 * s.k) - 2, x = vx(s.k); return line([x, 22], [x, 234], C.orange, 1.8, ' stroke-dasharray="5 4"') + p.dot([x, vy(VAL[0][i][1])], { r: 6.5 }) + p.dot([x, vy(VAL[1][i][1])], { r: 6.5, c: C.maroon }); },
    read(s) { const k = Math.round(s.k), i = 2 * k - 2; return '$h = 10^{-' + k + '}$<br>$\\text{forward error: } ' + sci(VAL[0][i][1]) + ' \\qquad \\text{central error: } ' + sci(VAL[1][i][1]) + '$'; },
    controls: [{ type: 'range', key: 'k', label: 'Step $h$', min: 1, max: 15, step: 1, fmt: v => '1e-' + Math.round(v) }],
    anim: { dur: 7500, at(s, t) { s.k = Math.round(keys(t, [[0, 1], [.1, 1], [.72, 15], [.84, 15], [.96, 5], [1, 5]])); } },
    tip: 'Find the best step for the forward difference. Then find a good one for the central difference.'
  });

  /* ---------- 15.2 ---------- */
  const AREA = { a: [x => x * x, 8 / 3, 'x^2'], b: [x => 4 * Math.exp(-x * x), 4 * .8820813907624217, '4e^{-x^2}'], c: [x => 2 + 1.6 * Math.sin(3 * x), 4 + 1.6 * (1 - Math.cos(6)) / 3, '2 + 1.6\\sin(3x)'] };
  const RULE = ['left', 'midpoint', 'trapezoidal'];
  const strips = (f, n, r) => { const d = 2 / n; let v = 0; const q = []; for (let i = 0; i < n; i++) { const a = i * d, b = a + d, u = r === 'left' ? f(a) : r === 'midpoint' ? f(a + d / 2) : f(a), w = r === 'trapezoidal' ? f(b) : u; v += d * (u + w) / 2; q.push([[a, 0], [a, u], [b, w], [b, 0]]); } return [v, q]; };
  add('trapezoids', {
    aria: 'A curve above the interval from 0 to 2. The area below it is cut into strips. The strips have a flat top for the left and the midpoint rule, and a straight sloping top for the trapezoidal rule.',
    view: { x: [-.15, 2.15], y: [-.55, 4.4], w: 480, sy: .3 }, max: 620,
    state: { n: 4, r: 'trapezoidal', f: 'a' },
    base: p => p.grid({ ticks: false }) + marks(p, [1, 2]),
    draw(s, p) { const n = Math.round(s.n), f = AREA[s.f][0], [, q] = strips(f, n, s.r); return q.map(v => p.poly(v, C.orange, { f: .26 })).join('') + p.curve(f, 0, 2, C.maroon) + (n < 13 ? q.map((v, i) => s.r === 'midpoint' ? p.dot([(v[0][0] + v[3][0]) / 2, v[1][1]], { r: 4 }) : p.dot(v[1], { r: 4 }) + (s.r === 'trapezoidal' && i === n - 1 ? p.dot(v[2], { r: 4 }) : '')).join('') : ''); },
    read(s) { const n = Math.round(s.n), [v] = strips(AREA[s.f][0], n, s.r), e = v - AREA[s.f][1]; return '$\\text{' + s.r + ' sum: } ' + num(v, 4) + ' \\qquad \\text{exact: } ' + num(AREA[s.f][1], 4) + '$<br>Error: $' + (e > 0 ? '+' : '') + num(e, 5) + '$'; },
    controls: [{ type: 'range', key: 'n', label: 'Strips $n$', min: 1, max: 20, step: 1, fmt: whole }, { type: 'choice', label: 'Rule', options: RULE.map(r => ({ t: r, from: () => ({ r }), to: s => ({ n: s.n }), ms: 40, on: s => s.r === r })) }, { type: 'choice', label: '$f(x)$', options: Object.keys(AREA).map(f => ({ t: '$' + AREA[f][2] + '$', from: () => ({ f }), to: s => ({ n: s.n }), ms: 40, on: s => s.f === f })) }],
    anim: { dur: 9000, at(s, t) { s.f = 'a'; s.r = t < .3 ? 'left' : t < .6 ? 'midpoint' : 'trapezoidal'; const q = t < .3 ? t / .3 : t < .6 ? (t - .3) / .3 : (t - .6) / .4; s.n = Math.round(keys(q, [[0, 1], [.1, 1], [.7, 10], [.8, 10], [.96, 4], [1, 4]])); } },
    tip: 'Set $n = 4$ and compare the errors of the midpoint and the trapezoidal rule. Look at the signs, too.'
  });

  const SPEED = [0, 4, 6, 5, 0], sp = t => { const i = Math.min(3, Math.floor(t / 10)); return lerp(SPEED[i], SPEED[i + 1], (t - 10 * i) / 10); };
  const dist = t => { let v = 0; for (let i = 0; i < 4; i++) { const a = 10 * i, b = Math.min(t, a + 10); if (b > a) v += (b - a) * (sp(a) + sp(b)) / 2; } return v; };
  add('ride', {
    aria: 'A graph of speed against time with five measured points joined by straight lines. The area under the lines fills up from left to right. A bar below shows the distance.',
    view: { w: 500, h: 300 }, max: 620,
    state: { t: 40 },
    base(p) {
      let o = '';
      for (let v = 0; v <= 6; v += 2) o += line([56, 206 - 27 * v], [476, 206 - 27 * v], C.grid, 1.2) + text(38, 211 - 27 * v, v, C.axis, 12);
      for (let i = 0; i <= 4; i++) o += text(56 + 100 * i, 224, 10 * i, C.axis, 12);
      return o + p.label([106, 20], 'speed in m/s', C.maroon, { size: 13 }) + p.label([452, 238], 'time in s', C.axis, { size: 12 }) + rect(56, 256, 400, 20, '#FBF6EC', ' rx="5" stroke="' + C.line + '"');
    },
    draw(s, p) {
      const X = t => 56 + 10 * t, Y = v => 206 - 27 * v; let o = '';
      for (let i = 0; i < 4; i++) { const a = 10 * i, b = Math.min(s.t, a + 10); if (b > a) o += '<path d="M' + [[X(a), Y(0)], [X(a), Y(sp(a))], [X(b), Y(sp(b))], [X(b), Y(0)]].map(q => f1(q[0]) + ' ' + f1(q[1])).join('L') + 'Z" fill="' + (i % 2 ? C.shade : C.fill) + '" fill-opacity=".45" stroke="#fff" stroke-width="1.4"/>' + (b === a + 10 ? text(X(a + 5), Y(.35), 5 * (SPEED[i] + SPEED[i + 1]) + ' m', C.ink, 14) : ''); }
      o += line([56, 206], [476, 206], C.axis, 1.5) + poly(SPEED.map((v, i) => [X(10 * i), Y(v)]), C.maroon, 3) + dots(SPEED.map((v, i) => [X(10 * i), Y(v)]), C.maroon, 5.5);
      return o + rect(56, 256, 400 * dist(s.t) / 150, 20, C.orange, ' rx="5"') + p.dot([X(s.t), Y(sp(s.t))], { r: 6.5 });
    },
    read(s) { const t = Math.round(s.t); return 'After $' + t + '$ seconds:<br>$\\text{speed} = ' + num(sp(t), 1) + ' \\text{ m/s} \\qquad \\text{distance} = ' + num(dist(t), 1) + ' \\text{ m}$'; },
    controls: [{ type: 'range', key: 't', label: 'Time', min: 0, max: 40, step: 1, fmt: v => Math.round(v) + ' s' }],
    anim: { dur: 6500, at(s, t) { s.t = lerp(0, 40, clamp((t - .05) / .87, 0, 1)); } },
    tip: 'When does the distance grow fastest? Compare the speed at this moment.'
  });

  // Normal distribution function (Abramowitz and Stegun 7.1.26, error below 1.5e-7)
  const Phi = z => { const x = Math.abs(z) / Math.SQRT2, t = 1 / (1 + .3275911 * x), e = 1 - t * (.254829592 + t * (-.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429)))) * Math.exp(-x * x); return z < 0 ? (1 - e) / 2 : (1 + e) / 2; };
  const rocPts = (d, m) => { const r = [[0, 0]]; for (let i = 0; i < m; i++) { const c = m === 1 ? d / 2 : lerp(d + 1, -1, i / (m - 1)); r.push([1 - Phi(c), 1 - Phi(c - d)]); } r.push([1, 1]); return r; };
  add('roc', {
    aria: 'A square with the false alarm rate on the horizontal axis and the hit rate on the vertical axis. Points for several limits are joined by straight lines, and the area under them is shaded. A dashed diagonal shows pure guessing.',
    view: { w: 500, h: 336 }, max: 560,
    state: { d: 1.5, m: 6 },
    base: p => rect(120, 20, 270, 270, '#fff', ' stroke="' + C.line + '"') + [0, .5, 1].map(v => text(120 + 270 * v, 308, v, C.axis, 12) + text(104, 294 - 270 * v, v, C.axis, 12)).join('') + p.label([255, 322], 'false alarm rate', C.axis, { size: 12 }) + p.label([54, 150], 'hit rate', C.axis, { size: 12 }),
    draw(s, p) {
      const q = rocPts(s.d, Math.round(s.m)).map(v => [120 + 270 * v[0], 290 - 270 * v[1]]);
      return '<path d="M' + q.map(v => f1(v[0]) + ' ' + f1(v[1])).join('L') + 'L390 290Z" fill="' + C.shade + '" fill-opacity=".42"/>' + q.slice(1, -1).map(v => line(v, [v[0], 290], '#fff', 1.6)).join('') + line([120, 290], [390, 20], C.axis, 1.5, ' stroke-dasharray="5 5"') + poly(q, C.maroon, 3) + dots(q, C.maroon, 5) + p.label([318, 200], 'AUC', C.orange, { size: 17 });
    },
    read(s) { const q = rocPts(s.d, Math.round(s.m)); let v = 0; for (let i = 1; i < q.length; i++) v += (q[i][0] - q[i - 1][0]) * (q[i][1] + q[i - 1][1]) / 2; return '$\\text{sum of the trapezoids: } ' + num(v, 3) + ' \\qquad \\text{smooth curve: } ' + num(Phi(s.d / Math.SQRT2), 3) + '$<br>' + (s.d < .05 ? 'This filter is only guessing.' : 'The curve bends downward, so the trapezoids are a little too small.'); },
    controls: [{ type: 'range', key: 'd', label: 'Quality of the filter', min: 0, max: 3, step: .1, fmt: v => txt(v, 1) }, { type: 'range', key: 'm', label: 'Number of limits', min: 1, max: 12, step: 1, fmt: whole }],
    anim: { dur: 7000, at(s, t) { s.m = 6; s.d = keys(t, [[0, 0], [.12, 0], [.7, 3], [.82, 3], [.97, 1.5], [1, 1.5]]); } },
    tip: 'Set the quality to 0. What is the area now? Then use only one limit.'
  });

  /* ---------- 15.3 ---------- */
  const SIM = { a: [x => 3.2 / (1 + x * x), 3.2 * Math.atan(2), '\\frac{3.2}{1 + x^2}'], b: AREA.c, c: [x => x * x * x / 2, 2, '\\frac{x^3}{2}'] };
  const simpson = (f, n) => { const d = 2 / n; let v = f(0) + f(2); for (let i = 1; i < n; i++) v += (i % 2 ? 4 : 2) * f(i * d); return v * d / 3; };
  add('simpson', {
    aria: 'A curve above the interval from 0 to 2. Every pair of strips has a parabola as its top, which goes through three points of the curve. With more strips the parabolas and the curve cannot be told apart.',
    view: { x: [-.15, 2.15], y: [-.55, 4.3], w: 480, sy: .3 }, max: 620,
    state: { n: 2, f: 'b' },
    base: p => p.grid({ ticks: false }) + marks(p, [1, 2]),
    draw(s, p) {
      const n = 2 * Math.round(s.n / 2), f = SIM[s.f][0], d = 2 / n; let o = '', q = '';
      for (let i = 0; i < n; i += 2) {
        const a = i * d, y = [f(a), f(a + d), f(a + 2 * d)], g = x => { const u = (x - a - d) / d; return y[1] + u * (y[2] - y[0]) / 2 + u * u * (y[2] - 2 * y[1] + y[0]) / 2; }, top = [];
        for (let k = 0; k <= 24; k++) top.push([a + 2 * d * k / 24, g(a + 2 * d * k / 24)]);
        o += p.poly([[a, 0]].concat(top, [[a + 2 * d, 0]]), i % 4 ? C.fill : C.orange, { f: .26 }); q += p.path(top, C.orange, { w: 3 }) + p.dash([a + d, 0], [a + d, y[1]]);
      }
      o += p.curve(f, 0, 2, C.maroon) + q;
      for (let i = 0; i <= n; i++) o += p.dot([i * d, f(i * d)], { r: 4.5 }) + (n < 9 ? p.label([i * d, 0], i === 0 || i === n ? '1' : i % 2 ? '4' : '2', C.gold, { size: 14, dy: 31 }) : '');
      return o;
    },
    read(s) { const n = 2 * Math.round(s.n / 2), f = SIM[s.f], S = simpson(f[0], n), T = strips(f[0], n, 'trapezoidal')[0]; return '$\\text{Simpson: } ' + num(S, 5) + ' \\qquad \\text{exact: } ' + num(f[1], 5) + '$<br>$\\text{error: } ' + num(Math.abs(S - f[1]), 5) + ' \\qquad \\text{trapezoidal error: } ' + num(Math.abs(T - f[1]), 5) + '$'; },
    controls: [{ type: 'range', key: 'n', label: 'Strips $n$', min: 2, max: 12, step: 2, fmt: whole }, { type: 'choice', label: '$f(x)$', options: Object.keys(SIM).map(f => ({ t: '$' + SIM[f][2] + '$', from: () => ({ f }), to: s => ({ n: s.n }), ms: 40, on: s => s.f === f })) }],
    anim: { dur: 7500, at(s, t) { s.f = 'b'; s.n = 2 * Math.round(keys(t, [[0, 1], [.2, 1], [.7, 6], [.82, 6], [.95, 2], [1, 2]])); } },
    tip: 'The gold numbers are the factors. Choose the cubic function: how large is the error?'
  });

  const ORD = (() => { const f = Math.exp, r = [[], []]; for (let k = 1; k <= 7; k++) { const n = Math.pow(2, k), d = 1 / n; let t = (1 + Math.E) / 2, s = 1 + Math.E; for (let i = 1; i < n; i++) { t += f(i * d); s += (i % 2 ? 4 : 2) * f(i * d); } r[0].push(Math.abs(t * d - Math.E + 1)); r[1].push(Math.abs(s * d / 3 - Math.E + 1)); } return r; })();
  add('orders', {
    aria: 'The errors of the trapezoidal rule and of Simpson’s rule for 2, 4, 8 and up to 128 strips, on a scale of powers of ten. Both fall along straight lines. The line of Simpson’s rule is twice as steep.',
    view: { w: 500, h: 292 }, max: 640,
    state: { k: 4 },
    base(p) {
      let o = '';
      for (let k = 0; k >= -10; k -= 2) o += line([64, 28 - 20.6 * k], [482, 28 - 20.6 * k], C.grid, 1.2) + text(36, 33 - 20.6 * k, pow(k), C.axis, 12);
      for (let k = 1; k <= 7; k++) o += text(44 + 58 * k, 254, Math.pow(2, k), C.axis, 12);
      return o + line([64, 234], [482, 234], C.axis, 1.5) + p.label([272, 276], 'number of strips', C.axis, { size: 12 }) + p.label([410, 92], 'trapezoidal', C.gold, { size: 14 }) + p.label([286, 212], 'Simpson', C.maroon, { size: 14 });
    },
    draw(s, p) {
      const k = Math.round(s.k), at = r => ORD[r].slice(0, k).map((v, i) => [102 + 58 * i, 28 - 20.6 * Math.log10(v)]);
      return [[0, C.fill], [1, C.maroon]].map(q => poly(at(q[0]), q[1], 2.8) + dots(at(q[0]), q[1], 5) + p.dot(at(q[0])[k - 1], { r: 6.5, c: q[1] })).join('');
    },
    read(s) { const k = Math.round(s.k), n = Math.pow(2, k); return '$n = ' + n + ' \\qquad \\text{trapezoidal: } ' + sci(ORD[0][k - 1]) + ' \\qquad \\text{Simpson: } ' + sci(ORD[1][k - 1]) + '$<br>' + (k > 1 ? 'With $' + n / 2 + '$ strips, the errors were $' + num(ORD[0][k - 2] / ORD[0][k - 1], 1) + '$ and $' + num(ORD[1][k - 2] / ORD[1][k - 1], 1) + '$ times as large.' : 'Now double the number of strips.'); },
    controls: [{ type: 'range', key: 'k', label: 'Strips $n$', min: 1, max: 7, step: 1, fmt: v => String(Math.pow(2, Math.round(v))) }],
    anim: { dur: 6500, at(s, t) { s.k = Math.round(keys(t, [[0, 1], [.12, 1], [.78, 7], [.9, 7], [1, 4]])); } },
    tip: 'How many strips does the trapezoidal rule need to beat Simpson with 4 strips?'
  });

  /* ---------- 15.4 ---------- */
  // Small random number generator (mulberry32) with a seed, so that everybody sees the same rain
  const rng = a => () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const RAIN = [1, 2, 3].map(q => { const r = rng(1500 + q), a = []; let h = 0; for (let i = 0; i < 3000; i++) { const x = r(), y = r(), k = x * x + y * y <= 1; h += k; a.push([x, y, k, h]); } return a; });
  add('darts', {
    aria: 'On the left, a square with a quarter circle and random points. Points inside the circle are dark, and points outside are light. On the right, the estimate of pi against the number of points, with a dashed line at pi.',
    view: { w: 560, h: 292 }, max: 680,
    state: { n: 1000, r: 0 },
    base(p) {
      let o = rect(24, 24, 230, 230, '#FBF6EC', ' stroke="' + C.line + '"') + '<path d="M24 24A230 230 0 0 1 254 254L24 254Z" fill="' + C.shade + '" fill-opacity=".45"/>';
      [2.6, 3, 3.4, 3.8].forEach(v => { o += line([318, 254 - 164 * (v - 2.4)], [540, 254 - 164 * (v - 2.4)], C.grid, 1.2) + text(300, 259 - 164 * (v - 2.4), v, C.axis, 12); });
      [0, 1000, 2000, 3000].forEach(v => { o += text(318 + .074 * v - (v === 3000 ? 8 : 0), 272, thousands(v), C.axis, 12); });
      return o + line([318, 254], [540, 254], C.axis, 1.5) + line([318, 254 - 164 * (Math.PI - 2.4)], [540, 254 - 164 * (Math.PI - 2.4)], C.orange, 2, ' stroke-dasharray="6 5"') + p.label([532, 118], '\u03C0', C.orange, { size: 17 });
    },
    draw(s, p) {
      const n = Math.round(s.n), a = RAIN[s.r]; let i = '', u = '', c = [];
      for (let k = 0; k < n; k++) { const q = 'M' + f1(24 + 230 * a[k][0]) + ' ' + f1(254 - 230 * a[k][1]) + 'h0'; if (a[k][2]) i += q; else u += q; }
      for (let k = 10; k <= n; k += Math.max(1, Math.floor(k / 40))) c.push([318 + .074 * k, 254 - 164 * (clamp(4 * a[k - 1][3] / k, 2.4, 3.8) - 2.4)]);
      if (n >= 10) c.push([318 + .074 * n, 254 - 164 * (clamp(4 * a[n - 1][3] / n, 2.4, 3.8) - 2.4)]);
      const w = n > 600 ? 3.4 : 5;
      return '<path d="' + (i || 'M0 0') + '" stroke="' + C.maroon + '" stroke-width="' + w + '" stroke-linecap="round"/><path d="' + (u || 'M0 0') + '" stroke="' + C.fill + '" stroke-width="' + w + '" stroke-linecap="round"/><path d="M24 24A230 230 0 0 1 254 254" fill="none" stroke="' + C.ink + '" stroke-width="2"/>' + poly(c, C.maroon, 2.4) + (c.length ? p.dot(c[c.length - 1], { r: 5.5 }) : '');
    },
    read(s) { const n = Math.round(s.n), h = RAIN[s.r][n - 1][3], q = h / n; return '$4 \\cdot \\frac{' + h + '}{' + n + '} \\approx ' + num(4 * q, 3) + ' \\qquad \\text{standard error} \\approx ' + num(4 * Math.sqrt(q * (1 - q) / n), 3) + '$'; },
    controls: [{ type: 'range', key: 'n', label: 'Points', min: 10, max: 3000, step: 10, fmt: thousands }, { type: 'choice', label: 'Rain', options: [0, 1, 2].map(r => ({ t: String(r + 1), from: () => ({ r, n: 10 }), to: { n: 1000 }, ms: 2600, on: s => s.r === r })) }],
    anim: { dur: 7500, at(s, t) { s.r = 0; s.n = snap(keys(t, [[0, 10], [.05, 10], [.8, 3000], [.88, 3000], [1, 1000]]), 10); } },
    tip: 'Compare the three rains with 100 points, and then with 3,000 points.'
  });

  const HTS = [1, 2, 3].map(q => { const r = rng(40 + q), a = []; for (let i = 0; i < 200; i++) a.push(2 * r()); return a; });
  add('mean-height', {
    aria: 'The curve x squared from 0 to 2 with random points on it, each with a thin vertical line. A dashed horizontal line shows the average height, and the shaded rectangle below it has about the same area as the region under the curve.',
    view: { x: [-.15, 2.15], y: [-.5, 4.3], w: 480, sy: .3 }, max: 620,
    state: { n: 20, r: 0 },
    base: p => p.grid({ ticks: false }) + marks(p, [1, 2]),
    draw(s, p) {
      const n = Math.round(s.n), a = HTS[s.r].slice(0, n), m = a.reduce((q, u) => q + u * u, 0) / n;
      return p.poly([[0, 0], [0, m], [2, m], [2, 0]], C.fill, { f: .24 }) + a.map(u => p.line([u, 0], [u, u * u], C.orange, { w: n > 60 ? 1 : 1.8, o: n > 60 ? .5 : .85 })).join('') + p.curve(x => x * x, 0, 2, C.maroon) + a.map(u => p.dot([u, u * u], { r: n > 60 ? 2.6 : 4.2 })).join('') + p.dash([0, m], [2, m], C.ink, { w: 2 }) + p.label([.36, m], 'average height', C.ink, { size: 13, dy: -14 });
    },
    read(s) { const n = Math.round(s.n), a = HTS[s.r].slice(0, n), m = a.reduce((q, u) => q + u * u, 0) / n; return '$2 \\cdot ' + num(m, 3) + ' = ' + num(2 * +num(m, 3), 3) + ' \\qquad \\text{exact: } \\frac{8}{3} \\approx 2.667$'; },
    controls: [{ type: 'range', key: 'n', label: 'Random points', min: 1, max: 200, step: 1, fmt: whole }, { type: 'choice', label: 'Sample', options: [0, 1, 2].map(r => ({ t: String(r + 1), from: () => ({ r }), to: s => ({ n: s.n }), ms: 40, on: s => s.r === r })) }],
    anim: { dur: 7000, at(s, t) { s.r = 0; s.n = Math.round(keys(t, [[0, 1], [.08, 1], [.4, 12], [.8, 200], [.88, 200], [1, 20]])); } },
    tip: 'Change the sample with 5 points and with 200 points. When does the dashed line move more?'
  });

  const GAMES = {}; [4, 6, 8].forEach(k => { const r = rng(77 + k), a = []; for (let g = 0; g < 2000; g++) { const f = new Set(); let b = 0; while (f.size < k) { f.add(Math.floor(k * r())); b++; } a.push(b); } GAMES[k] = a; });
  const need = k => { let v = 0; for (let i = 1; i <= k; i++) v += k / i; return v; };
  add('toys', {
    aria: 'A bar chart of simulated games. The horizontal axis shows how many boxes a game needed, and the height of a bar shows the share of the games. The bars rise quickly and then have a long tail to the right. A dashed line marks the mean.',
    view: { w: 500, h: 268 }, max: 640,
    state: { n: 2000, k: 6 },
    base(p) { let o = line([40, 214], [484, 214], C.axis, 1.5); for (let b = 5; b <= 45; b += 5) o += text(36 + 9.7 * b, 232, b, C.axis, 12); return o + p.label([262, 252], 'boxes until the collection is complete', C.axis, { size: 12 }); },
    draw(s, p) {
      const n = Math.round(s.n), a = GAMES[s.k].slice(0, n), c = new Array(47).fill(0); let o = '';
      a.forEach(b => c[Math.min(46, b)]++);
      const top = Math.max.apply(null, c); c.forEach((v, b) => { o += rect(32 + 9.7 * b, 214 - 160 * v / top, 8.3, 160 * v / top, b > 20 ? C.orange : C.fill); });
      const x = 36 + 9.7 * a.reduce((q, b) => q + b, 0) / n;
      return o + line([x, 214], [x, 34], C.maroon, 2.2, ' stroke-dasharray="5 4"') + p.label([x, 22], 'mean', C.maroon, { size: 14 }) + p.label([420, 90], 'more than 20 boxes', C.orange, { size: 13 });
    },
    read(s) { const n = Math.round(s.n), a = GAMES[s.k].slice(0, n), m = a.reduce((q, b) => q + b, 0) / n; return '$\\text{mean of } ' + tex(n) + ' \\text{ games: } ' + num(m, 2) + ' \\qquad \\text{formula: } ' + num(need(s.k), 2) + '$<br>More than 20 boxes: ' + num(100 * a.filter(b => b > 20).length / n, 1) + '% of the games'; },
    controls: [{ type: 'range', key: 'n', label: 'Games', min: 10, max: 2000, step: 10, fmt: thousands }, { type: 'choice', label: 'Different toys', options: [4, 6, 8].map(k => ({ t: String(k), from: () => ({ k, n: 10 }), to: { n: 2000 }, ms: 2200, on: s => s.k === k })) }],
    anim: { dur: 6000, at(s, t) { s.k = 6; s.n = snap(10 + 1990 * Math.pow(clamp((t - .06) / .86, 0, 1), 2), 10); } },
    tip: 'With 8 toys, how many boxes do you need on average? Guess first.'
  });
})();
