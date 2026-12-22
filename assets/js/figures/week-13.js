/* Week 13 figures: confidence intervals (13.1), intervals for real data (13.2), hypothesis tests (13.3), errors and power (13.4) */
(function () {
  'use strict';
  const { add, C, clamp, lerp, keys, snap, num, txt } = MFIG;

  const f1 = v => v.toFixed(1);
  const rect = (x, y, w, h, c, e) => w <= 0 || h <= 0 ? '' : '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(h) + '" fill="' + c + '"' + (e || '') + '/>';
  const line = (a, b, c, w, e) => '<path d="M' + f1(a[0]) + ' ' + f1(a[1]) + 'L' + f1(b[0]) + ' ' + f1(b[1]) + '" stroke="' + c + '" stroke-width="' + w + '" stroke-linecap="round"' + (e || '') + '/>';
  const text = (x, y, s, c, size, e) => '<text x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="middle" font-size="' + size + '" font-weight="600" fill="' + c + '"' + (e || '') + '>' + s + '</text>';
  const curve = (fn, a, b, X, Y, c, w, e) => { let d = ''; for (let i = 0; i <= 160; i++) { const x = lerp(a, b, i / 160); d += (i ? 'L' : 'M') + f1(X(x)) + ' ' + f1(Y(fn(x))); } return '<path d="' + d + '" fill="none" stroke="' + c + '" stroke-width="' + w + '" stroke-linejoin="round"' + (e || '') + '/>'; };
  const area = (fn, a, b, X, Y, c, e) => { if (b <= a) return ''; let d = 'M' + f1(X(a)) + ' ' + f1(Y(0)); for (let i = 0; i <= 80; i++) { const x = lerp(a, b, i / 80); d += 'L' + f1(X(x)) + ' ' + f1(Y(fn(x))); } return '<path d="' + d + 'L' + f1(X(b)) + ' ' + f1(Y(0)) + 'Z" fill="' + c + '"' + (e || '') + '/>'; };
  const axis = (X, y, a, b, st, fmt) => { let o = line([X(a) - 8, y], [X(b) + 8, y], C.axis, 1.5); for (let v = a; v <= b + 1e-9; v += st) o += line([X(v), y], [X(v), y + 4], C.axis, 1.2) + text(X(v), y + 18, fmt ? fmt(v) : txt(v), C.axis, 12); return o; };
  const bell = (x, m, s) => Math.exp(-(x - m) * (x - m) / (2 * s * s)) / (s * Math.sqrt(2 * Math.PI));
  // Area under the standard Normal curve to the left of z: a series near the middle, a continued fraction in the tails
  const phi = z => {
    const a = Math.abs(z); let r;
    if (a < 3) { let s = a, q = a; for (let k = 1; k < 60; k++) { q *= a * a / (2 * k + 1); s += q; } r = .5 + s * bell(a, 0, 1); }
    else { let q = a; for (let k = 40; k > 0; k--) q = a + k / q; r = 1 - bell(a, 0, 1) / q; }
    return z < 0 ? 1 - r : r;
  };
  const prob = v => v < .0005 ? '< 0.001' : v > .9995 ? '> 0.999' : '\\approx ' + num(v, 3);
  const none = () => '';
  const bar = (x0, x1, y, c, w) => line([x0, y], [x1, y], c, w) + line([x0, y - 6], [x0, y + 6], c, w) + line([x1, y - 6], [x1, y + 6], c, w);
  // Random numbers that repeat for the same seed, so a figure can be redrawn at any moment (mulberry32)
  const dice = seed => { let a = (seed * 7919 + 13) >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
  const gauss = r => Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(2 * Math.PI * r());
  const again = (t, g) => ({ type: 'choice', label: t, quiet: true, options: [{ t, from: s => ({ r: Math.round(s.r) + 1, g: 0 }), to: { g: 1 }, ms: g }] });
  // One value kept for the last few settings, because every frame asks for it again
  const memo = fn => { const m = new Map(); return (...k) => { const q = k.join(); if (!m.has(q)) { if (m.size > 40) m.clear(); m.set(q, fn(...k)); } return m.get(q); }; };
  const LEVELS = [[80, 1.282], [90, 1.645], [95, 1.96], [99, 2.576]], zOf = l => LEVELS.find(q => q[0] === l)[1];
  const levels = list => ({ type: 'choice', label: 'Level', options: LEVELS.filter(q => list.includes(q[0])).map(q => ({ t: q[0] + '%', from: () => ({ l: q[0] }), to: { l: q[0] }, ms: 40, on: s => s.l === q[0] })) });

  /* ---------- 13.1 ---------- */
  add('flip', {
    aria: 'The bell of the sample mean around mu = 22 with a light zone of 1.96 standard errors on both sides. Below, a point shows one sample mean with its interval. The interval reaches mu when the point is inside the zone.',
    view: { w: 500, h: 270 }, max: 620,
    state: { m: 20.2 },
    base(p) {
      const X = v => 250 + 34 * (v - 22), Y = v => 160 - 500 * v, E = 2.94, d = v => bell(v, 22, 1.5);
      return rect(X(22 - E), 18, 68 * E, 206, C.fill, ' fill-opacity=".16"') + area(d, 22 - E, 22 + E, X, Y, C.shade, ' fill-opacity=".75"') + curve(d, 15.4, 28.6, X, Y, C.orange, 2.6) + line([20, 160], [480, 160], C.axis, 1.2) + axis(X, 224, 16, 28, 2) + line([X(22), 18], [X(22), 224], C.orange, 2, ' stroke-dasharray="6 5"') + p.label([X(22), 12], '\u03BC = 22', C.orange, { size: 14 }) + p.label([X(22) + 58, 90], '95%', C.orange, { size: 16 }) + p.label([250, 256], 'mean travel time in minutes', C.axis, { size: 12 });
    },
    draw(s, p) {
      const X = v => 250 + 34 * (v - 22), ok = Math.abs(s.m - 22) <= 2.94 + 1e-9, c = ok ? C.maroon : C.ink;
      return bar(X(s.m - 2.94), X(s.m + 2.94), 194, c, 4) + p.dot([X(s.m), 194], { r: 7 }) + p.label([X(s.m), 176], 'x\u0304', c, { size: 16 });
    },
    read(s) { const ok = Math.abs(s.m - 22) <= 2.94 + 1e-9; return '$' + num(s.m, 1) + ' \\pm 2.94\\text{: } \\quad ' + num(s.m - 2.94, 2) + ' \\text{ to } ' + num(s.m + 2.94, 2) + '$<br>' + (ok ? 'The sample mean is inside the zone, and the interval contains $\\mu$.' : 'The sample mean is outside the zone, and the interval misses $\\mu$.'); },
    controls: [{ type: 'range', key: 'm', label: 'Sample mean $\\bar{x}$', min: 18, max: 26, step: .1, fmt: v => txt(v, 1) }],
    anim: { dur: 6500, at(s, t) { s.m = snap(keys(t, [[0, 22], [.1, 22], [.4, 26], [.52, 26], [.9, 20.2], [1, 20.2]]), .1); } },
    tip: 'Find the smallest $\\bar{x}$ whose interval still reaches $\\mu$.'
  });

  const forty = memo((seed, n) => { const r = dice(60 + seed), q = []; for (let i = 0; i < 40; i++) q.push(22 + 15 / Math.sqrt(n) * gauss(r)); return q; });
  add('coverage', {
    aria: 'Forty horizontal intervals, one for each random sample, and a dashed line at mu = 22. Most intervals cross the line. The few that miss it are orange.',
    view: { w: 500, h: 330 }, max: 620,
    state: { r: 1, l: 95, n: 100, g: 0 },
    base: p => axis(v => 250 + 20 * (v - 22), 290, 12, 32, 5) + p.label([250, 319], 'minutes', C.axis, { size: 12 }),
    draw(s, p) {
      const q = forty(Math.round(s.r), s.n), k = Math.round(40 * s.g), E = zOf(s.l) * 15 / Math.sqrt(s.n), X = v => 250 + 20 * (v - 22); let o = '';
      for (let i = 0; i < k; i++) { const y = 28 + 6.5 * i, ok = Math.abs(q[i] - 22) <= E; o += line([X(q[i] - E), y], [X(q[i] + E), y], ok ? C.maroon : '#E0702A', ok ? 2.4 : 3.6) + '<circle cx="' + f1(X(q[i])) + '" cy="' + f1(y) + '" r="2.4" fill="' + (ok ? C.fill : C.ink) + '"/>'; }
      return o + line([X(22), 22], [X(22), 290], C.ink, 1.6, ' stroke-dasharray="5 5"') + p.label([X(22), 12], '\u03BC = 22', C.orange, { size: 14 });
    },
    read(s) { const q = forty(Math.round(s.r), s.n), k = Math.round(40 * s.g), E = zOf(s.l) * 15 / Math.sqrt(s.n), h = q.slice(0, k).filter(v => Math.abs(v - 22) <= E).length; return '$\\bar{x} \\pm ' + num(E, 2) + '$<br>' + h + ' of ' + k + ' intervals contain $\\mu$. On average, ' + s.l + '% do.'; },
    controls: [levels([80, 95, 99]), { type: 'choice', label: 'Sample size', options: [50, 100, 400].map(n => ({ t: String(n), from: () => ({ n }), to: { n }, ms: 40, on: s => s.n === n })) }, again('New samples', 2000)],
    anim: { dur: 6000, at(s, t) { s.r = 1; s.l = 95; s.n = 100; s.g = clamp((t - .06) / .84, 0, 1); } },
    tip: 'Choose 400. The intervals are shorter now. Do more of them miss $\\mu$?'
  });

  add('ci-width', {
    aria: 'Three horizontal intervals around the sample mean 21.3, for the levels 90, 95 and 99 percent. The interval for the higher level is wider.',
    view: { w: 500, h: 216 }, max: 620,
    state: { n: 100 },
    base: p => axis(v => 250 + 26 * (v - 21.3), 170, 13, 29, 2) + line([250, 18], [250, 170], C.orange, 1.8, ' stroke-dasharray="5 5"') + p.label([250, 10], 'x\u0304 = 21.3', C.orange, { size: 14 }) + p.label([250, 202], 'minutes', C.axis, { size: 12 }),
    draw(s, p) {
      const X = v => 250 + 26 * (v - 21.3), n = Math.round(s.n);
      return [[90, C.gold], [95, C.maroon], [99, C.ink]].map((q, i) => { const E = zOf(q[0]) * 15 / Math.sqrt(n), y = 46 + 42 * i; return bar(X(21.3 - E), X(21.3 + E), y, q[1], q[0] === 95 ? 5 : 3.4) + p.dot([250, y], { r: 4.5 }) + p.label([X(21.3 + E) + 28, y], q[0] + '%', q[1], { size: 14 }); }).join('');
    },
    read(s) { const n = Math.round(s.n), e = 15 / Math.sqrt(n); return '$\\text{SE} = \\frac{15}{\\sqrt{' + n + '}} \\approx ' + num(e, 2) + ' \\qquad 1.96 \\cdot \\text{SE} \\approx ' + num(1.96 * 15 / Math.sqrt(n), 2) + '$<br>95% interval: ' + num(21.3 - 1.96 * e, 1) + ' to ' + num(21.3 + 1.96 * e, 1); },
    controls: [{ type: 'range', key: 'n', label: '$n$', min: 30, max: 900, step: 10, fmt: v => String(Math.round(v)) }],
    anim: { dur: 6000, at(s, t) { s.n = snap(keys(t, [[0, 30], [.12, 30], [.55, 900], [.68, 900], [.95, 100], [1, 100]]), 10); } },
    tip: 'How many students do you need for a 95% interval from about 20.3 to 22.3?'
  });

  /* ---------- 13.2 ---------- */
  const lgam = x => { let s = 0; while (x < 9) { s -= Math.log(x); x += 1; } return s + (x - .5) * Math.log(x) - x + .5 * Math.log(2 * Math.PI) + 1 / (12 * x) - 1 / (360 * x * x * x); };
  // t density, and its area between -b and b with Simpson's rule
  const tden = k => { const c = Math.exp(lgam((k + 1) / 2) - lgam(k / 2)) / Math.sqrt(k * Math.PI); return x => c * Math.pow(1 + x * x / k, -(k + 1) / 2); };
  const tmid = (k, b) => { const f = tden(k), m = 200, h = b / m; let s = f(0) + f(b); for (let i = 1; i < m; i++) s += f(i * h) * (i % 2 ? 4 : 2); return 2 * s * h / 3; };
  const tstar = memo(k => { let a = 1.9, b = 13; for (let i = 0; i < 40; i++) { const m = (a + b) / 2; if (tmid(k, m) < .95) a = m; else b = m; } return (a + b) / 2; });
  add('t-bell', {
    aria: 'The density of the t-distribution as a solid curve and the standard Normal density as a dashed curve. The t curve has thicker tails. The tails outside of minus 1.96 and 1.96 are dark.',
    view: { w: 500, h: 250 }, max: 620,
    state: { n: 5 },
    base: none,
    draw(s, p) {
      const X = z => 250 + 43 * z, Y = v => 200 - 420 * v, f = tden(Math.round(s.n) - 1), T = tstar(Math.round(s.n) - 1); let o = area(f, -5.4, -1.96, X, Y, C.maroon) + area(f, 1.96, 5.4, X, Y, C.maroon) + axis(X, 200, -5, 5, 1);
      o += curve(z => bell(z, 0, 1), -5.4, 5.4, X, Y, C.gold, 2.4, ' stroke-dasharray="6 5"') + curve(f, -5.4, 5.4, X, Y, C.maroon, 2.8);
      [-1, 1].forEach(e => { if (T < 5.4) o += line([X(e * T), 200], [X(e * T), 128], C.orange, 2.2) + p.label([X(e * T), 118], (e < 0 ? '\u2212' : '') + 't*', C.orange, { size: 14 }); });
      return o + p.label([362, 40], 't-distribution', C.maroon, { size: 13 }) + p.label([362, 60], 'Normal (dashed)', C.gold, { size: 13 }) + p.label([250, 238], 'distance from the center in estimated standard errors', C.axis, { size: 12 });
    },
    read(s) { const n = Math.round(s.n), k = n - 1; return '$n = ' + n + ' \\qquad t^* \\approx ' + num(tstar(k), 3) + '$<br>An interval with 1.96 would be right in only ' + num(100 * tmid(k, 1.96), 1) + '% of the samples.'; },
    controls: [{ type: 'range', key: 'n', label: '$n$', min: 3, max: 60, step: 1, fmt: v => String(Math.round(v)) }],
    anim: { dur: 6000, at(s, t) { s.n = Math.round(keys(t, [[0, 3], [.12, 3], [.6, 40], [.7, 40], [.95, 5], [1, 5]])); } },
    tip: 'From which $n$ on is 1.96 right in at least 94% of the samples?'
  });

  add('score-ci', {
    aria: 'A scale from 0 to 100 percent. A point shows the score of a model, and a dark bar shows its 95 percent interval.',
    view: { w: 500, h: 150 }, max: 620,
    state: { p: .9, n: 400 },
    base: p => rect(40, 52, 420, 34, '#FBF6EC', ' rx="6" stroke="' + C.line + '"') + axis(v => 40 + 4.2 * v, 98, 0, 100, 10) + p.label([250, 138], 'score in percent', C.axis, { size: 12 }),
    draw(s, p) {
      const n = Math.round(s.n), E = 1.96 * Math.sqrt(s.p * (1 - s.p) / n), X = v => 40 + 420 * v, a = Math.max(0, s.p - E), b = Math.min(1, s.p + E);
      return rect(X(a), 52, X(b) - X(a), 34, C.shade) + line([X(a), 46], [X(a), 92], C.maroon, 3) + line([X(b), 46], [X(b), 92], C.maroon, 3) + p.dot([X(s.p), 69], { r: 7 }) + p.label([X(s.p), 28], txt(100 * s.p, 0) + '%', C.maroon, { size: 17 });
    },
    read(s) {
      const n = Math.round(s.n), E = 1.96 * Math.sqrt(s.p * (1 - s.p) / n), k = Math.round(n * s.p), ok = k >= 10 && n - k >= 10;
      return '$' + num(s.p, 2) + ' \\pm ' + num(E, 3) + '\\text{: } \\quad ' + num(s.p - E, 3) + ' \\text{ to } ' + num(s.p + E, 3) + '$<br>' + k + ' right and ' + (n - k) + ' wrong. ' + (ok ? 'The formula is allowed.' : 'Fewer than 10 of one kind: do not use the formula.');
    },
    controls: [{ type: 'range', key: 'p', label: 'Score $\\hat{p}$', min: .02, max: .98, step: .02, fmt: v => txt(v, 2) }, { type: 'choice', label: 'Questions', options: [50, 100, 400, 1000, 5000].map(n => ({ t: String(n), to: { n }, ms: 700, on: s => Math.round(s.n) === n })) }],
    anim: { dur: 6500, at(s, t) { s.n = snap(keys(t, [[0, 50], [.12, 50], [.4, 1000], [.5, 1000], [.66, 400], [1, 400]]), 50); s.p = snap(keys(t, [[0, .9], [.66, .9], [.8, .5], [.86, .5], [.98, .9], [1, .9]]), .02); } },
    tip: 'Choose 50 questions. For which scores is the formula still allowed?'
  });

  /* ---------- 13.3 ---------- */
  const NULL = memo(seed => { const r = dice(210 + seed), q = []; for (let i = 0; i < 500; i++) q.push(22 + 1.5 * gauss(r)); return q; });
  add('null-world', {
    aria: 'Blocks pile up into a bell around 22 minutes. Each block is the mean of one sample from a world in which nothing has changed. A line marks the real result 18.7. The few blocks at least as far from 22 are dark.',
    view: { w: 500, h: 292 }, max: 620,
    state: { r: 1, m: 18.7, g: 0 },
    base: p => axis(v => 250 + 36 * (v - 22), 236, 16, 28, 2) + p.label([250, 270], 'mean of 100 students if nothing has changed', C.axis, { size: 12 }),
    draw(s, p) {
      const q = NULL(Math.round(s.r)), k = Math.round(500 * s.g), X = v => 250 + 36 * (v - 22), up = {}, d = Math.abs(s.m - 22); let o = '';
      for (let i = 0; i < k; i++) { const b = Math.floor((q[i] - 22) * 4); up[b] = (up[b] || 0) + 1; o += rect(X(22 + b / 4) + .5, 236 - 3.7 * up[b], 8, 3.2, Math.abs(q[i] - 22) >= d - 1e-9 ? C.maroon : C.shade); }
      return o + line([X(s.m), 34], [X(s.m), 236], C.maroon, 2.4) + line([X(44 - s.m), 60], [X(44 - s.m), 236], C.gold, 1.8, ' stroke-dasharray="5 5"') + p.label([X(s.m), 22], 'your result', C.maroon, { size: 13 }) + p.label([X(44 - s.m), 48], 'just as far away', C.gold, { size: 12 });
    },
    read(s) {
      const q = NULL(Math.round(s.r)), k = Math.round(500 * s.g), d = Math.abs(s.m - 22), c = q.slice(0, k).filter(v => Math.abs(v - 22) >= d - 1e-9).length;
      return '$\\text{share of dark blocks: } ' + (k ? '\\frac{' + c + '}{' + k + '} \\approx ' + num(c / k, 3) : '\\text{none yet}') + ' \\qquad \\text{exact: } ' + num(2 * (1 - phi(d / 1.5)), 3) + '$<br>How often does chance alone go at least this far?';
    },
    controls: [{ type: 'range', key: 'm', label: 'Your result $\\bar{x}$', min: 17, max: 21.8, step: .1, fmt: v => txt(v, 1) }, again('New world', 2200)],
    anim: { dur: 6500, at(s, t) { s.r = 1; s.m = 18.7; s.g = clamp((t - .06) / .84, 0, 1); } },
    tip: 'Set your result to 21. Would you still say that the bus changed something?'
  });

  const SIDES = [['two', 'two-sided'], ['right', 'right'], ['left', 'left']];
  add('p-value', {
    aria: 'The standard Normal curve. The area that is at least as extreme as the test statistic z is dark. This area is the p-value.',
    view: { w: 500, h: 246 }, max: 620,
    state: { z: -2.2, k: 'two' },
    base: none,
    draw(s, p) {
      const X = z => 250 + 56 * z, Y = v => 200 - 410 * v, f = z => bell(z, 0, 1), a = Math.abs(s.z); let o = area(f, -4, 4, X, Y, C.shade, ' fill-opacity=".45"');
      if (s.k === 'two') o += area(f, -4, -a, X, Y, C.maroon) + area(f, a, 4, X, Y, C.maroon);
      if (s.k === 'right') o += area(f, s.z, 4, X, Y, C.maroon);
      if (s.k === 'left') o += area(f, -4, s.z, X, Y, C.maroon);
      o += curve(f, -4, 4, X, Y, C.orange, 2.6) + axis(X, 200, -4, 4, 1);
      return o + line([X(s.z), 200], [X(s.z), 96], C.ink, 2.4) + p.label([X(s.z), 84], 'z = ' + txt(s.z, 2), C.ink, { size: 14 }) + p.label([250, 236], 'distance from \u03BC\u2080 in standard errors', C.axis, { size: 12 });
    },
    read(s) {
      const v = s.k === 'two' ? 2 * (1 - phi(Math.abs(s.z))) : s.k === 'right' ? 1 - phi(s.z) : phi(s.z);
      return '$\\text{p-value } ' + prob(v) + '$<br>' + (v <= .01 ? 'Significant, even at the level 0.01.' : v <= .05 ? 'Significant at the level 0.05, but not at 0.01.' : 'Not significant at the level 0.05.');
    },
    controls: [{ type: 'range', key: 'z', label: '$z$', min: -3.5, max: 3.5, step: .05, fmt: v => txt(v, 2) }, { type: 'choice', label: 'Test', options: SIDES.map(q => ({ t: q[1], from: () => ({ k: q[0] }), to: { k: q[0] }, ms: 40, on: s => s.k === q[0] })) }],
    anim: { dur: 6500, at(s, t) { s.k = 'two'; s.z = snap(keys(t, [[0, -.3], [.1, -.3], [.5, -3.3], [.62, -3.3], [.92, -2.2], [1, -2.2]]), .05); } },
    tip: 'Set $z = 1.8$ and compare "two-sided" with "right". What happens to the p-value?'
  });

  /* ---------- 13.4 ---------- */
  add('two-bells', {
    aria: 'Two bells on a time axis. The left one shows the sample mean of a healthy chatbot around 2 seconds, the right one the sample mean when there is a problem. A line marks the limit of the alarm. The area of the left bell beyond the limit is the false alarm rate, and the area of the right bell before the limit is the miss rate.',
    view: { w: 500, h: 266 }, max: 640,
    state: { c: 2.3, m: 2.45, n: 100 },
    base: none,
    draw(s, p) {
      const e = 1.5 / Math.sqrt(s.n), X = v => 40 + 280 * (v - 1.5), top = bell(0, 0, e), Y = v => 214 - 150 * v / top, a = v => bell(v, 2, e), b = v => bell(v, s.m, e), lo = 1.5, hi = 3; let o = '';
      o += area(b, lo, Math.min(hi, s.c), X, Y, C.fill, ' fill-opacity=".85"') + area(a, Math.max(lo, s.c), hi, X, Y, C.maroon) + curve(a, lo, hi, X, Y, C.maroon, 2.8) + curve(b, lo, hi, X, Y, C.gold, 2.8);
      o += axis(X, 214, 1.5, 3, .25) + line([X(s.c), 30], [X(s.c), 214], C.ink, 2.4, ' stroke-dasharray="6 5"') + p.label([X(s.c), 18], 'limit', C.ink, { size: 14 });
      return o + p.label([X(2), 50], 'H\u2080', C.maroon, { size: 15, dx: -22 }) + p.label([X(s.m), 50], 'problem', C.gold, { size: 14, dx: 34 }) + p.label([250, 250], 'mean answer time in seconds', C.axis, { size: 12 });
    },
    read(s) { const e = 1.5 / Math.sqrt(s.n), a = 1 - phi((s.c - 2) / e), b = phi((s.c - s.m) / e); return '$\\alpha ' + prob(a) + ' \\qquad \\beta ' + prob(b) + '$<br>The alarm notices the problem in ' + (b < .0005 ? 'more than 99.9' : num(100 * (1 - b), 1)) + '% of the cases (power).'; },
    controls: [{ type: 'range', key: 'c', label: 'Limit', min: 1.9, max: 2.7, step: .01, fmt: v => txt(v, 2) }, { type: 'range', key: 'm', label: 'Real mean', min: 2.05, max: 2.8, step: .05, fmt: v => txt(v, 2) }, { type: 'choice', label: 'Answers $n$', options: [50, 100, 400].map(n => ({ t: String(n), to: { n }, ms: 600, on: s => Math.round(s.n) === n })) }],
    anim: { dur: 7000, at(s, t) { s.n = 100; s.m = 2.45; s.c = snap(keys(t, [[0, 2.3], [.08, 2.3], [.32, 2.55], [.42, 2.55], [.7, 2.08], [.78, 2.08], [.96, 2.3], [1, 2.3]]), .01); } },
    tip: 'Choose 400. Can you find a limit with both errors below 0.01?'
  });

  add('power-curve', {
    aria: 'The power of a test for sample sizes up to 500, for an adjustable effect size. A dashed line marks 80 percent power, and a point shows where the curve reaches it.',
    view: { w: 500, h: 282 }, max: 620,
    state: { d: .3 },
    base(p) {
      const X = v => 56 + .82 * v, Y = v => 226 - 190 * v; let o = '';
      for (let v = 0; v <= 1.001; v += .2) o += line([56, Y(v)], [466, Y(v)], C.grid, 1.2) + text(34, Y(v) + 4, Math.round(100 * v) + '%', C.axis, 12);
      return o + axis(X, 226, 0, 500, 100) + line([56, 30], [56, 226], C.axis, 1.5) + line([56, Y(.8)], [466, Y(.8)], C.gold, 2, ' stroke-dasharray="6 5"') + p.label([88, 16], 'power', C.maroon, { size: 13 }) + p.label([262, 262], 'sample size n', C.axis, { size: 12 });
    },
    draw(s, p) {
      const X = v => 56 + .82 * v, Y = v => 226 - 190 * v, f = n => phi(s.d * Math.sqrt(n) / 1.5 - 1.645), n = Math.ceil(Math.pow(2.4865 * 1.5 / s.d, 2)); let o = curve(f, .5, 500, X, Y, C.maroon, 3.2);
      if (n <= 500) o += line([X(n), Y(f(n))], [X(n), 226], C.orange, 2, ' stroke-dasharray="5 4"') + p.dot([X(n), Y(f(n))], { r: 6 }) + p.label([X(n), Y(f(n))], 'n = ' + n, C.orange, { size: 14, dx: n > 420 ? -40 : 40, dy: 18 });
      return o;
    },
    read(s) { const n = Math.ceil(Math.pow(2.4865 * 1.5 / s.d, 2)); return '$n \\ge \\left(\\frac{(1.645 + 0.842) \\cdot 1.5}{' + num(s.d, 2) + '}\\right)^2$<br>For a power of 80% you need ' + n + ' values.'; },
    controls: [{ type: 'range', key: 'd', label: 'Effect in seconds', min: .1, max: .8, step: .05, fmt: v => txt(v, 2) }],
    anim: { dur: 6500, at(s, t) { s.d = snap(keys(t, [[0, .8], [.1, .8], [.55, .2], [.68, .2], [.94, .3], [1, .3]]), .05); } },
    tip: 'Compare the effects 0.4 and 0.2. How much more data does the smaller one need?'
  });

  const TESTS = memo(seed => { const r = dice(500 + seed); return Array.from({ length: 20 }, r); });
  add('many-tests', {
    aria: 'Twenty boxes with the p-values of twenty tests. In all of them the null hypothesis is true. Boxes at or below the limit are dark: they are false alarms.',
    view: { w: 500, h: 236 }, max: 620,
    state: { r: 3, a: .05, g: 0 },
    base: none,
    draw(s) {
      const q = TESTS(Math.round(s.r)), k = Math.round(20 * s.g); let o = '';
      for (let i = 0; i < 20; i++) { const x = 20 + 93 * (i % 5), y = 16 + 52 * Math.floor(i / 5), on = i < k, hit = on && q[i] <= s.a; o += rect(x, y, 88, 46, hit ? C.maroon : on ? '#FBF6EC' : '#fff', ' rx="8" stroke="' + (hit ? C.maroon : C.line) + '"') + (on ? text(x + 44, y + 19, 'idea ' + (i + 1), hit ? '#F3E7C0' : C.axis, 11) + text(x + 44, y + 37, q[i] < .001 ? '&lt; 0.001' : q[i].toFixed(3), hit ? '#fff' : C.ink, 15) : ''); }
      return o;
    },
    read(s) { const q = TESTS(Math.round(s.r)), k = Math.round(20 * s.g), h = q.slice(0, k).filter(v => v <= s.a).length; return '$P(\\text{at least one false alarm}) = 1 - ' + num(1 - s.a, 4) + '^{20} \\approx ' + num(1 - Math.pow(1 - s.a, 20), 3) + '$<br>' + (h === 0 ? 'No false alarm this time.' : h === 1 ? '1 false alarm this time.' : h + ' false alarms this time.'); },
    controls: [{ type: 'choice', label: 'Limit', options: [[.05, '0.05'], [.0025, '0.05 / 20 = 0.0025']].map(q => ({ t: q[1], from: () => ({ a: q[0] }), to: { a: q[0] }, ms: 40, on: s => s.a === q[0] })) }, again('20 new tests', 1500)],
    anim: { dur: 5500, at(s, t) { s.r = 3; s.a = .05; s.g = clamp((t - .06) / .84, 0, 1); } },
    tip: 'Press "20 new tests" ten times. How often do you see at least one dark box?'
  });
})();
