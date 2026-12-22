/* Week 10 figures: counting (10.1), probability rules (10.2), conditional probability (10.3), Bayes' theorem (10.4) */
(function () {
  'use strict';
  const { add, C, seg, clamp, lerp, keys, snap, num, txt } = MFIG;

  const f1 = v => v.toFixed(1);
  const rect = (x, y, w, h, c, e) => w <= 0 || h <= 0 ? '' : '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(h) + '" fill="' + c + '"' + (e || '') + '/>';
  const seg2 = (a, b, c, w, e) => '<path d="M' + f1(a[0]) + ' ' + f1(a[1]) + 'L' + f1(b[0]) + ' ' + f1(b[1]) + '" stroke="' + c + '" stroke-width="' + w + '" stroke-linecap="round"' + (e || '') + '/>';
  const circ = (x, y, r, c, e) => '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + f1(r) + '" fill="' + c + '"' + (e || '') + '/>';
  const about = (v, d) => (Math.abs(v - +(+v).toFixed(d)) < 1e-9 ? '= ' : '\\approx ') + num(v, d);
  const none = () => '';

  /* ---------- 10.1 ---------- */
  const COL = [40, 160, 290, 420], TINT = [C.maroon, C.orange, C.gold];
  add('choices', {
    aria: 'A tree that grows from left to right. The start splits into one branch for each option of step 1, each of these splits for step 2, and each of those for step 3.',
    view: { w: 460, h: 300 }, max: 560,
    state: { a: 3, b: 2, c: 2, g: 0 },
    base: p => p.label([100, 14], 'step 1', C.maroon, { size: 13 }) + p.label([225, 14], 'step 2', C.orange, { size: 13 }) + p.label([355, 14], 'step 3', C.gold, { size: 13 }),
    draw(s) {
      const n = [s.a, s.b, s.c].map(Math.round), all = n[0] * n[1] * n[2], y = (k, m) => 34 + 252 * (k + .5) / m;
      let line = '', dots = '';
      const level = (k, from, to, c) => {           // branches of step k, grown from left to right
        const t = clamp(s.g - k, 0, 1); if (t <= 0) return;
        for (let i = 0; i < to; i++) {
          const A = [COL[k], k ? y(Math.floor(i / (to / from)), from) : 160], B = [COL[k + 1], y(i, to)];
          line += seg2(A, [lerp(A[0], B[0], t), lerp(A[1], B[1], t)], c, all > 24 ? 1.6 : 2.4);
          if (t >= 1) dots += circ(B[0], B[1], k === 2 ? (all > 24 ? 3.2 : 5) : 6, c);
        }
      };
      level(0, 1, n[0], TINT[0]); level(1, n[0], n[0] * n[1], TINT[1]); level(2, n[0] * n[1], all, TINT[2]);
      return line + dots + circ(COL[0], 160, 7, C.ink);
    },
    read(s) {
      const n = [s.a, s.b, s.c].map(Math.round), k = Math.floor(s.g + .001), part = n.slice(0, k);
      return k < 1 ? 'Start with one point.<br>&nbsp;' : '$' + (k > 1 ? part.join(' \\cdot ') + ' = ' : '') + part.reduce((u, v) => u * v, 1) + '$ ' + (k < 3 ? 'after step ' + k : 'results') + '<br>' + (k < 3 ? 'Every branch splits again.' : 'Each result is one path from left to right.');
    },
    controls: ['a', 'b', 'c'].map((k, i) => ({ type: 'range', key: k, label: 'Options in step ' + (i + 1), min: 1, max: 4, step: 1, fmt: v => String(Math.round(v)), go: () => ({ from: { g: 3 }, to: { g: 3 }, ms: 1 }) })),
    anim: { dur: 5500, at(s, t) { s.a = 3; s.b = 2; s.c = 2; s.g = keys(t, [[0, 0], [.22, 1], [.34, 1], [.56, 2], [.66, 2], [.92, 3], [1, 3]]); } },
    tip: 'Change one step. The number of results is always the product.'
  });

  // All r-lists of the first n letters, sorted into one column per group
  function lists(n, r) {
    const L = 'ABCDE'.slice(0, n).split(''), out = [];
    const pick = (from, k) => k === 0 ? [[]] : from.flatMap((x, i) => pick(from.slice(i + 1), k - 1).map(q => [x].concat(q)));
    const perm = q => q.length < 2 ? [q] : q.flatMap((x, i) => perm(q.filter((_, j) => j !== i)).map(z => [x].concat(z)));
    pick(L, r).forEach(g => out.push(perm(g).map(q => q.join(''))));
    return out;
  }
  const CASES = { '4,2': lists(4, 2), '4,3': lists(4, 3), '5,2': lists(5, 2), '5,3': lists(5, 3) };
  const fact = k => k < 2 ? 1 : k * fact(k - 1);
  add('lists-groups', {
    aria: 'All ordered lists of letters, sorted into columns. Each column holds the same letters in every order. When counting groups, each column collapses into one card.',
    view: { w: 500, h: 236 }, max: 620,
    state: { key: '4,2', m: 0 },
    base: none,
    draw(s, p) {
      const q = CASES[s.key], w = Math.min(74, 476 / q.length), h = Math.min(34, 190 / q[0].length), x0 = 250 - w * q.length / 2, y0 = 118 - h * q[0].length / 2;
      let o = '';
      q.forEach((g, i) => {
        const x = x0 + i * w, mid = 118 - h / 2;
        for (let j = g.length - 1; j >= 0; j--) {
          const y = lerp(y0 + j * h, mid, s.m), fade = j ? 1 - s.m : 1, big = lerp(1, 1.25, j ? 0 : s.m), size = Math.min(w * .4, h * .62, 17) * big;
          o += '<g opacity="' + fade.toFixed(3) + '">' + rect(x + 2, y + 1.5, w - 4, h - 3, j ? '#FBEBDD' : '#F3DDB0', ' rx="5" stroke="' + (j ? C.shade : C.fill) + '" stroke-width="1.3"')
            + '<text x="' + f1(x + w / 2) + '" y="' + f1(y + h / 2 + size * .35) + '" text-anchor="middle" font-size="' + f1(size) + '" font-weight="600" fill="' + (j ? C.orange : C.maroon) + '">' + g[j] + '</text></g>';
        }
      });
      return o;
    },
    read(s) {
      const [n, r] = s.key.split(',').map(Number), q = CASES[s.key], P = q.length * q[0].length;
      return '$\\text{lists: } P(' + n + ', ' + r + ') = ' + P + ' \\qquad \\text{orders of one group: } ' + r + '! = ' + fact(r) + '$<br>' + (s.m > .5 ? '$\\text{groups: } \\frac{' + P + '}{' + fact(r) + '} = ' + q.length + '$' : 'Each column is one group, written in every order.');
    },
    controls: [
      { type: 'choice', label: 'Choose', options: Object.keys(CASES).map(k => ({ t: k[2] + ' of ' + k[0], from: { m: 0 }, to: { key: k, m: 0 }, ms: 60, on: s => s.key === k })) },
      { type: 'choice', label: 'Count', options: [['Ordered lists', 0], ['Groups', 1]].map(q => ({ t: q[0], to: { m: q[1] }, ms: 900, on: s => Math.abs(s.m - q[1]) < .01 })) }],
    anim: { dur: 6000, at(s, t) { s.key = '4,2'; s.m = keys(t, [[0, 0], [.4, 0], [.68, 1], [1, 1]]); } },
    tip: 'Try 3 of 5. How many lists collapse into one group?'
  });

  /* ---------- 10.2 ---------- */
  const EVENTS = { sum: (a, b, k) => a + b === k, dbl: (a, b) => a === b, six: (a, b) => a === 6 || b === 6, more: (a, b) => b > a };
  add('dice-grid', {
    aria: 'A six by six table of the outcomes of a red and a white die. The outcomes in the chosen event are filled.',
    view: { w: 420, h: 316 }, max: 500,
    state: { e: 'sum', k: 2 },
    base(p) {
      let o = '<g font-size="15" font-weight="600">';
      for (let i = 1; i <= 6; i++) o += '<text x="' + (92 + i * 44) + '" y="40" text-anchor="middle" fill="' + C.axis + '">' + i + '</text><text x="100" y="' + (27 + i * 42 + 5) + '" text-anchor="middle" fill="' + C.maroon + '">' + i + '</text>';
      return o + '</g>' + p.label([246, 14], 'white die', C.axis, { size: 13 }) + p.label([46, 174], 'red die', C.maroon, { size: 13 });
    },
    draw(s) {
      const k = Math.round(s.k); let o = '';
      for (let a = 1; a <= 6; a++) for (let b = 1; b <= 6; b++) {
        const on = EVENTS[s.e](a, b, k), x = 92 + b * 44, y = 27 + a * 42;
        o += rect(x - 20, y - 19, 40, 38, on ? C.fill : '#FBF6EC', ' rx="6" stroke="' + (on ? C.ink : C.line) + '" stroke-width="' + (on ? 1.6 : 1) + '"')
          + '<text x="' + x + '" y="' + (y + 5) + '" text-anchor="middle" font-size="14" font-weight="' + (on ? 700 : 400) + '" fill="' + (on ? C.ink : C.axis) + '">' + (a + b) + '</text>';
      }
      return o;
    },
    read(s) {
      const k = Math.round(s.k); let n = 0;
      for (let a = 1; a <= 6; a++) for (let b = 1; b <= 6; b++) n += EVENTS[s.e](a, b, k);
      const name = { sum: 'sum is ' + k, dbl: 'double', six: 'at least one 6', more: 'white is higher' }[s.e];
      return '$P(\\text{' + name + '}) = \\frac{' + n + '}{36} ' + about(n / 36, 3) + '$<br>The number in each box is the sum of the two dice.';
    },
    controls: [
      { type: 'choice', label: 'Event', options: [['Sum', 'sum'], ['Double', 'dbl'], ['At least one 6', 'six'], ['White is higher', 'more']].map(q => ({ t: q[0], to: { e: q[1] }, ms: 40, on: s => s.e === q[1] })) },
      { type: 'range', key: 'k', label: 'Sum', min: 2, max: 12, step: 1, fmt: v => String(Math.round(v)), when: s => s.e === 'sum' }],
    anim: { dur: 7000, at(s, t) { s.e = 'sum'; s.k = Math.round(t < .72 ? lerp(2, 12, t / .72) : lerp(12, 7, clamp((t - .76) / .18, 0, 1))); } },
    tip: 'Which sum is the most likely? Which two are the least likely?'
  });

  // Repeatable flips: a small random number generator, started from the series number
  const FL = 600, runs = {};
  function run(seed, pr) {
    const id = seed + '|' + pr;
    if (runs[id]) return runs[id];
    let z = (seed * 7919 + 12345) >>> 0, h = 0; const r = [];
    for (let i = 1; i <= FL; i++) {
      z = (z + 0x6D2B79F5) >>> 0; let q = z; q = Math.imul(q ^ (q >>> 15), q | 1); q ^= q + Math.imul(q ^ (q >>> 7), q | 61);
      h += ((q ^ (q >>> 14)) >>> 0) / 4294967296 < pr ? 1 : 0; r.push(h);
    }
    return (runs[id] = r);
  }
  const NX = i => 46 + 436 * i / FL, PY = v => 206 - 180 * v;
  add('long-run', {
    aria: 'The share of heads after each flip, drawn against the number of flips. The line jumps at the start and then stays close to the probability.',
    view: { w: 500, h: 246 }, max: 640,
    state: { n: 1, q: .5, r: 3 },
    base(p) {
      let g = '';
      for (let v = 0; v <= 1.001; v += .25) g += '<path d="M46 ' + PY(v) + 'H482" stroke="' + C.grid + '"/><text x="40" y="' + (PY(v) + 4) + '" text-anchor="end">' + txt(v) + '</text>';
      for (let i = 0; i <= FL; i += 100) g += '<text x="' + NX(i) + '" y="222" text-anchor="middle">' + i + '</text>';
      return '<g font-size="12" fill="' + C.axis + '">' + g + '</g>' + seg2([46, 206], [482, 206], C.axis, 1.5) + seg2([46, 22], [46, 206], C.axis, 1.5) + p.label([104, 14], 'share of heads', C.maroon, { size: 13 }) + p.label([432, 236], 'number of flips', C.axis, { size: 12 });
    },
    draw(s, p) {
      const n = Math.max(1, Math.round(s.n)), h = run(Math.round(s.r), s.q); let d = '';
      for (let i = 0; i < n; i++) d += (i ? 'L' : 'M') + f1(NX(i + 1)) + ' ' + f1(PY(h[i] / (i + 1)));
      return seg2([46, PY(s.q)], [482, PY(s.q)], C.orange, 1.8, ' stroke-dasharray="6 5"') + '<path d="' + d + '" fill="none" stroke="' + C.maroon + '" stroke-width="2.4" stroke-linejoin="round"/>' + p.dot([NX(n), PY(h[n - 1] / n)], { r: 5.5 });
    },
    read(s) {
      const n = Math.max(1, Math.round(s.n)), h = run(Math.round(s.r), s.q)[n - 1];
      return '$\\text{flips: } ' + n + ' \\qquad \\text{heads: } ' + h + ' \\qquad \\text{share: } \\frac{' + h + '}{' + n + '} ' + about(h / n, 3) + '$<br>The dashed line is the probability of heads, ' + num(s.q) + '.';
    },
    controls: [
      { type: 'choice', label: 'Coin', options: [['Fair, 0.5', .5], ['Bent, 0.3', .3]].map(q => ({ t: q[0], from: { q: q[1], n: 1 }, to: { n: FL }, ms: 3000, on: s => s.q === q[1] })) },
      { type: 'choice', label: 'Again', quiet: true, options: [{ t: 'New flips', from: s => ({ r: s.r + 1, n: 1 }), to: { n: FL }, ms: 3000 }] },
      { type: 'range', key: 'n', label: 'Flips', min: 1, max: FL, step: 1, fmt: v => String(Math.round(v)) }],
    anim: { dur: 8000, at(s, t) { s.q = .5; s.r = 3; s.n = Math.round(1 + (FL - 1) * Math.pow(clamp(t / .96, 0, 1), 2)); } },
    tip: 'Press New flips a few times. Which part of the line changes the most?'
  });

  // Two circles with areas in the ratio .5 : .4 and an overlap of the right area
  const K = 34000, RA = Math.sqrt(.5 * K / Math.PI), RB = Math.sqrt(.4 * K / Math.PI);
  const lens = d => {
    if (d >= RA + RB) return 0;
    if (d <= RA - RB) return .4;
    const u = (d * d + RA * RA - RB * RB) / (2 * d), v = d - u;
    return (RA * RA * Math.acos(clamp(u / RA, -1, 1)) + RB * RB * Math.acos(clamp(v / RB, -1, 1)) - d * Math.sqrt(Math.max(0, RA * RA - u * u))) / K;
  };
  const apart = x => { let a = RA - RB, b = RA + RB; for (let i = 0; i < 40; i++) { const m = (a + b) / 2; if (lens(m) > x) a = m; else b = m; } return (a + b) / 2; };
  add('overlap', {
    aria: 'Two circles inside a box. Their areas are the probabilities of A and B. The overlap can be made larger or smaller.',
    view: { w: 460, h: 220 }, max: 540,
    state: { x: 0 },
    base: p => p.label([24, 20], 'S', C.axis, { size: 16 }),
    draw(s, p) {
      const d = apart(s.x), left = 230 - (d + RA + RB) / 2, a = left + RA, b = a + d;
      return circ(a, 112, RA, C.maroon, ' fill-opacity=".25" stroke="' + C.maroon + '" stroke-width="2.6"') + circ(b, 112, RB, C.fill, ' fill-opacity=".38" stroke="' + C.gold + '" stroke-width="2.6"')
        + p.label([a - RA * .72, 34], 'A', C.maroon, { size: 18 }) + (s.x > .395 ? '' : p.label([b + RB * .8, 40], 'B', C.gold, { size: 18 }))
        + (s.x < .46 ? p.label([s.x > .3 ? a - RA + 17 : (a - RA + b - RB) / 2, 112], txt(.5 - s.x), C.maroon, { size: 14 }) : '')
        + (s.x > .06 ? p.label([s.x > .395 ? b : (Math.max(a - RA, b - RB) + a + RA) / 2, 112], txt(s.x), C.ink, { size: 14 }) : '')
        + (s.x < .33 ? p.label([(a + RA + b + RB) / 2, 112], txt(.4 - s.x), C.gold, { size: 14 }) : '') + p.label([420, 202], txt(1 - (.9 - s.x)), C.axis, { size: 14 });
    },
    read(s) {
      const x = snap(s.x, .01);
      return '$P(A \\cup B) = 0.5 + 0.4 - ' + num(x) + ' = ' + num(.9 - x) + '$<br>' + (x < .005 ? 'The events are disjoint, so nothing is counted twice.' : x > .395 ? 'All of $B$ is inside $A$, so $A$ or $B$ is just $A$.' : 'Neither happens with the probability $1 - ' + num(.9 - x) + ' = ' + num(.1 + x) + '$.');
    },
    controls: [{ type: 'range', key: 'x', label: '$P(A \\cap B)$', min: 0, max: .4, step: .01, fmt: v => txt(v, 2) }],
    anim: { dur: 6500, at(s, t) { s.x = snap(keys(t, [[0, 0], [.15, 0], [.55, .4], [.68, .4], [.92, .2], [1, .2]]), .005); } },
    tip: 'Make the overlap 0, and then as large as possible.'
  });

  /* ---------- 10.3 ---------- */
  // 100 students: rows 1 to 6 reviewed (54 passed), rows 7 to 10 did not (24 passed)
  const PEOPLE = []; for (let i = 0; i < 100; i++) PEOPLE.push({ x: i % 10, y: Math.floor(i / 10), rev: i < 60, ok: i < 60 ? i % 10 < 9 : i % 10 < 6 });
  const CONDS = { all: () => true, rev: q => q.rev, not: q => !q.rev, ok: q => q.ok };
  add('condition', {
    aria: 'One hundred dots in ten rows, one for each student. The first six rows are the students who reviewed, the other four those who did not. Filled dots passed and hollow dots failed. Students who do not fit the condition fade away.',
    view: { w: 440, h: 306 }, max: 520,
    state: { c: 'all', was: 'all', k: 1 },
    base: p => p.label([66, 92], 'reviewed', C.maroon, { size: 14 }) + p.label([66, 228], 'did not', C.orange, { size: 14 }) + seg2([16, 170], [424, 170], C.line, 1.5) + circ(178, 292, 5.5, C.maroon) + p.label([214, 287], 'passed', C.axis, { size: 12 }) + circ(268, 292, 5, '#fff', ' stroke="' + C.maroon + '" stroke-width="2"') + p.label([298, 287], 'failed', C.axis, { size: 12 }),
    draw(s) {
      return PEOPLE.map(q => {
        const v = lerp(CONDS[s.was](q) ? 1 : .1, CONDS[s.c](q) ? 1 : .1, s.k), c = q.rev ? C.maroon : C.orange;
        return circ(150 + q.x * 28, 24 + q.y * 25 + (q.y > 5 ? 8 : 0) , q.ok ? 9 : 8, q.ok ? c : '#fff', ' stroke="' + c + '" stroke-width="2" opacity="' + v.toFixed(2) + '"');
      }).join('');
    },
    read(s) {
      const L = PEOPLE.filter(CONDS[s.c]), a = s.c === 'ok' ? L.filter(q => q.rev).length : L.filter(q => q.ok).length;
      const name = { all: '\\text{passed}', rev: '\\text{passed} \\mid \\text{reviewed}', not: '\\text{passed} \\mid \\text{did not review}', ok: '\\text{reviewed} \\mid \\text{passed}' }[s.c];
      return '$P(' + name + ') = \\frac{' + a + '}{' + L.length + '} ' + about(a / L.length, 3) + '$<br>' + (s.c === 'all' ? 'No condition: all 100 students count.' : 'The condition leaves ' + L.length + ' students. Divide by ' + L.length + ', not by 100.');
    },
    controls: [{ type: 'choice', label: 'We know', options: [['Nothing', 'all'], ['Reviewed', 'rev'], ['Did not review', 'not'], ['Passed', 'ok']].map(q => ({ t: q[0], from: s => ({ was: s.c, c: q[1], k: 0 }), to: { k: 1 }, ms: 700, on: s => s.c === q[1] })) }],
    anim: { dur: 8000, at(s, t) {
      const q = ['all', 'not', 'ok', 'rev'], i = Math.min(3, Math.floor(t * 4));
      s.c = q[i]; s.was = q[Math.max(0, i - 1)]; s.k = t >= 1 ? 1 : seg(t * 4 - i, 0, .35);
    } },
    tip: 'Compare "Reviewed" with "Passed". The same 54 dots count, out of a different group.'
  });

  const pc = v => num(100 * v, 2);
  // Two-stage tree: cases on the left, results on the right
  function tree(id, names, start, dur) {
    const A = [40, 146], B = [[196, 78], [196, 214]], D = [[360, 44], [360, 112], [360, 180], [360, 248]];
    add(id, {
      aria: 'A probability tree. The first split is ' + names.b + ' or ' + names.nb + '. Each of them splits into ' + names.a + ' and ' + names.na + '. The numbers on a path are multiplied.',
      view: { w: 500, h: 290 }, max: 620,
      state: Object.assign({ g: 0 }, start),
      base: none,
      draw(s, p) {
        const g1 = clamp(s.g, 0, 1), g2 = clamp(s.g - 1, 0, 1), g3 = clamp(s.g - 2, 0, 1), go = (u, v, t) => [lerp(u[0], v[0], t), lerp(u[1], v[1], t)];
        const pr = [s.b, 1 - s.b], q = [s.u, 1 - s.u, s.v, 1 - s.v]; let o = '';
        [0, 1].forEach(i => { o += seg2(A, go(A, B[i], g1), i ? C.orange : C.maroon, 3); });
        if (g2 > 0) [0, 1, 2, 3].forEach(i => { const hot = i % 2 === 0; o += seg2(B[i >> 1], go(B[i >> 1], D[i], g2), hot ? (i ? C.orange : C.maroon) : C.line, hot ? 3 : 2.4); });
        o += circ(A[0], A[1], 7, C.ink);
        [0, 1].forEach(i => { o += p.label([112, i ? 194 : 98], txt(pr[i], 2), i ? C.orange : C.maroon, { size: 14, o: g1 }) + circ(B[i][0], B[i][1], 7, i ? C.orange : C.maroon, ' opacity="' + g1 + '"') + p.label([B[i][0] - 4, B[i][1] + (i ? 24 : -24)], i ? names.nb : names.b, i ? C.orange : C.maroon, { size: 14, o: g1 }); });
        [0, 1, 2, 3].forEach(i => {
          const hot = i % 2 === 0;
          o += p.label([286, (B[i >> 1][1] + D[i][1]) / 2 + (hot ? -11 : 11)], txt(q[i], 3), hot ? C.ink : C.axis, { size: 13, o: g2 }) + circ(D[i][0], D[i][1], 5.5, hot ? C.fill : '#fff', ' stroke="' + (hot ? C.ink : C.axis) + '" stroke-width="1.4" opacity="' + g2 + '"');
          o += p.label([404, D[i][1]], hot ? names.a : names.na, hot ? C.ink : C.axis, { size: 13, o: g2 });
          if (hot) o += p.label([466, D[i][1]], txt(pr[i >> 1] * q[i], 4), C.maroon, { size: 14, o: g3 });
        });
        return o;
      },
      read(s) {
        const x = s.b * s.u, y = (1 - s.b) * s.v;
        return s.g < 2.5 ? 'Multiply the numbers along each path.<br>&nbsp;' : '$P(\\text{' + names.a + '}) = ' + num(s.b, 2) + ' \\cdot ' + num(s.u, 3) + ' + ' + num(1 - s.b, 2) + ' \\cdot ' + num(s.v, 3) + '$<br>$= ' + num(x, 4) + ' + ' + num(y, 4) + ' = ' + num(x + y, 4) + '$';
      },
      controls: [
        { type: 'range', key: 'b', label: 'Share of ' + names.b, min: .05, max: .95, step: .05, fmt: v => txt(v, 2) },
        { type: 'range', key: 'u', label: names.ulab, min: .01, max: names.top, step: .01, fmt: v => txt(v, 2) },
        { type: 'range', key: 'v', label: names.vlab, min: .01, max: names.top, step: .01, fmt: v => txt(v, 2) }].map(c => Object.assign(c, { go: () => ({ from: { g: 3 }, to: { g: 3 }, ms: 1 }) })),
      anim: { dur, at(s, t) { Object.assign(s, start); s.g = keys(t, [[0, 0], [.25, 1], [.36, 1], [.6, 2], [.7, 2], [.92, 3], [1, 3]]); } },
      tip: names.tip
    });
  }
  tree('prob-tree', { b: 'machine 1', nb: 'machine 2', a: 'faulty', na: 'good', top: .2, ulab: 'Faulty, machine 1', vlab: 'Faulty, machine 2', tip: 'Give both machines the same share of faulty chips. Does it still matter who makes more?' }, { b: .7, u: .02, v: .05 }, 6000);

  add('area-model', {
    aria: 'A square with area 1, cut into a left column for B and a right column for not B. Each column is filled from below up to the probability of A in that case.',
    view: { w: 460, h: 270 }, max: 540,
    state: { b: .4, u: .8, v: .3 },
    base: none,
    draw(s, p) {
      const x = 120, y = 20, n = 220, w = n * s.b, same = Math.abs(s.u - s.v) < .005;
      const col = (a, ww, h, c, o) => rect(a, y + n - n * h, ww, n * h, c, ' fill-opacity="' + o + '" stroke="' + c + '" stroke-width="1.6"');
      return rect(x, y, n, n, '#FBF6EC') + col(x, w, s.u, C.maroon, .38) + col(x + w, n - w, s.v, C.orange, .32) + seg2([x + w, y], [x + w, y + n], C.ink, 1.8) + rect(x, y, n, n, 'none', ' stroke="' + C.ink + '" stroke-width="1.8"')
        + (same ? seg2([x - 8, y + n - n * s.u], [x + n + 8, y + n - n * s.u], C.green, 3) : '')
        + p.label([x + w / 2, 252], 'B', C.maroon, { size: 15 }) + p.label([x + w + (n - w) / 2, 252], 'not B', C.orange, { size: 15 })
        + p.label([x + w / 2, y + n - n * s.u / 2 - 5], txt(s.b * s.u, 3), C.ink, { size: 13 }) + p.label([x + w + (n - w) / 2, y + n - n * s.v / 2 - 5], txt((1 - s.b) * s.v, 3), C.ink, { size: 13 })
        + p.label([62, y + n - n * s.u - 5], 'P(A | B) = ' + txt(s.u, 2), C.maroon, { size: 13 }) + p.label([400, y + n - n * s.v - 5], 'P(A | B\u2032) = ' + txt(s.v, 2), C.orange, { size: 13 });
    },
    read(s) {
      const a = s.b * s.u + (1 - s.b) * s.v, same = Math.abs(s.u - s.v) < .005;
      return '$P(A) ' + about(a, 3) + ' \\qquad P(A \\cap B) ' + about(s.b * s.u, 3) + ' \\qquad P(A) \\cdot P(B) ' + about(a * s.b, 3) + '$<br>' + (same ? '<b>Independent.</b> The two numbers on the right are equal.' : 'Not independent. The two numbers on the right are different.');
    },
    controls: [
      { type: 'range', key: 'b', label: '$P(B)$', min: .1, max: .9, step: .05, fmt: v => txt(v, 2) },
      { type: 'range', key: 'u', label: '$P(A \\mid B)$', min: .05, max: 1, step: .05, fmt: v => txt(v, 2) },
      { type: 'range', key: 'v', label: "$P(A \\mid B')$", min: .05, max: 1, step: .05, fmt: v => txt(v, 2) }],
    anim: { dur: 6500, at(s, t) { s.b = snap(keys(t, [[0, .4], [.62, .4], [.8, .65], [1, .4]]), .01); s.u = snap(keys(t, [[0, .8], [.12, .8], [.5, .5], [1, .5]]), .01); s.v = snap(keys(t, [[0, .3], [.12, .3], [.5, .5], [1, .5]]), .01); } },
    tip: 'Make the two heights different, then equal again.'
  });

  /* ---------- 10.4 ---------- */
  const whole = v => String(Math.round(v)).replace(/\B(?=(\d{3})+$)/g, ',');
  add('bayes-count', {
    aria: 'Two bars. The upper bar is all 10,000 people, split into ill and healthy, with the positive tests filled. The lower bar shows only the people with a positive test, split into ill and healthy.',
    view: { w: 500, h: 236 }, max: 640,
    state: { p: .3, u: .9, v: .05, g: 0 },
    base: none,
    draw(s, p) {
      const x = 20, n = 460, w = n * s.p, tp = s.p * s.u, fp = (1 - s.p) * s.v, m = n * tp / (tp + fp), g = s.g;
      const top = 42, H = 62, h1 = H * s.u, h2 = H * s.v, y2 = 158;
      return rect(x, top, w, H, C.maroon, ' fill-opacity=".16"') + rect(x + w, top, n - w, H, C.orange, ' fill-opacity=".13"')
        + rect(x, top + H - h1, w, h1, C.maroon) + rect(x + w, top + H - h2, n - w, h2, C.orange) + rect(x, top, n, H, 'none', ' stroke="' + C.ink + '" stroke-width="1.4"')
        + p.label([Math.max(48, x + w / 2), 20], 'ill: ' + whole(1e4 * s.p), C.maroon, { size: 14 }) + p.label([Math.max(x + w + (n - w) / 2, 180), 20], 'healthy: ' + whole(1e4 * (1 - s.p)), C.orange, { size: 14 })
        + '<g opacity="' + g.toFixed(2) + '"><path d="M' + f1(x) + ' ' + (top + H + 3) + 'L' + x + ' ' + (y2 - 3) + 'H' + f1(x + m) + 'L' + f1(x + w) + ' ' + (top + H + 3) + 'Z" fill="' + C.maroon + '" fill-opacity=".1"/><path d="M' + f1(x + w) + ' ' + (top + H + 3) + 'L' + f1(x + m) + ' ' + (y2 - 3) + 'H' + (x + n) + 'V' + (top + H + 3) + 'Z" fill="' + C.orange + '" fill-opacity=".09"/>'
        + rect(x, y2, m, 40, C.maroon) + rect(x + m, y2, n - m, 40, C.orange) + rect(x, y2, n, 40, 'none', ' stroke="' + C.ink + '" stroke-width="1.4"')
        + p.label([250, 126], 'only the ' + whole(1e4 * (tp + fp)) + ' positive tests', C.ink, { size: 14 })
        + p.label([Math.max(56, x + m / 2), 215], 'ill: ' + whole(1e4 * tp), C.maroon, { size: 14 }) + p.label([Math.min(424, x + m + (n - m) / 2), 215], 'healthy: ' + whole(1e4 * fp), C.orange, { size: 14 }) + '</g>';
    },
    read(s) {
      const tp = 1e4 * s.p * s.u, all = tp + 1e4 * (1 - s.p) * s.v;
      return '$P(\\text{ill} \\mid \\text{positive}) = \\frac{' + num(tp, 0) + '}{' + num(all, 0) + '} \\approx ' + num(tp / all, 3) + '$<br>Before the test it was ' + pc(s.p) + '%, and now it is about ' + num(100 * tp / all, 0) + '%.';
    },
    controls: [
      { type: 'range', key: 'p', label: 'How common', min: .01, max: .5, step: .01, fmt: v => txt(100 * v, 0) + '%' },
      { type: 'range', key: 'u', label: 'Positive if ill', min: .5, max: 1, step: .01, fmt: v => txt(100 * v, 0) + '%' },
      { type: 'range', key: 'v', label: 'Positive if healthy', min: .01, max: .3, step: .01, fmt: v => txt(100 * v, 0) + '%' }].map(c => Object.assign(c, { go: () => ({ from: { g: 1 }, to: { g: 1 }, ms: 1 }) })),
    anim: { dur: 7000, at(s, t) { s.u = .9; s.v = .05; s.g = seg(t, .05, .25); s.p = t >= .9 ? .01 : snap(keys(t, [[0, .3], [.4, .3], [.9, .01], [1, .01]]), .005); } },
    tip: 'Keep the test the same and change how common the disease is.'
  });

  const BX = i => 58 + i * 68, BY = v => 190 - 158 * v;
  const path = s => { const r = [s.p]; for (const c of s.h) { const q = r[r.length - 1], a = c === '+' ? .9 : .1, b = c === '+' ? .05 : .95; r.push(a * q / (a * q + b * (1 - q))); } return r; };
  add('update', {
    aria: 'The probability of being ill after each test result, drawn as connected points. A positive result moves it up and a negative result moves it down.',
    view: { w: 500, h: 236 }, max: 620,
    state: { p: .01, h: '', k: 1 },
    base(p) {
      let g = '';
      for (let v = 0; v <= 1.001; v += .25) g += '<path d="M46 ' + BY(v) + 'H482" stroke="' + C.grid + '"/><text x="40" y="' + (BY(v) + 4) + '" text-anchor="end">' + txt(v) + '</text>';
      return '<g font-size="12" fill="' + C.axis + '">' + g + '</g>' + seg2([46, 190], [482, 190], C.axis, 1.5) + seg2([46, 32], [46, 190], C.axis, 1.5) + p.label([94, 14], 'probability of ill', C.maroon, { size: 13 }) + p.label([58, 208], 'prior', C.axis, { size: 13 });
    },
    draw(s, p) {
      const r = path(s), n = r.length - 1; let o = '';
      for (let i = 1; i <= n; i++) {
        const t = i === n ? s.k : 1, a = [BX(i - 1), BY(r[i - 1])], b = [BX(i), BY(r[i])], up = s.h[i - 1] === '+';
        o += seg2(a, [lerp(a[0], b[0], t), lerp(a[1], b[1], t)], up ? C.orange : C.green, 3) + p.label([BX(i), 209], up ? '+' : '\u2212', up ? C.orange : C.green, { size: 20, o: t });
      }
      r.forEach((v, i) => { const t = i === n && n ? s.k : 1; if (t > .95) o += p.dot([BX(i), BY(v)], { r: 6 }) + p.label([BX(i), BY(v) - 18], txt(v, 3), C.ink, { size: 13 }); });
      return o;
    },
    read(s) {
      const r = path(s), n = r.length - 1;
      if (!n) return '$\\text{prior: } ' + num(s.p) + '$<br>No test yet.';
      const up = s.h[n - 1] === '+', L = up ? 18 : .1 / .95, q = r[n - 1], w = q / (1 - q);
      return '$\\text{new odds} = ' + num(w, 3) + ' \\cdot ' + num(L, 3) + ' \\approx ' + num(w * L, w * L < .01 ? 4 : 3) + ' \\qquad P \\approx ' + num(r[n], r[n] < .01 ? 4 : 3) + '$<br>Test ' + n + ' is ' + (up ? 'positive: the odds are multiplied by 18.' : 'negative: the odds are multiplied by about 0.105.');
    },
    controls: [
      { type: 'choice', label: 'Next result', options: [['Positive', '+'], ['Negative', '\u2212']].map(q => ({ t: q[0], from: s => ({ h: (s.h.length < 6 ? s.h : '') + (q[1] === '+' ? '+' : '-'), k: 0 }), to: { k: 1 }, ms: 700 })).concat([{ t: 'Start over', to: { h: '', k: 1 }, ms: 40 }]) },
      { type: 'range', key: 'p', label: 'Prior', min: .01, max: .9, step: .01, fmt: v => txt(v, 2) }],
    anim: { dur: 5500, at(s, t) { s.p = .01; s.h = t < .2 ? '' : t < .55 ? '+' : '++'; s.k = t < .2 ? 1 : t < .55 ? seg(t, .22, .42) : seg(t, .57, .85); } },
    tip: 'Add a negative result after two positive ones. How far does the belief fall?'
  });
})();
