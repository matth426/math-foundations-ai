/* Week 5 figures: systems (5.1), determinants (5.2), inverses (5.3), eigenvectors (5.4) */
(function () {
  'use strict';
  const { add, C, seg, clamp, lerp, keys, snap, num, vec, mat, pt, half, square } = MFIG;
  const O = [0, 0], tick = b => b ? ' <b class="yes">\u2713</b>' : ' <b class="no">\u2717</b>';
  const near = (a, b) => Math.abs(a - b) < 1e-6;

  /* ---------- 5.1 ---------- */
  add('system', {
    aria: 'The lines x + y = 5 and x minus y = 1. A point moves along the first line and reaches the second one at (3, 2).',
    view: { x: [-1, 6], y: [-1, 6], w: 420, sy: .86 },
    state: { x: 0 },
    draw(s, p) {
      const hit = near(s.x, 3);
      return p.eq(1, 1, 5, C.maroon) + p.eq(1, -1, 1, C.orange) + p.label([.9, 4.7], 'x + y = 5', C.maroon, { dx: 32 }) + p.label([5.1, 4.6], 'x \u2212 y = 1', C.orange, { dx: -24, dy: -14 }) + (hit ? p.dot([3, 2], { r: 13, o: .35 }) + p.label([3, 2], '(3, 2)', C.ink, { dy: 26 }) : '') + p.dot([s.x, 5 - s.x], { r: 6.5 });
    },
    read(s) { const y = 5 - s.x, d = s.x - y; return '$' + num(s.x) + ' + ' + num(y) + ' = 5$' + tick(true) + ' &nbsp;&nbsp; $' + num(s.x) + ' - ' + num(y) + ' = ' + num(d) + '$' + tick(near(d, 1)) + '<br>' + (near(d, 1) ? '<b>Both equations are true:</b> this is the solution.' : 'Only the first equation is true.'); },
    handles: [{ label: 'Point on the first line', step: .25, at: s => [s.x, 5 - s.x], set(s, x) { s.x = clamp(snap(x, .25), 0, 5); }, text: s => pt([s.x, 5 - s.x]) }],
    controls: [{ type: 'range', key: 'x', label: 'Move along $x + y = 5$', min: 0, max: 5, step: .25 }],
    anim: { dur: 6500, at(s, t) { s.x = t >= 1 ? 3 : snap(keys(t, [[0, 0], [.55, 4.5], [.62, 4.5], [1, 3]]), .05); } },
    tip: 'Every point on the maroon line solves the first equation. Find the one that solves both.'
  });

  const CASES = [
    { t: 'One solution', p: [1, 1, 3], q: [1, -1, 1], eq: ['x + y = 3', 'x - y = 1'], say: 'The lines cross once, at $(2, 1)$.' },
    { t: 'No solution', p: [1, 1, 2], q: [2, 2, 8], eq: ['x + y = 2', '2x + 2y = 8'], say: 'The lines are parallel and never meet.' },
    { t: 'Infinitely many', p: [1, 1, 2], q: [2, 2, 4], eq: ['x + y = 2', '2x + 2y = 4'], say: 'Both equations give the same line, so every point on it is a solution.' }];
  add('system-cases', {
    aria: 'Two lines that cross once, are parallel, or are the same line, depending on the chosen system.',
    view: { x: [-1, 5], y: [-1, 5], w: 380, sy: .85 },
    state: { k: 0, p: CASES[0].p, q: CASES[0].q, show: 0 },
    draw(s, p) {
      const a = s.p, b = s.q, same = s.k === 2;
      let o = p.eq(a[0], a[1], a[2], C.maroon, { w: same ? 7 : 3 }) + p.eq(b[0], b[1], b[2], same ? C.shade : C.orange);
      if (s.k === 0) o += p.dot([2, 1], { r: 5 + 2 * s.show, o: s.show });
      if (same) for (let i = 0; i < 6; i++) o += p.dot([-.5 + i * .6, 2.5 - i * .6], { r: 5, o: clamp(s.show * 6 - i, 0, 1) });
      return o;
    },
    read: s => '<span style="color:' + C.maroon + '">$' + CASES[s.k].eq[0] + '$</span> &nbsp; and &nbsp; <span style="color:' + C.orange + '">$' + CASES[s.k].eq[1] + '$</span><br>' + (s.k && s.show < .95 ? 'Watch the second line.' : CASES[s.k].say),
    controls: [{ type: 'choice', label: 'Number of solutions', quiet: true, options: CASES.map((c, i) => ({ t: c.t, from: { k: i, show: 0 }, to: { p: c.p, q: c.q, show: 1 }, ms: 1100, on: s => s.k === i })) }],
    anim: { dur: 9500, at(s, t) {
      const x = Math.min(2.999, t * 3), i = Math.floor(x), g = i ? seg(x - i, 0, .4) : 1, from = CASES[Math.max(0, i - 1)], to = CASES[i];
      s.k = i; s.p = to.p.map((v, j) => lerp(from.p[j], v, g)); s.q = to.q.map((v, j) => lerp(from.q[j], v, g)); s.show = t >= 1 ? 1 : seg(x - i, i ? .4 : .1, .75);
    } },
    tip: 'Choose a case and watch the second line move.'
  });

  /* ---------- 5.2 ---------- */
  const det = s => s.c[0] * s.d[1] - s.d[0] * s.c[1];
  add('det-area', {
    aria: 'The unit square becomes a parallelogram with the columns of A as two sides. Its area is the size of the determinant.',
    view: { x: [-2, 6], y: [-2, 5], w: 420 },
    state: { c: [3, 1], d: [1, 2], t: 0 },
    draw(s, p) { const e = half([1, 1], [s.c[0] + s.d[0], s.c[1] + s.d[1]], s.t); return square(s, p) + (s.t > .95 && Math.abs(det(s)) > .9 ? p.label([e[0] / 2, e[1] / 2], 'area ' + num(Math.abs(det(s))), C.orange) : ''); },
    read(s) { const q = det(s); return '$\\det ' + mat([[s.c[0], s.d[0]], [s.c[1], s.d[1]]]) + ' = (' + num(s.c[0]) + ')(' + num(s.d[1]) + ') - (' + num(s.d[0]) + ')(' + num(s.c[1]) + ') = ' + num(q) + '$<br>' + (near(q, 0) ? '<b>Zero:</b> the shape is flattened and has no area.' : 'The area is ' + num(Math.abs(q)) + (q < 0 ? '. <b>Negative:</b> the plane is also flipped over.' : '.')); },
    handles: [{ label: 'First column of A', at: s => half([1, 0], s.c, s.t), set(s, x, y) { s.t = 1; s.c = [clamp(snap(x, .5), -1.5, 3), clamp(snap(y, .5), -1.5, 2.5)]; }, text: s => pt(s.c) },
      { label: 'Second column of A', at: s => half([0, 1], s.d, s.t), set(s, x, y) { s.t = 1; s.d = [clamp(snap(x, .5), -1.5, 2.5), clamp(snap(y, .5), -1.5, 2.5)]; }, text: s => pt(s.d) }],
    anim: { dur: 4200, at(s, t) { s.t = seg(t, .2, .9); } },
    tip: 'Drag the columns. Can you make the determinant 0? Can you make it negative?'
  });

  add('det-zero', {
    aria: 'The parallelogram with sides (1, 2) and (2, d). It gets thinner as d approaches 4 and is flat at d = 4.',
    view: { x: [-1, 5], y: [-1, 8], w: 360, sy: .78 },
    state: { c: [1, 2], d: [2, .5], t: 1 },
    draw: (s, p) => square(s, p) + p.dash([-1, -2], [4.5, 9], C.ink, { w: 1.4 }),
    read(s) { const q = det(s); return '$\\det ' + mat([[1, 2], [2, s.d[1]]]) + ' = (1)(' + num(s.d[1]) + ') - (2)(2) = ' + num(q) + '$<br>' + (near(q, 0) ? '<b>Flat:</b> both columns lie on one line.' : 'The area is ' + num(Math.abs(q)) + '.'); },
    handles: [{ label: 'Second column of A', step: .25, at: s => s.d, set(s, x, y) { s.d = [2, clamp(snap(y, .25), 0, 5.5)]; }, text: s => pt(s.d) }],
    anim: { dur: 5500, at(s, t) { s.d = [2, t >= 1 ? 4 : snap(lerp(.5, 4, seg(t, .1, .95)), .05)]; } },
    tip: 'Move the gold point up and down. The area is 0 only when both columns lie on the dashed line.'
  });

  /* ---------- 5.3 ---------- */
  const UNDO = [
    { t: 'quarter turn', m: [[0, -1], [1, 0]], inv: [[0, 1], [-1, 0]], does: 'turns $\\mathbf{v}$ a quarter turn counterclockwise' },
    { t: 'doubling', m: [[2, 0], [0, 2]], inv: [[.5, 0], [0, .5]], does: 'doubles $\\mathbf{v}$' },
    { t: 'reflection', m: [[1, 0], [0, -1]], inv: [[1, 0], [0, -1]], does: 'reflects $\\mathbf{v}$ across the $x$-axis' }];
  const mul = (m, v) => [m[0][0] * v[0] + m[0][1] * v[1], m[1][0] * v[0] + m[1][1] * v[1]];
  const way = (k, v, t) => { if (k === 0) { const g = t * Math.PI / 2; return [v[0] * Math.cos(g) - v[1] * Math.sin(g), v[0] * Math.sin(g) + v[1] * Math.cos(g)]; } return half(v, mul(UNDO[k].m, v), t); };
  add('inverse', {
    aria: 'A matrix A moves the vector v to Av, and the inverse of A moves it back to v.',
    view: { x: [-4.5, 4.5], y: [-3, 4], w: 420, sy: .95 },
    state: { v: [2, 1], k: 0, t: 0, back: 0 },
    draw(s, p) {
      const w = way(s.k, s.v, s.t), tr = []; for (let i = 0; i <= 24; i++) tr.push(way(s.k, s.v, i / 24));
      return p.path(tr, C.fill, { w: 1.8 }) + p.arrow(O, s.v, C.maroon, { o: .35 }) + p.label(s.v, 'v', C.maroon, { dy: s.k === 2 ? -14 : 20, dx: 8 }) + p.arrow(O, w, s.back ? C.gold : C.orange, { w: 5 }) + (s.t > .95 ? p.tip(O, w, 'Av', C.orange) : '');
    },
    read(s) {
      const q = UNDO[s.k], w = mul(q.m, s.v);
      return s.back ? '$A^{-1}(A\\mathbf{v}) = ' + mat(q.inv) + vec(w) + ' = ' + vec(s.v) + '$<br>' + (s.t < .02 ? 'Back to $\\mathbf{v}$.' : 'The inverse undoes the ' + q.t + '.') : '$A\\mathbf{v} = ' + mat(q.m) + vec(s.v) + ' = ' + vec(w) + '$<br>$A$ ' + q.does + '.';
    },
    handles: [{ label: 'Tip of the vector v', at: s => s.v, set(s, x, y) { s.v = [clamp(snap(x, .5), -2, 2), clamp(snap(y, .5), -1.5, 2)]; }, text: s => pt(s.v) }],
    controls: [{ type: 'choice', label: '$A$ is a', options: UNDO.map((q, i) => ({ t: q.t, from: { k: i, t: 0, back: 0 }, to: { t: 1 }, ms: 1200, on: s => s.k === i })) },
      { type: 'choice', label: 'Multiply by', options: [{ t: '$A$', from: { t: 0, back: 0 }, to: { t: 1 }, ms: 1200, on: s => !s.back && s.t > .5 }, { t: '$A^{-1}$', from: { t: 1, back: 1 }, to: { t: 0 }, ms: 1200, on: s => !!s.back }] }],
    anim: { dur: 6500, at(s, t) { s.back = t > .52 ? 1 : 0; s.t = keys(t, [[0, 0], [.08, 0], [.42, 1], [.6, 1], [.95, 0]]); } },
    tip: 'Multiply by $A$, then by $A^{-1}$.'
  });

  /* ---------- 5.4 ---------- */
  const E = [[2, 1], [1, 2]];
  const side = v => { const w = mul(E, v); return Math.abs(v[0] * w[1] - v[1] * w[0]) < 1e-6; };   // is Av on the line of v?
  const R2 = Math.SQRT2;
  add('eigen', {
    aria: 'A vector v turns around the origin together with Av. Only in special directions does Av lie on the same line as v.',
    view: { x: [-4.5, 4.5], y: [-3.6, 3.6], w: 420 },
    state: { v: [R2, 0] },
    draw(s, p) {
      const v = s.v, w = mul(E, v), n = Math.hypot(v[0], v[1]), ok = n && side(v), k = n ? 9 / n : 0;
      return (n ? p.dash([-v[0] * k, -v[1] * k], [v[0] * k, v[1] * k], ok ? C.green : C.axis, { w: ok ? 3 : 1.6 }) : '') + p.arrow(O, w, ok ? C.green : C.orange, { w: 5 }) + p.arrow(O, v, C.maroon) + (n ? p.label(v, 'v', C.maroon, { dy: 20, dx: 8 }) + p.tip(O, w, 'Av', ok ? C.green : C.orange) : '');
    },
    read(s) {
      const v = s.v, w = mul(E, v), n = Math.hypot(v[0], v[1]), ok = side(v), l = n ? (v[0] * w[0] + v[1] * w[1]) / (n * n) : 0;
      return '$A\\mathbf{v} = ' + mat(E) + vec(v) + ' = ' + vec(w) + '$<br>' + (!n ? 'The zero vector does not count as an eigenvector.' : ok ? '<b class="yes">Same line:</b> an eigenvector, with eigenvalue $\\lambda = ' + num(l) + '$.' : '<b class="no">Turned:</b> not an eigenvector.');
    },
    handles: [{ label: 'Tip of the vector v', at: s => s.v, set(s, x, y) { s.v = [clamp(snap(x, .5), -1.5, 1.5), clamp(snap(y, .5), -1.5, 1.5)]; }, text: s => pt(s.v) }],
    controls: [{ type: 'choice', label: 'Try', options: [[1, 0], [1, 1], [1, -1]].map(q => ({ t: '$' + pt(q) + '$', to: { v: q }, on: s => String(s.v) === String(q) })) }],
    anim: { dur: 12000, at(s, t) {
      const g = keys(t, [[0, 0], [.2, 45], [.34, 45], [.6, 135], [.74, 135], [.98, 45]]), a = g * Math.PI / 180;
      s.v = Math.abs(g - 45) < .6 ? [1, 1] : Math.abs(g - 135) < .6 ? [-1, 1] : [R2 * Math.cos(a), R2 * Math.sin(a)];
    } },
    tip: 'Drag $\\mathbf{v}$ and look for directions where $A\\mathbf{v}$ stays on the dashed line.'
  });
})();
