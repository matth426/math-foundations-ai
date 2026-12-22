/* Week 4 figures: vectors (4.1), dot products (4.2), matrices that move the plane (4.4) */
(function () {
  'use strict';
  const { add, C, seg, clamp, lerp, keys, snap, num, par, vec, mat, pt } = MFIG;
  const O = [0, 0], len = v => Math.hypot(v[0], v[1]);
  const plus = (a, b) => [a[0] + b[0], a[1] + b[1]], minus = (a, b) => [a[0] - b[0], a[1] - b[1]], times = (c, a) => [c * a[0], c * a[1]];
  const whole = (v, d) => Math.abs(v * Math.pow(10, d) - Math.round(v * Math.pow(10, d))) < 1e-6;
  const about = (v, d) => (whole(v, d) ? '= ' : '\\approx ') + num(v, d);
  // A draggable vector tip that snaps to half units inside [x0, x1] x [y0, y1]
  const tip = (key, label, x, y) => ({ label, at: s => s[key], set(s, a, b) { s[key] = [clamp(snap(a, .5), x[0], x[1]), clamp(snap(b, .5), y[0], y[1])]; }, text: s => pt(s[key]) });

  /* ---------- 4.1 ---------- */
  add('vector', {
    aria: 'The vector v drawn from the origin: across by the first component, then up or down by the second.',
    view: { x: [-2, 5], y: [-2, 4], w: 420 },
    state: { v: [3, 2], a: 0, b: 0, c: 0 },
    draw(s, p) {
      const v = s.v, m = [v[0] * s.a, 0], e = [v[0], v[1] * s.b];
      return p.line(O, m, C.orange, { w: 3, dash: '7 6' }) + (s.b > 0 ? p.line([v[0], 0], e, C.gold, { w: 3, dash: '7 6' }) : '')
        + (s.a > .9 && v[0] ? p.label([v[0] / 2, 0], num(Math.abs(v[0])) + (v[0] > 0 ? ' right' : ' left'), C.orange, { dy: v[1] >= 0 ? 27 : -14, size: 14 }) : '')
        + (s.b > .9 && v[1] ? p.label([v[0], v[1] / 2], num(Math.abs(v[1])) + (v[1] > 0 ? ' up' : ' down'), C.gold, { dx: v[0] >= 0 ? 34 : -36, size: 14 }) : '')
        + (s.c > 0 ? p.arrow(O, times(s.c, v), C.maroon) : '') + (s.c > .95 ? p.tip(O, v, 'v', C.maroon, { dy: v[1] >= 0 ? -18 : 20 }) : '');
    },
    read: s => '$\\mathbf{v} = ' + vec(s.v) + '$',
    handles: [tip('v', 'Tip of the vector v', [-1.5, 4.5], [-1.5, 3.5])],
    anim: { dur: 4200, at(s, t) { s.a = seg(t, .03, .35); s.b = seg(t, .35, .65); s.c = seg(t, .68, 1); } },
    tip: 'Drag the tip of the arrow.'
  });

  add('vec-add', {
    aria: 'Tip-to-tail addition: b slides to the tip of a, and a plus b runs from the origin to the end.',
    view: { x: [-2, 6], y: [-2, 5], w: 420 },
    state: { a: [3, 1], b: [1, 2], t: 0, c: 0 },
    draw(s, p) {
      const st = times(s.t, s.a), e = plus(st, s.b), q = plus(s.a, s.b);
      return (s.t > .02 ? p.arrow(O, s.b, C.gold, { o: .28 }) : '') + p.arrow(O, s.a, C.maroon) + p.tip(times(.5, s.a), times(.5, s.a), 'a', C.maroon, { dy: 18 }) + p.arrow(st, e, C.gold) + p.label(plus(st, times(.5, s.b)), 'b', C.gold, { dx: 16 })
        + (s.c > 0 ? p.arrow(O, times(s.c, q), C.orange) : '') + (s.c > .95 ? p.label(times(.5, q), 'a + b', C.orange, { dx: -26, dy: -10 }) : '');
    },
    read: s => '$\\mathbf{a} + \\mathbf{b} = ' + vec(s.a) + ' + ' + vec(s.b) + ' = ' + vec(plus(s.a, s.b)) + '$',
    handles: [tip('a', 'Tip of a', [-1, 3], [-1, 2.5]), { label: 'Tip of b', at: s => plus(times(s.t, s.a), s.b), set(s, x, y) { s.t = 1; s.c = 1; s.b = [clamp(snap(x - s.a[0], .5), -1, 2.5), clamp(snap(y - s.a[1], .5), -1, 2)]; }, text: s => 'b = ' + pt(s.b) }],
    anim: { dur: 5200, at(s, t) { s.t = seg(t, .15, .55); s.c = seg(t, .62, .95); } },
    tip: 'Drag either tip. The sum always closes the path.'
  });

  add('vec-scale', {
    aria: 'The vector v = (2, 1) multiplied by a scalar c. The arrow stretches, shrinks or turns around.',
    view: { x: [-5, 5], y: [-3, 3], w: 420 },
    state: { c: 1 },
    draw: (s, p) => p.dash([-5, -2.5], [5, 2.5], C.fill, { o: .6 }) + p.arrow(O, [2 * s.c, s.c], C.orange, { w: 6 }) + p.arrow(O, [2, 1], C.maroon) + p.label([2, 1], 'v', C.maroon, { dy: 22, dx: 6 }) + (Math.abs(s.c - 1) > .1 ? p.label([2 * s.c, s.c], num(s.c, 1).replace('-', '\u2212') + 'v', C.orange, { dy: -18 }) : ''),
    read: s => '$' + num(s.c, 1) + '\\,' + vec([2, 1]) + ' = ' + vec([2 * s.c, s.c]) + '$<br>' + (Math.abs(s.c) < .02 ? 'Times 0, only the zero vector is left.' : num(Math.abs(s.c), 1) + ' times as long, ' + (s.c > 0 ? 'same direction.' : 'opposite direction.')),
    controls: [{ type: 'range', key: 'c', label: 'Scalar $c$', min: -2.5, max: 2.5, step: .1, fmt: v => num(v, 1).replace('-', '\u2212') }],
    anim: { dur: 7500, at(s, t) { s.c = snap(keys(t, [[0, 1], [.2, 2], [.38, 2], [.68, -1], [.84, -1], [1, 2]]), .02); } },
    tip: 'Slide $c$ below 0 and watch the arrow turn around.'
  });

  add('vec-dist', {
    aria: 'Vectors a and b, and the arrow b minus a from the tip of a to the tip of b. Its length is the distance.',
    view: { x: [-1, 7], y: [-1, 7], w: 390 },
    state: { a: [1, 2], b: [4, 6], t: 0, l: 0 },
    draw(s, p) {
      const d = minus(s.b, s.a);
      return p.arrow(O, s.a, C.maroon) + p.arrow(O, s.b, C.gold) + p.label(times(.5, s.a), 'a', C.maroon, { dx: -14 }) + p.label(times(.5, s.b), 'b', C.gold, { dx: 16, dy: 6 })
        + (s.l > 0 ? p.dash(s.a, [s.b[0], s.a[1]], C.axis, { o: s.l }) + p.dash([s.b[0], s.a[1]], s.b, C.axis, { o: s.l }) : '')
        + (s.t > 0 ? p.arrow(s.a, plus(s.a, times(s.t, d)), C.orange) : '') + (s.t > .95 && len(d) ? p.label(plus(s.a, times(.5, d)), 'b \u2212 a', C.orange, { dx: -30, dy: -8 }) : '');
    },
    read(s) { const d = minus(s.b, s.a), n = len(d); return '$\\mathbf{b} - \\mathbf{a} = ' + vec(d) + ' \\qquad \\lVert \\mathbf{b} - \\mathbf{a} \\rVert = \\sqrt{' + par(d[0]) + '^2 + ' + par(d[1]) + '^2} ' + about(n, 2) + '$'; },
    handles: [tip('a', 'Tip of a', [0, 6.5], [0, 6.5]), tip('b', 'Tip of b', [0, 6.5], [0, 6.5])],
    anim: { dur: 4000, at(s, t) { s.t = seg(t, .12, .6); s.l = seg(t, .65, .95); } },
    tip: 'Drag both tips closer together and the distance shrinks.'
  });

  /* ---------- 4.2 ---------- */
  const ang = v => Math.atan2(v[1], v[0]);
  add('dot', {
    aria: 'Two vectors a and b with the angle between them. The sign of their dot product changes when the angle passes 90 degrees.',
    view: { x: [-4, 4], y: [-2, 3], w: 420 },
    state: { a: [3, 1], b: [1, 2] },
    draw(s, p) {
      const d = s.a[0] * s.b[0] + s.a[1] * s.b[1], t0 = ang(s.a); let dt = ang(s.b) - t0; if (dt > Math.PI) dt -= 2 * Math.PI; if (dt < -Math.PI) dt += 2 * Math.PI;
      const c = Math.abs(d) < .005 ? C.gold : d > 0 ? C.green : '#A3271A', ok = len(s.a) && len(s.b), w = [O]; for (let i = 0; i <= 20; i++) w.push([.75 * Math.cos(t0 + dt * i / 20), .75 * Math.sin(t0 + dt * i / 20)]);
      return (ok ? p.poly(w, c, { f: .25 }) : '') + p.arrow(O, s.a, C.maroon) + p.arrow(O, s.b, C.orange) + (len(s.a) ? p.tip(O, s.a, 'a', C.maroon) : '') + (len(s.b) ? p.tip(O, s.b, 'b', C.orange) : '');
    },
    read(s) {
      const a = s.a, b = s.b, d = a[0] * b[0] + a[1] * b[1], z = Math.abs(d) < .005, L = len(a) * len(b);
      const deg = L ? Math.acos(clamp(d / L, -1, 1)) * 180 / Math.PI : 0;
      return '$\\mathbf{a} \\cdot \\mathbf{b} = ' + par(a[0]) + par2(b[0]) + ' + ' + par(a[1]) + par2(b[1]) + (whole(b[0], 1) && whole(b[1], 1) ? ' = ' : ' \\approx ') + num(z ? 0 : d) + '$<br>'
        + (!L ? 'The zero vector has no direction, so there is no angle.' : (z ? '<b>Zero:</b> the angle is exactly $90^\\circ$.' : (d > 0 ? '<b class="yes">Positive:</b>' : '<b class="no">Negative:</b>') + ' the angle is ' + (whole(deg, 4) ? '' : 'about ') + '$' + num(deg, 0) + '^\\circ$.'));
    },
    handles: [tip('a', 'Tip of a', [-3.5, 3.5], [-1.5, 2.5]), tip('b', 'Tip of b', [-3.5, 3.5], [-1.5, 2.5])],
    controls: [{ type: 'choice', label: 'Show', options: [['positive', [3, 1], [1, 2]], ['zero', [2, 1], [-1, 2]], ['negative', [3, 1], [-2, 1]]].map(q => ({ t: q[0], to: { a: q[1], b: q[2] }, on: s => String(s.a) === String(q[1]) && String(s.b) === String(q[2]) })) }],
    anim: { dur: 9000, at(s, t) { const g = keys(t, [[0, 45], [.08, 45], [.4, 90], [.52, 90], [.78, 135], [.86, 135], [1, 45]]) * Math.PI / 180 + Math.atan2(1, 3), r = Math.sqrt(5); s.b = t >= 1 ? [1, 2] : [r * Math.cos(g), r * Math.sin(g)]; } },
    tip: 'Drag $\\mathbf{b}$ around and find where the sign changes.'
  });
  function par2(v) { return '(' + num(v) + ')'; }

  /* ---------- 4.4 ---------- */
  const TURN = [[0, -1], [1, 0]];
  const KIND = [{ t: 'Scale', m: [[2, 0], [0, 2]], say: 'Twice as long, same direction.' }, { t: 'Reflect', m: [[1, 0], [0, -1]], say: 'The second component changes sign.' }, { t: 'Rotate', m: TURN, say: 'A quarter turn counterclockwise, same length.' }, { t: 'Identity', m: [[1, 0], [0, 1]], say: 'Nothing changes.' }];
  const mul = (m, v) => [m[0][0] * v[0] + m[0][1] * v[1], m[1][0] * v[0] + m[1][1] * v[1]];
  // v on its way to Mv. A rotation turns; everything else moves in a straight line.
  const morph = (m, v, t) => { if (m === TURN) { const g = t * Math.PI / 2; return [v[0] * Math.cos(g) - v[1] * Math.sin(g), v[0] * Math.sin(g) + v[1] * Math.cos(g)]; } const w = mul(m, v); return [lerp(v[0], w[0], t), lerp(v[1], w[1], t)]; };
  add('mat-move', {
    aria: 'A vector v and its image Av under the chosen matrix: scaling, reflection, rotation or the identity.',
    view: { x: [-5, 5], y: [-3.5, 4.5], w: 420, sy: .92 },
    state: { v: [2, 1], k: 0, t: 0 },
    draw(s, p) {
      const w = morph(KIND[s.k].m, s.v, s.t), trail = []; for (let i = 0; i <= 24; i++) trail.push(morph(KIND[s.k].m, s.v, s.t * i / 24));
      return p.path(trail, C.fill, { w: 2 }) + p.arrow(O, w, C.orange, { w: 5 }) + p.arrow(O, s.v, C.maroon) + (len(s.v) ? p.label(s.v, 'v', C.maroon, { dy: s.k === 1 ? -14 : 20, dx: 8 }) + (s.t > .9 && s.k !== 3 ? p.tip(O, w, 'Av', C.orange) : '') : '');
    },
    read: s => '$A\\mathbf{v} = ' + mat(KIND[s.k].m) + vec(s.v) + ' = ' + vec(mul(KIND[s.k].m, s.v)) + '$<br>' + KIND[s.k].say,
    handles: [tip('v', 'Tip of the vector v', [-2, 2], [-1.5, 2])],
    controls: [{ type: 'choice', label: 'Matrix', quiet: true, options: KIND.map((q, i) => ({ t: q.t, from: { k: i, t: 0 }, to: { t: 1 }, ms: 1200, on: s => s.k === i })) }],
    anim: { dur: 8500, at(s, t) { const q = Math.min(2.999, t * 3); s.k = Math.floor(q); s.t = t >= 1 ? 1 : seg(q % 1, .12, .7); } },
    tip: 'Choose a matrix, or drag $\\mathbf{v}$ and see where the matrix sends it.'
  });

  add('mat-square', {
    aria: 'The unit square and the grid become a slanted shape. The columns of the matrix are two of its sides.',
    view: { x: [-2, 5], y: [-2, 4], w: 420 },
    state: { c: [2, 0], d: [1, 2], t: 0 },
    draw: (s, p) => MFIG.square(s, p),
    read: s => '$A = ' + mat([[s.c[0], s.d[0]], [s.c[1], s.d[1]]]) + '$<br>$' + vec([1, 0]) + ' \\to ' + vec(s.c) + ' \\quad ' + vec([0, 1]) + ' \\to ' + vec(s.d) + '$',
    handles: [{ label: 'First column, where (1, 0) lands', at: s => MFIG.half([1, 0], s.c, s.t), set(s, x, y) { s.t = 1; s.c = [clamp(snap(x, .5), -1.5, 3), clamp(snap(y, .5), -1.5, 2)]; }, text: s => pt(s.c) },
      { label: 'Second column, where (0, 1) lands', at: s => MFIG.half([0, 1], s.d, s.t), set(s, x, y) { s.t = 1; s.d = [clamp(snap(x, .5), -1.5, 2), clamp(snap(y, .5), -1.5, 2)]; }, text: s => pt(s.d) }],
    controls: [{ type: 'choice', label: 'Matrix', quiet: true, options: [{ t: 'Before', to: { t: 0 }, ms: 1300, on: s => s.t === 0 }, { t: 'After', to: { t: 1 }, ms: 1300, on: s => s.t === 1 }] }],
    anim: { dur: 4200, at(s, t) { s.t = seg(t, .2, .9); } },
    tip: 'Drag the two gold points. They are the columns of the matrix.'
  });
})();
