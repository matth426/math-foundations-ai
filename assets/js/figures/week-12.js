/* Week 12 figures: populations and samples (12.1), sampling variability (12.2), Law of Large Numbers (12.3), Central Limit Theorem (12.4) */
(function () {
  'use strict';
  const { add, C, clamp, lerp, keys, snap, num, txt } = MFIG;

  const f1 = v => v.toFixed(1);
  const rect = (x, y, w, h, c, e) => w <= 0 || h <= 0 ? '' : '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(h) + '" fill="' + c + '"' + (e || '') + '/>';
  const line = (a, b, c, w, e) => '<path d="M' + f1(a[0]) + ' ' + f1(a[1]) + 'L' + f1(b[0]) + ' ' + f1(b[1]) + '" stroke="' + c + '" stroke-width="' + w + '" stroke-linecap="round"' + (e || '') + '/>';
  const circ = (x, y, r, c, e) => '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r) + '" fill="' + c + '"' + (e || '') + '/>';
  const text = (x, y, s, c, size, e) => '<text x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="middle" font-size="' + size + '" font-weight="600" fill="' + c + '"' + (e || '') + '>' + s + '</text>';
  const about = (v, d) => (Math.abs(v - +(+v).toFixed(d)) < 1e-9 ? '= ' : '\\approx ') + num(v, d);
  const bell = (x, m, s) => Math.exp(-(x - m) * (x - m) / (2 * s * s)) / (s * Math.sqrt(2 * Math.PI));
  const curve = (fn, a, b, X, Y, c, w, e) => { let d = ''; for (let i = 0; i <= 160; i++) { const x = lerp(a, b, i / 160); d += (i ? 'L' : 'M') + f1(X(x)) + ' ' + f1(Y(fn(x))); } return '<path d="' + d + '" fill="none" stroke="' + c + '" stroke-width="' + w + '" stroke-linejoin="round"' + (e || '') + '/>'; };
  const axis = (X, y, a, b, st, fmt) => { let o = line([X(a) - 8, y], [X(b) + 8, y], C.axis, 1.5); for (let v = a; v <= b + 1e-9; v += st) o += line([X(v), y], [X(v), y + 4], C.axis, 1.2) + text(X(v), y + 18, fmt ? fmt(v) : txt(v), C.axis, 12); return o; };
  const none = () => '';
  // Random numbers that repeat for the same seed, so a figure can be redrawn at any moment (mulberry32)
  const dice = seed => { let a = (seed * 7919 + 13) >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
  const gauss = r => Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(2 * Math.PI * r());
  const avg = q => q.reduce((u, v) => u + v, 0) / q.length;
  const again = (t, g) => ({ type: 'choice', label: t, quiet: true, options: [{ t, from: s => ({ r: Math.round(s.r) + 1, g: 0 }), to: { g: 1 }, ms: g }] });
  // One value kept for the last few settings, because every frame asks for it again
  const memo = fn => { const m = new Map(); return (...k) => { const q = k.join(); if (!m.has(q)) { if (m.size > 40) m.clear(); m.set(q, fn(...k)); } return m.get(q); }; };

  // Travel times at the school: 60% live near (about 10 minutes), 40% live far away (about 40 minutes)
  const near = r => Math.max(2, 10 + 3 * gauss(r)), far = r => 40 + 6 * gauss(r), travel = r => r() < .6 ? near(r) : far(r);
  const SIGMA = Math.sqrt(.6 * 9 + .4 * 36 + .24 * 900);

  /* ---------- 12.1 ---------- */
  const SCHOOL = (() => {
    const r = dice(5), q = []; for (let i = 0; i < 200; i++) q.push(i < 120 ? near(r) : far(r));
    for (let i = 199; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [q[i], q[j]] = [q[j], q[i]]; }
    return q;
  })(), MU = avg(SCHOOL);
  const pick = memo((seed, n) => { const r = dice(100 + seed), id = SCHOOL.map((v, i) => i); for (let i = 0; i < n; i++) { const j = i + Math.floor(r() * (200 - i)); [id[i], id[j]] = [id[j], id[i]]; } return id.slice(0, n); });
  add('draw-sample', {
    aria: 'A population of 200 students as dots. Light dots live near, and gold dots live far away. The dots of a random sample are dark. Below, a time axis shows the population mean and the sample mean.',
    view: { w: 500, h: 292 }, max: 620,
    state: { r: 1, n: 20, g: 0 },
    base: () => axis(v => 40 + 10.5 * v, 236, 0, 40, 10) + text(250, 284, 'mean travel time in minutes', C.axis, 12),
    draw(s, p) {
      const id = pick(Math.round(s.r), s.n), k = Math.round(s.g * s.n), on = new Set(id.slice(0, k)), X = v => 40 + 10.5 * v; let o = '';
      SCHOOL.forEach((v, i) => { const x = 22 + 24 * (i % 20), y = 20 + 17 * Math.floor(i / 20), h = on.has(i); o += circ(x, y, h ? 7 : 5, h ? C.maroon : v > 25 ? C.fill : C.shade, h ? ' stroke="' + C.ink + '" stroke-width="1.2"' : ' fill-opacity=".6"'); });
      o += line([X(MU), 214], [X(MU), 240], C.orange, 3) + p.label([X(MU), 202], '\u03BC', C.orange, { size: 16 });
      if (k) { const m = avg(id.slice(0, k).map(i => SCHOOL[i])); o += '<path d="M' + f1(X(m)) + ' 238l-8 14h16z" fill="' + C.maroon + '"/>' + p.label([X(m), 262], 'x\u0304', C.maroon, { size: 15 }); }
      return o;
    },
    read(s) {
      const id = pick(Math.round(s.r), s.n), k = Math.round(s.g * s.n);
      return '$\\mu = ' + num(MU, 1) + (k ? ' \\qquad \\bar{x} = ' + num(avg(id.slice(0, k).map(i => SCHOOL[i])), 1) : '') + '$<br>' + (k < s.n ? k + ' of ' + s.n + ' students chosen.' : 'In real life, you would only know $\\bar{x}$.');
    },
    controls: [{ type: 'choice', label: 'Sample size', options: [5, 20, 80].map(n => ({ t: String(n), from: s => ({ n, g: 0 }), to: { g: 1 }, ms: 1400, on: s => s.n === n })) }, again('New sample', 1400)],
    anim: { dur: 4500, at(s, t) { s.r = 1; s.n = 20; s.g = clamp((t - .1) / .75, 0, 1); } },
    tip: 'Press "New sample" several times with 5 students, and then with 80.'
  });

  const pairs = memo((seed, n) => { const r = dice(300 + seed + n), a = [], b = []; for (let i = 0; i < 24; i++) { let u = 0, v = 0; for (let j = 0; j < n; j++) { u += travel(r); v += near(r); } a.push(u / n); b.push(v / n); } return [a, b]; });
  add('bias', {
    aria: 'Two rows of dots on a time axis. Each dot is the mean of one sample. The random samples lie around the population mean of 22 minutes. The samples from the dormitory lie at 10 minutes.',
    view: { w: 500, h: 250 }, max: 620,
    state: { r: 1, n: 50, g: 0 },
    base: p => rect(12, 14, 476, 88, '#FBF6EC', ' rx="8"') + rect(12, 112, 476, 88, '#FBF6EC', ' rx="8"') + axis(v => 40 + 10.5 * v, 212, 0, 40, 10) + line([271, 14], [271, 212], C.orange, 2.4, ' stroke-dasharray="6 5"') + p.label([271, 24], '\u03BC = 22', C.orange, { size: 14 }) + p.label([412, 30], 'random samples', C.maroon, { size: 13 }) + p.label([412, 128], 'dormitory only', C.gold, { size: 13 }),
    draw(s, p) {
      const q = pairs(Math.round(s.r), s.n), k = Math.round(24 * s.g), X = v => 40 + 10.5 * v; let o = '';
      for (let i = 0; i < k; i++) { const dy = 34 + 9 * (i * 5 % 7); o += circ(X(q[0][i]), 6 + dy, 5, C.maroon, ' fill-opacity=".75"') + circ(X(q[1][i]), 104 + dy, 5, C.fill, ' stroke="' + C.gold + '" fill-opacity=".8"'); }
      return o;
    },
    read(s) {
      const q = pairs(Math.round(s.r), s.n), k = Math.round(24 * s.g);
      return (k ? '$\\text{random: about } ' + num(avg(q[0].slice(0, k)), 1) + ' \\qquad \\text{dormitory: about } ' + num(avg(q[1].slice(0, k)), 1) + '$' : '&nbsp;') + '<br>Each dot is the mean of one sample of ' + s.n + ' students.';
    },
    controls: [{ type: 'choice', label: 'Sample size', options: [10, 50, 400].map(n => ({ t: String(n), from: () => ({ n, g: 0 }), to: { g: 1 }, ms: 1200, on: s => s.n === n })) }, again('New samples', 1200)],
    anim: { dur: 4500, at(s, t) { s.r = 1; s.n = 50; s.g = clamp((t - .1) / .75, 0, 1); } },
    tip: 'Choose 400. Which row moves closer to $\\mu$?'
  });

  /* ---------- 12.2 ---------- */
  add('sixteen', {
    aria: 'On the left, a table with the 16 possible samples of two values and their means. On the right, bars that show how often each mean appears.',
    view: { w: 500, h: 240 }, max: 620,
    state: { m: 5 },
    base: p => p.label([132, 10], 'second value', C.axis, { size: 12 }) + p.label([370, 220], 'sample mean', C.axis, { size: 12 }) + '<text transform="translate(16 126) rotate(-90)" text-anchor="middle" font-size="12" font-weight="600" fill="' + C.axis + '">first value</text>' + line([256, 192], [484, 192], C.axis, 1.5),
    draw(s, p) {
      const m = Math.round(s.m); let o = '';
      for (let i = 0; i < 4; i++) {
        o += text(72 + 44 * i, 38, 2 + 2 * i, C.axis, 14) + text(36, 73 + 44 * i, 2 + 2 * i, C.axis, 14);
        for (let j = 0; j < 4; j++) { const v = 2 + i + j, on = v === m; o += rect(52 + 44 * j, 48 + 44 * i, 40, 40, on ? C.maroon : '#FBF6EC', ' rx="6" stroke="' + (on ? C.maroon : C.line) + '"') + text(72 + 44 * j, 74 + 44 * i, v, on ? '#fff' : C.ink, 17); }
      }
      for (let v = 2; v <= 8; v++) { const c = 4 - Math.abs(v - 5), x = 274 + 32 * (v - 2); for (let i = 0; i < c; i++) o += rect(x - 13, 192 - 34 * (i + 1), 26, 31, v === m ? C.maroon : C.shade, ' rx="4"'); o += text(x, 210, v, v === m ? C.maroon : C.axis, 14); }
      return o;
    },
    read(s) {
      const m = Math.round(s.m), c = 4 - Math.abs(m - 5);
      return '$P(\\bar{X} = ' + m + ') = \\frac{' + c + '}{16} = ' + num(c / 16, 4) + '$<br>' + (c === 1 ? 'Only 1 sample has this mean.' : c + ' of the 16 samples have this mean.');
    },
    controls: [{ type: 'range', key: 'm', label: 'Sample mean', min: 2, max: 8, step: 1, fmt: v => String(Math.round(v)) }],
    anim: { dur: 5500, at(s, t) { s.m = t < .84 ? 2 + Math.min(6, Math.floor(t / .12)) : 5; } },
    tip: 'How many samples have a mean that is at most 1 away from $\\mu = 5$?'
  });

  const many = memo((seed, n) => { const r = dice(700 + seed + n), q = []; for (let i = 0; i < 300; i++) { let u = 0; for (let j = 0; j < n; j++) u += travel(r); q.push(u / n); } return q; });
  const crowd = x => .6 * bell(x, 10, 3) + .4 * bell(x, 40, 6);
  add('means', {
    aria: 'The upper chart shows the travel times of single students, with one hill near 10 minutes and one near 40 minutes. The lower chart stacks one block for the mean of each random sample. The blocks form one narrow hill at 22 minutes.',
    view: { w: 500, h: 322 }, max: 620,
    state: { r: 1, n: 25, g: 0 },
    base(p) {
      const X = v => 34 + 7.2 * v, Y = y => 116 - 1050 * y; let d = 'M' + X(0) + ' 116'; for (let x = 0; x <= 60; x++) d += 'L' + f1(X(x)) + ' ' + f1(Y(crowd(x))); d += 'L' + X(60) + ' 116Z';
      return '<path d="' + d + '" fill="' + C.shade + '" fill-opacity=".6" stroke="' + C.orange + '" stroke-width="2"/>' + axis(X, 116, 0, 60, 10) + axis(X, 288, 0, 60, 10) + line([X(22), 20], [X(22), 288], C.orange, 1.8, ' stroke-dasharray="5 5"') + p.label([X(22), 12], '\u03BC = 22', C.orange, { size: 13 }) + p.label([420, 26], 'single students', C.orange, { size: 13 }) + p.label([420, 166], 'means of samples', C.maroon, { size: 13 }) + p.label([250, 311], 'minutes', C.axis, { size: 12 });
    },
    draw(s) {
      const q = many(Math.round(s.r), s.n), k = Math.round(s.g * 300), X = v => 34 + 7.2 * v, full = {}, up = {}; let o = '', top = 1;
      q.forEach(v => { const b = Math.floor(v * 2); full[b] = (full[b] || 0) + 1; top = Math.max(top, full[b]); });
      const h = Math.min(9, 124 / top);
      for (let i = 0; i < k; i++) { const b = Math.floor(q[i] * 2); up[b] = (up[b] || 0) + 1; o += rect(X(b / 2) + .2, 288 - h * up[b], 3.3, h > 3 ? h - .6 : h, C.maroon); }
      return o;
    },
    read(s) {
      const k = Math.round(s.g * 300), q = many(Math.round(s.r), s.n).slice(0, k), m = k ? avg(q) : 0, sd = k > 1 ? Math.sqrt(q.reduce((u, v) => u + (v - m) * (v - m), 0) / (k - 1)) : 0;
      return '$\\text{SE} = \\frac{' + num(SIGMA, 1) + '}{\\sqrt{' + s.n + '}} \\approx ' + num(SIGMA / Math.sqrt(s.n), 2) + (k > 20 ? ' \\qquad \\text{std of the blocks: } ' + num(sd, 2) : '') + '$<br>' + k + ' samples of ' + s.n + ' students.';
    },
    controls: [{ type: 'choice', label: 'Sample size', options: [4, 25, 100].map(n => ({ t: String(n), from: () => ({ n, g: 0 }), to: { g: 1 }, ms: 2200, on: s => s.n === n })) }, again('New samples', 2200)],
    anim: { dur: 6000, at(s, t) { s.r = 1; s.n = 25; s.g = clamp((t - .08) / .8, 0, 1); } },
    tip: 'Compare 25 and 100. How much narrower is the hill?'
  });

  add('se-curve', {
    aria: 'The standard error 15 divided by the square root of n, for n up to 400. Two points show a sample size and four times that size. The second point is half as high.',
    view: { w: 480, h: 270 }, max: 600,
    state: { n: 25 },
    base(p) {
      const X = v => 48 + v, Y = v => 224 - 26 * v; let o = '';
      for (let v = 0; v <= 8; v += 2) o += line([48, Y(v)], [456, Y(v)], C.grid, 1.2) + text(34, Y(v) + 4, v, C.axis, 12);
      return o + axis(X, 224, 0, 400, 50) + line([48, 14], [48, 224], C.axis, 1.5) + curve(v => 15 / Math.sqrt(v), 3.5, 400, X, Y, C.maroon, 3) + p.label([252, 256], 'sample size n', C.axis, { size: 12 }) + p.label([110, 10], 'standard error', C.maroon, { size: 13 });
    },
    draw(s, p) {
      const X = v => 48 + v, Y = v => 224 - 26 * v, n = Math.round(s.n);
      return [[n, C.orange], [4 * n, C.gold]].map(q => { const e = 15 / Math.sqrt(q[0]), a = [X(q[0]), Y(e)]; return line([48, a[1]], a, q[1], 1.8, ' stroke-dasharray="5 4"') + line([a[0], 224], a, q[1], 1.8, ' stroke-dasharray="5 4"') + p.dot(a, { r: 6 }) + p.label([a[0] + 24, a[1] - 15], txt(e, 2), q[1], { size: 15 }); }).join('');
    },
    read(s) {
      const n = Math.round(s.n), e = v => { const r = Math.sqrt(v); return '\\frac{15}{\\sqrt{' + v + '}} ' + about(15 / r, 2); };
      return '$n = ' + n + '\\text{: } ' + e(n) + ' \\qquad n = ' + 4 * n + '\\text{: } ' + e(4 * n) + '$<br>Four times the data, half the error.';
    },
    controls: [{ type: 'range', key: 'n', label: '$n$', min: 5, max: 100, step: 1, fmt: v => String(Math.round(v)) }],
    anim: { dur: 5500, at(s, t) { s.n = Math.round(keys(t, [[0, 5], [.1, 5], [.6, 100], [.7, 100], [.95, 25], [1, 25]])); } },
    tip: 'Which $n$ gives a standard error of 1.5?'
  });

  /* ---------- 12.3 ---------- */
  const RUN = { coin: { t: 'Coin', mu: .5, sd: .5, lo: 0, hi: 1, st: .25, one: r => r() < .5 ? 1 : 0 }, die: { t: 'Die', mu: 3.5, sd: Math.sqrt(35 / 12), lo: 1, hi: 6, st: 1, one: r => 1 + Math.floor(r() * 6) }, heads: { t: '10 heads first', mu: .5, sd: .5, lo: 0, hi: 1, st: .25, one: (r, i) => i < 10 ? 1 : r() < .5 ? 1 : 0 } };
  const walk = memo((k, seed) => { const r = dice(40 + seed), q = []; let u = 0; for (let i = 0; i < 1000; i++) { u += RUN[k].one(r, i); q.push(u / (i + 1)); } return q; });
  add('running', {
    aria: 'A line that shows the average after each of 1,000 tries. It jumps at the start and then stays close to the expected value, which is a dashed line.',
    view: { w: 500, h: 270 }, max: 640,
    state: { k: 'die', r: 1, g: 0 },
    base: p => p.label([254, 258], 'number of tries', C.axis, { size: 12 }),
    draw(s, p) {
      const q = RUN[s.k], a = walk(s.k, Math.round(s.r)), X = v => 46 + .43 * v, Y = v => 220 - 196 * (v - q.lo) / (q.hi - q.lo), n = Math.max(1, Math.round(s.g * 1000)); let o = '', up = '', dn = '', d = '';
      for (let v = q.lo; v <= q.hi + 1e-9; v += q.st) o += line([46, Y(v)], [476, Y(v)], C.grid, 1.2) + text(28, Y(v) + 4, txt(v), C.axis, 12);
      for (let i = 1; i <= 1000; i += i < 40 ? 1 : 10) { const e = 2 * q.sd / Math.sqrt(i); up += (up ? 'L' : 'M') + f1(X(i)) + ' ' + f1(Y(Math.min(q.hi, q.mu + e))); dn = 'L' + f1(X(i)) + ' ' + f1(Y(Math.max(q.lo, q.mu - e))) + dn; }
      o += '<path d="' + up + dn + 'Z" fill="' + C.fill + '" fill-opacity=".2"/>' + axis(X, 220, 0, 1000, 200) + line([46, Y(q.mu)], [476, Y(q.mu)], C.orange, 1.8, ' stroke-dasharray="6 5"');
      for (let i = 0; i < n; i += i < 200 ? 1 : 2) d += (i ? 'L' : 'M') + f1(X(i + 1)) + ' ' + f1(Y(a[i]));
      return o + '<path d="' + d + '" fill="none" stroke="' + C.maroon + '" stroke-width="2.2" stroke-linejoin="round"/>' + p.dot([X(n), Y(a[n - 1])], { r: 5 });
    },
    read(s) {
      const q = RUN[s.k], a = walk(s.k, Math.round(s.r)), n = Math.max(1, Math.round(s.g * 1000));
      return '$n = ' + n + ' \\qquad \\bar{x} ' + about(a[n - 1], 3) + ' \\qquad \\mu = ' + num(q.mu, 1) + '$<br>' + (s.k === 'die' ? 'Average of all rolls so far.' : s.k === 'coin' ? 'Share of heads so far.' : 'The first 10 flips are all heads. After that, the coin is fair.');
    },
    controls: [{ type: 'choice', label: 'Experiment', options: Object.keys(RUN).map(k => ({ t: RUN[k].t, from: () => ({ k, g: 0 }), to: { g: 1 }, ms: 4000, on: s => s.k === k })) }, again('New run', 4000), { type: 'range', key: 'g', label: 'Tries', min: .001, max: 1, step: .001, fmt: v => String(Math.max(1, Math.round(1000 * v))) }],
    anim: { dur: 7000, at(s, t) { s.k = 'die'; s.r = 1; s.g = Math.pow(clamp(t / .92, 0, 1), 2); } },
    tip: 'Choose "10 heads first". Does the coin pay the heads back?'
  });

  const binoms = memo((n, p) => { const l = [0]; for (let i = 1; i <= n; i++) l.push(l[i - 1] + Math.log(i)); const q = []; for (let k = 0; k <= n; k++) q.push(Math.exp(l[n] - l[k] - l[n - k] + k * Math.log(p) + (n - k) * Math.log(1 - p))); return q; });
  add('squeeze', {
    aria: 'Bars for the share of heads in n flips, from 0 to 1. The bars within the distance d of one half are dark. For large n almost all bars are inside.',
    view: { w: 500, h: 240 }, max: 620,
    state: { n: 100, d: .1 },
    base: none,
    draw(s, p) {
      const n = Math.round(s.n), q = binoms(n, .5), top = Math.max.apply(null, q), X = v => 40 + 420 * v, W = Math.max(.7, 420 / n * .84); let o = rect(X(.5 - s.d), 14, 840 * s.d, 186, C.fill, ' fill-opacity=".18"');
      q.forEach((v, k) => { if (v / top > .002) o += rect(X(k / n) - W / 2, 200 - 172 * v / top, W, 172 * v / top, Math.abs(k / n - .5) <= s.d + 1e-9 ? C.maroon : C.shade); });
      [-1, 1].forEach(e => { o += line([X(.5 + e * s.d), 14], [X(.5 + e * s.d), 200], C.gold, 1.8, ' stroke-dasharray="5 5"'); });
      return o + axis(X, 200, 0, 1, .1) + p.label([250, 228], 'share of heads', C.axis, { size: 12 });
    },
    read(s) {
      const n = Math.round(s.n), v = binoms(n, .5).reduce((u, w, k) => u + (Math.abs(k / n - .5) <= s.d + 1e-9 ? w : 0), 0);
      return '$P(' + num(.5 - s.d, 2) + ' \\le \\text{share} \\le ' + num(.5 + s.d, 2) + ') ' + (v > .9995 ? '> 0.999' : '\\approx ' + num(v, 3)) + '$<br>' + n + ' flips of a fair coin.';
    },
    controls: [{ type: 'choice', label: 'Flips', options: [10, 50, 100, 500, 1000].map(n => ({ t: String(n), to: s => ({ n }), ms: 40, on: s => Math.round(s.n) === n })) }, { type: 'range', key: 'd', label: 'Distance $d$', min: .01, max: .3, step: .01, fmt: v => txt(v, 2) }],
    anim: { dur: 6500, at(s, t) { s.d = .1; s.n = t < .2 ? 10 : t < .4 ? 50 : t < .6 ? 100 : t < .8 ? 500 : t < .96 ? 1000 : 100; } },
    tip: 'Set $d$ to 0.03. How many flips do you need to get above 0.9?'
  });

  /* ---------- 12.4 ---------- */
  const sums = memo(n => { let q = [1]; for (let i = 0; i < n; i++) { const r = Array(q.length + 5).fill(0); q.forEach((v, j) => { for (let k = 0; k < 6; k++) r[j + k] += v / 6; }); q = r; } return q; });
  add('dice-sum', {
    aria: 'Bars for the sum of several dice. One die gives a flat row of bars, two dice a triangle, and more dice a bell. A curve shows the Normal density with the same mean and variance.',
    view: { w: 500, h: 236 }, max: 620,
    state: { n: 5 },
    base: none,
    draw(s, p) {
      const n = Math.round(s.n), q = sums(n), m = 3.5 * n, sd = Math.sqrt(n * 35 / 12), W = Math.min(56, 440 / q.length), X = v => 250 + W * (v - m), top = Math.max(q.reduce((u, v) => Math.max(u, v), 0), bell(m, m, sd)), Y = v => 196 - 168 * v / top, st = q.length > 40 ? 5 : q.length > 22 ? 3 : 1; let o = '';
      q.forEach((v, i) => { o += rect(X(n + i) - W * .43, Y(v), W * .86, 196 - Y(v), C.shade, ' stroke="' + C.orange + '" stroke-width=".8"') + (i % st ? '' : text(X(n + i), 213, n + i, C.axis, 12)); });
      return o + line([24, 196], [476, 196], C.axis, 1.5) + curve(x => bell(x, m, sd), m - 226 / W, m + 226 / W, X, Y, C.maroon, 2.6) + p.label([250, 228], n === 1 ? 'result of one die' : 'sum of ' + n + ' dice', C.axis, { size: 12 });
    },
    read(s) { const n = Math.round(s.n); return '$n\\mu = ' + num(3.5 * n, 1) + ' \\qquad \\sigma\\sqrt{n} \\approx ' + num(Math.sqrt(n * 35 / 12), 2) + '$<br>' + (n === 1 ? 'One die: all numbers are equally likely.' : n === 2 ? 'Two dice: a triangle.' : n < 5 ? 'The corners become round.' : 'The bars follow the bell.'); },
    controls: [{ type: 'range', key: 'n', label: 'Number of dice', min: 1, max: 10, step: 1, fmt: v => String(Math.round(v)) }],
    anim: { dur: 6000, at(s, t) { s.n = Math.min(5, 1 + Math.floor(t / .2)); } },
    tip: 'From how many dice on can you no longer see a difference?'
  });

  const POP = { flat: { t: 'Flat', mu: .5, sd: Math.sqrt(1 / 12), one: r => r() }, two: { t: 'Two hills', mu: 22, sd: SIGMA, one: travel }, skew: { t: 'Waiting times', mu: 1, sd: 1, one: r => -Math.log(1 - r()) } };
  // 12,000 sample means in standard errors, sorted into bars of width 0.25
  const hist = memo((k, n) => { const r = dice(17 + n), q = POP[k], b = Array(36).fill(0), se = q.sd / Math.sqrt(n); let far = 0; for (let i = 0; i < 12000; i++) { let u = 0; for (let j = 0; j < n; j++) u += q.one(r); const z = (u / n - q.mu) / se, c = Math.floor((z + 4) * 4); if (c >= 0 && c < 36) b[c]++; if (z > 2) far++; } return { b: b.map(v => v / 3000), far: far / 12000 }; });
  add('clt', {
    aria: 'A histogram of many sample means, measured in standard errors from the population mean, together with the standard Normal curve. For large samples the histogram follows the curve.',
    view: { w: 500, h: 256 }, max: 620,
    state: { k: 'skew', n: 30 },
    base: none,
    draw(s, p) {
      const h = hist(s.k, s.n), X = z => 230 + 46 * z, top = Math.max(.46, Math.max.apply(null, h.b)), Y = v => 210 - 188 * v / top; let o = '';
      h.b.forEach((v, i) => { const z = -4 + i / 4; o += rect(X(z) + .5, Y(v), 10.5, 210 - Y(v), C.shade, ' stroke="' + C.orange + '" stroke-width=".7"'); });
      return o + axis(X, 210, -4, 5, 1, v => v ? (v > 0 ? '+' : '\u2212') + Math.abs(v) : '\u03BC') + curve(z => bell(z, 0, 1), -4.4, 5.4, X, Y, C.maroon, 2.8) + p.label([250, 246], 'distance from \u03BC in standard errors', C.axis, { size: 12 });
    },
    read(s) { return '$n = ' + s.n + ' \\qquad \\text{share above } \\mu + 2\\,\\text{SE: } ' + num(hist(s.k, s.n).far, 3) + '$<br>' + (s.n === 1 ? 'Samples of size 1: this is the population itself.' : 'The Normal curve says 0.023.'); },
    controls: [
      { type: 'choice', label: 'Population', options: Object.keys(POP).map(k => ({ t: POP[k].t, to: { k }, ms: 40, on: s => s.k === k })) },
      { type: 'choice', label: 'Sample size', options: [1, 2, 5, 30, 100].map(n => ({ t: String(n), to: s => ({ n }), ms: 40, on: s => s.n === n })) }],
    anim: { dur: 6500, at(s, t) { s.k = 'skew'; s.n = t < .25 ? 1 : t < .45 ? 2 : t < .68 ? 5 : 30; } },
    tip: 'Start with $n = 1$ for each population. Which one becomes a bell first?'
  });

  add('binom-normal', {
    aria: 'Bars of a Binomial distribution and the Normal curve with the same mean and variance.',
    view: { w: 500, h: 244 }, max: 620,
    state: { n: 50, p: .3 },
    base: none,
    draw(s, p) {
      const n = Math.round(s.n), q = binoms(n, s.p), m = n * s.p, sd = Math.sqrt(m * (1 - s.p)), a = Math.max(0, Math.floor(m - 5 * sd)), b = Math.min(n, Math.ceil(m + 5 * sd)), W = Math.min(44, 432 / (b - a + 1)), x0 = 250 - W * (b - a) / 2, X = v => x0 + W * (v - a), top = Math.max(Math.max.apply(null, q), bell(m, m, sd)), Y = v => 200 - 172 * v / top, st = [1, 2, 5, 10, 20].find(v => v * W > 24); let o = '';
      for (let k = a; k <= b; k++) o += rect(X(k) - W * .43, Y(q[k]), W * .86, 200 - Y(q[k]), C.shade, ' stroke="' + C.orange + '" stroke-width=".7"') + (k % st ? '' : text(X(k), 217, k, C.axis, 12));
      return o + line([20, 200], [480, 200], C.axis, 1.5) + curve(x => bell(x, m, sd), a - (x0 - 20) / W, b + (x0 - 20) / W, X, Y, C.maroon, 2.6) + p.label([250, 236], 'number of successes', C.axis, { size: 12 });
    },
    read(s) {
      const n = Math.round(s.n), a = n * s.p, b = n * (1 - s.p), ok = a >= 10 - 1e-9 && b >= 10 - 1e-9;
      return '$np = ' + num(a, 2) + ' \\qquad n(1 - p) = ' + num(b, 2) + '$<br>' + (ok ? 'Both are at least 10, so the bell fits well.' : 'One of them is below 10, so be careful with the bell.');
    },
    controls: [{ type: 'range', key: 'n', label: '$n$', min: 5, max: 200, step: 5, fmt: v => String(Math.round(v)) }, { type: 'range', key: 'p', label: '$p$', min: .05, max: .95, step: .05, fmt: v => txt(v, 2) }],
    anim: { dur: 6500, at(s, t) { s.n = snap(keys(t, [[0, 10], [.1, 10], [.5, 150], [.6, 150], [.92, 50], [1, 50]]), 5); s.p = snap(keys(t, [[0, .1], [.3, .1], [.6, .3], [1, .3]]), .05); } },
    tip: 'Set $p$ to 0.05. How large must $n$ be before the bars look like a bell?'
  });
})();
