/* Week 7 figures: partial derivatives (7.1), the gradient (7.2), maxima and minima (7.3), two inputs (7.4) */
(function () {
  'use strict';
  const { add, C, seg, clamp, lerp, keys, snap, num, txt, par, vec, pt } = MFIG;

  /* ---------- surfaces: a small 3D view in raw pixels ---------- */
  // o: {cx, cy, u: px per unit on the floor, h: px per unit of height, turn: radians}. at(x, y, z) gives the pixel, and a larger near(x, y) is closer to the eye.
  function space(o) {
    const c = Math.cos(o.turn), n = Math.sin(o.turn), tilt = .46;
    return { at: (x, y, z) => [o.cx + (x * c - y * n) * o.u, o.cy + (x * n + y * c) * o.u * tilt - z * o.h], near: (x, y) => x * n + y * c };
  }
  const PALE = [253, 240, 226], DARK = [222, 130, 70];
  const tone = t => 'rgb(' + PALE.map((v, i) => Math.round(lerp(v, DARK[i], clamp(t, 0, 1)))).join(' ') + ')';
  const d2 = pts => 'M' + pts.map(q => q[0].toFixed(1) + ' ' + q[1].toFixed(1)).join('L');
  const stroke = (pts, c, w, e) => '<path d="' + d2(pts) + '" fill="none" stroke="' + c + '" stroke-width="' + w + '" stroke-linecap="round" stroke-linejoin="round"' + (e || '') + '/>';
  const area = (pts, c, o, line) => '<path d="' + d2(pts) + 'Z" fill="' + c + '" fill-opacity="' + o + '" stroke="' + (line || 'none') + '" stroke-width="1.2" stroke-linejoin="round"/>';
  // The surface z = f(x, y) over a rectangle, drawn from back to front
  function surface(v, f, xs, ys, lo, hi, n, o) {
    const q = [], dx = (xs[1] - xs[0]) / n, dy = (ys[1] - ys[0]) / n;
    if (dx < 1e-6 || dy < 1e-6) return '';
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
      const x = xs[0] + i * dx, y = ys[0] + j * dy, m = f(x + dx / 2, y + dy / 2);
      q.push([v.near(x + dx / 2, y + dy / 2), '<path d="' + d2([[x, y], [x + dx, y], [x + dx, y + dy], [x, y + dy]].map(a => v.at(a[0], a[1], f(a[0], a[1])))) + 'Z" fill="' + tone((m - lo) / (hi - lo)) + '"/>']);
    }
    return '<g stroke="#C98A55" stroke-opacity=".55" stroke-width=".8" stroke-linejoin="round"' + (o ? ' opacity="' + o + '"' : '') + '>' + q.sort((a, b) => a[0] - b[0]).map(a => a[1]).join('') + '</g>';
  }
  const trace = (v, g, a, b) => { const r = []; for (let i = 0; i <= 40; i++) r.push(v.at.apply(null, g(lerp(a, b, i / 40)))); return r; };

  /* ---------- 7.1 ---------- */
  const dome = (x, y) => 9 - x * x - y * y;
  add('surface-slice', {
    aria: 'The dome-shaped surface z = 9 minus x squared minus y squared, cut open along a line. The edge of the cut is a curve with a tangent line at one point.',
    view: { w: 440, h: 330 }, max: 560,
    state: { x: -1.4, y: 1, m: 0 },
    base: () => '',
    draw(s, p) {
      const v = space({ cx: 220, cy: 232, u: 72, h: 20, turn: .5 }), X = s.m < .5, c = X ? s.y : s.x, at = X ? s.x : s.y;
      const cut = X ? t => [t, c, dome(t, c)] : t => [c, t, dome(c, t)], floor = X ? t => [t, c, 0] : t => [c, t, 0];
      const k = -2 * at, L = Math.min(.95, 1.6 / Math.hypot(1, k * .28)), z = dome(s.x, s.y);
      const tan = [-L, L].map(q => X ? v.at(at + q, c, z + k * q) : v.at(c, at + q, z + k * q)), P = v.at(s.x, s.y, z), F0 = v.at(s.x, s.y, 0);
      const ends = trace(v, cut, -2, 2);
      return area([[-2, -2], [2, -2], [2, 2], [-2, 2]].map(a => v.at(a[0], a[1], 0)), '#F8F2E7', 1, C.line)
        + surface(v, dome, X ? [-2, 2] : [-2, c], X ? [-2, c] : [-2, 2], 1, 9, 14)
        + area(ends.concat([v.at.apply(null, floor(2)), v.at.apply(null, floor(-2))]), C.fill, .3, C.gold)
        + stroke(ends, C.maroon, 3.4) + stroke([P, F0], C.axis, 1.5, ' stroke-dasharray="4 4"') + stroke(tan, C.orange, 3.4) + p.dot(P, { r: 6 })
        + p.label(v.at(2, 2, 0), X ? 'x \u2192' : '', C.ink, { dx: 34, dy: -34, size: 14 }) + p.label(v.at(-2, 2, 0), X ? '' : '\u2190 y', C.ink, { dx: 20, dy: 14, size: 14 });
    },
    read(s) {
      const X = s.m < .5, a = X ? s.x : s.y;
      return '$' + (X ? 'y = ' + num(s.y) + ' \\text{ is held still}' : 'x = ' + num(s.x) + ' \\text{ is held still}') + ' \\qquad f' + pt([s.x, s.y]) + ' = ' + num(dome(s.x, s.y)) + '$<br>$\\text{slope of the slice: } ' + (X ? 'f_x = -2x' : 'f_y = -2y') + ' = ' + num(-2 * a) + '$';
    },
    controls: [
      { type: 'choice', label: 'Slice', options: [{ t: 'Hold $y$ still', to: { m: 0 }, ms: 1, on: s => s.m < .5 }, { t: 'Hold $x$ still', to: { m: 1 }, ms: 1, on: s => s.m >= .5 }] },
      { type: 'range', key: 'x', label: '$x$', min: -1.8, max: 1.8, step: .1, fmt: v => txt(v, 1) },
      { type: 'range', key: 'y', label: '$y$', min: -1.8, max: 1.8, step: .1, fmt: v => txt(v, 1) }],
    anim: { dur: 7000, at(s, t) { s.x = snap(keys(t, [[0, -1.4], [.45, 1.4], [.6, 1.4], [1, 1]]), .02); s.y = snap(keys(t, [[0, 1], [.6, 1], [.8, .4], [1, 1]]), .02); } },
    tip: 'Move $x$ along the slice, then change $y$ to cut somewhere else. Then hold $x$ still instead.'
  });

  /* ---------- 7.2 ---------- */
  const len = v => Math.hypot(v[0], v[1]);
  function ellipse(p, c, col, o) {   // the level curve x^2/2 + y^2 = c
    const r = []; for (let i = 0; i <= 72; i++) { const t = i * Math.PI / 36; r.push([Math.sqrt(2 * c) * Math.cos(t), Math.sqrt(c) * Math.sin(t)]); }
    return p.path(r, col, o);
  }
  add('gradient-map', {
    aria: 'Oval level curves around the point (0, 0). An arrow at a movable point shows the gradient. It crosses the level curve at a right angle.',
    view: { x: [-3.5, 3.5], y: [-2.4, 2.4], w: 460 },
    state: { p: [2, 1] },
    base: p => p.grid() + [.25, 1, 2, 3, 4, 5, 6].map(c => ellipse(p, c, C.shade, { w: 1.8 })).join(''),
    draw(s, p) {
      const [x, y] = s.p, g = [x, 2 * y], c = x * x / 2 + y * y;
      return (c > .002 ? ellipse(p, c, C.maroon, { w: 2.8 }) : '') + p.arrow([x, y], [x + g[0] / 3, y + g[1] / 3], C.orange) + (len(g) > .5 ? p.tip([x, y], [x + g[0] / 3, y + g[1] / 3], '\u2207f', C.orange) : '') + p.dot([x, y], { r: 6 });
    },
    read(s) {
      const [x, y] = s.p, g = [x, 2 * y];
      return '$f' + pt(s.p) + ' = ' + num(x * x / 2 + y * y) + ' \\qquad \\nabla f = ' + vec(g) + ' \\qquad \\lVert \\nabla f \\rVert ' + (Math.abs(len(g) - +len(g).toFixed(2)) < 1e-9 ? '=' : '\\approx') + ' ' + num(len(g)) + '$<br>' + (len(g) < 1e-6 ? 'Here the gradient is zero: this is the lowest point.' : 'The arrow points uphill, across the level curve.');
    },
    handles: [{ label: 'Point on the map', step: .1, at: s => s.p, set(s, x, y) { s.p = [clamp(snap(x, .1), -2.4, 2.4), clamp(snap(y, .1), -1.4, 1.4)]; } }],
    anim: { dur: 7500, at(s, t) { const a = lerp(0, 2 * Math.PI, seg(t, .04, .96)) + Math.atan2(Math.SQRT2, 2), r = Math.sqrt(3); s.p = t >= 1 ? [2, 1] : [Math.SQRT2 * r * Math.cos(a), r * Math.sin(a)]; } },
    tip: 'Drag the point. Where the level curves are close together, the arrow is long.'
  });

  const BEST = Math.atan2(9, 12) * 180 / Math.PI;
  const rate = d => 12 * Math.cos(d * Math.PI / 180) + 9 * Math.sin(d * Math.PI / 180);
  const near = (d, a) => Math.abs((((d - a) % 360) + 540) % 360 - 180) < .55;
  // Whole degrees, except that the four special directions snap to their exact angle
  const settle = d => { for (const a of [BEST, BEST + 90, BEST + 180, BEST + 270]) if (near(d, a)) return a; return Math.round(d); };
  const wind = d => ((d % 360) + 360) % 360;
  add('direction-dial', {
    aria: 'Level curves of x squared times y. At the point (3, 2) the gradient points up and to the right. A second arrow of length 1 turns around the point.',
    view: { x: [.8, 5.4], y: [.4, 3.8], w: 440 },
    state: { d: 0 },
    base(p) {
      let o = '';
      [2, 5, 9, 13, 24, 32, 42, 54, 68].forEach(c => { o += p.curve(x => c / (x * x), .8, 5.4, C.shade, { w: 1.8 }); });
      return o + p.curve(x => 18 / (x * x), .8, 5.4, C.maroon, { w: 2.4 }) + p.label([1.95, 3.35], 'f = 18', C.maroon, { dx: 14, dy: -14, size: 13 });
    },
    draw(s, p) {
      const a = s.d * Math.PI / 180, o = [3, 2], u = [3 + Math.cos(a), 2 + Math.sin(a)], g = [4.2, 2.9], r = [];
      for (let i = 0; i <= 60; i++) r.push([3 + Math.cos(i * Math.PI / 30), 2 + Math.sin(i * Math.PI / 30)]);
      return p.path(r, C.axis, { w: 1.2, o: .6 }) + p.arrow(o, g, C.orange) + p.tip(o, g, '\u2207f', C.orange) + p.arrow(o, u, C.maroon) + (near(s.d, BEST) ? p.label(u, 'u', C.maroon, { dx: 12, dy: 20 }) : p.tip(o, u, 'u', C.maroon)) + p.dot(o, { r: 6 });
    },
    read(s) {
      const a = s.d * Math.PI / 180, r = rate(s.d), c = Math.cos(a), n = Math.sin(a);
      const say = near(s.d, BEST) ? 'Along the gradient: <b>the fastest increase</b>.' : near(s.d, BEST + 180) ? 'Opposite to the gradient: <b>the fastest decrease</b>.' : near(s.d, BEST + 90) || near(s.d, BEST + 270) ? 'At a right angle, along the level curve: <b>no change</b>.' : r > 0 ? 'The function increases in this direction.' : 'The function decreases in this direction.';
      return '$\\nabla f \\cdot \\mathbf{u} = 12' + '(' + num(c) + ') + 9(' + num(n) + ') \\approx ' + num(r, 1) + '$<br>' + say;
    },
    handles: [{ label: 'Direction u', step: .1, at: s => [3 + Math.cos(s.d * Math.PI / 180), 2 + Math.sin(s.d * Math.PI / 180)], set(s, x, y) { s.d = wind(settle(wind(Math.atan2(y - 2, x - 3) * 180 / Math.PI))); }, text: s => Math.round(s.d) + ' degrees' }],
    controls: [
      { type: 'range', key: 'd', label: 'Direction', min: 0, max: 360, step: 1, fmt: v => Math.round(v) + '\u00B0' },
      { type: 'choice', label: 'Go to', options: [{ t: 'Along $\\nabla f$', to: { d: BEST }, on: s => near(s.d, BEST) }, { t: 'At 90\u00B0', to: { d: BEST + 90 }, on: s => near(s.d, BEST + 90) || near(s.d, BEST + 270) }, { t: 'Opposite', to: { d: BEST + 180 }, on: s => near(s.d, BEST + 180) }] }],
    anim: { dur: 9000, at(s, t) { s.d = t >= 1 ? BEST : wind(lerp(0, 360 + BEST, seg(t, .04, .97))); } },
    tip: 'Turn $\\mathbf{u}$ and look for the largest rate, then for the directions where the rate is 0.'
  });

  /* ---------- 7.3 ---------- */
  const cub = x => x * x * x - 3 * x;
  add('extrema', {
    aria: 'The curve y = x cubed minus 3x with a maximum at (-1, 2) and a minimum at (1, -2). A point with a tangent line moves along it.',
    view: { x: [-2.5, 2.5], y: [-3.2, 3.2], w: 420, sy: .68 },
    state: { x: -2 },
    draw(s, p) {
      const x = s.x, y = cub(x), m = 3 * x * x - 3, L = .85 / Math.hypot(1, m * .68), flat = Math.abs(m) < .001;
      return p.dash([-1, 0], [-1, 2]) + p.dash([1, 0], [1, -2]) + p.curve(cub, -2.2, -1, C.maroon) + p.curve(cub, -1, 1, C.gold) + p.curve(cub, 1, 2.2, C.maroon)
        + p.label([-1, 2], 'maximum', C.ink, { dy: -20, size: 14 }) + p.label([1, -2], 'minimum', C.ink, { dy: 20, size: 14 }) + p.line([x - L, y - m * L], [x + L, y + m * L], C.orange, { w: flat ? 5 : 3.6 }) + p.dot([x, y], { r: 6 });
    },
    read(s) {
      const x = s.x, m = 3 * x * x - 3, flat = Math.abs(m) < .001;
      return "$f'(" + num(x) + ') = ' + num(m) + " \\qquad f''(" + num(x) + ') = ' + num(6 * x) + '$<br>' + (flat ? (x < 0 ? "Slope 0 and $f'' < 0$: <b>a local maximum</b>." : "Slope 0 and $f'' > 0$: <b>a local minimum</b>.") : m > 0 ? 'Positive slope: the graph goes up.' : 'Negative slope: the graph goes down.');
    },
    handles: [{ label: 'Point on the graph', step: .1, at: s => [s.x, cub(s.x)], set(s, x) { s.x = clamp(snap(x, .1), -2, 2); }, text: s => 'x = ' + txt(s.x) }],
    controls: [{ type: 'range', key: 'x', label: '$x$', min: -2, max: 2, step: .1, fmt: v => txt(v, 1) }],
    anim: { dur: 8500, at(s, t) { s.x = snap(keys(t, [[0, -2], [.25, -1], [.4, -1], [.68, 1], [.8, 1], [.9, 1.6], [1, 1]]), .02); } },
    tip: 'Find the two places where the tangent line is level.'
  });

  add('fence', {
    aria: 'Left: a garden along a wall, x meters deep and 40 minus 2x meters wide. Right: the graph of its area, an arch with its top at x = 10.',
    view: { w: 500, h: 262 }, max: 620,
    state: { x: 2 },
    base(p) {
      const X = x => 262 + x * 11, Y = a => 222 - a * .88; let g = '';
      for (let i = 0; i <= 20; i += 5) g += '<path d="M' + X(i) + ' 28V222" stroke="' + C.grid + '"/><text x="' + X(i) + '" y="239" text-anchor="middle">' + i + '</text>';
      for (let a = 0; a <= 200; a += 50) g += '<path d="M262 ' + Y(a) + 'H482" stroke="' + C.grid + '"/>' + (a ? '<text x="256" y="' + (Y(a) + 4) + '" text-anchor="end">' + a + '</text>' : '');
      let w = '<rect x="16" y="26" width="196" height="16" fill="' + C.shade + '" stroke="' + C.orange + '" stroke-width="1.6"/>';
      for (let i = 0; i < 6; i++) w += '<path d="M' + (44 + i * 28) + ' 26v16" stroke="' + C.orange + '" stroke-width="1.6"/>';
      const c = []; for (let i = 0; i <= 60; i++) c.push([X(i / 3), Y(i / 3 * (40 - 2 * i / 3))]);
      return '<g font-size="12" fill="' + C.axis + '">' + g + '</g><path d="M262 28V222H482" fill="none" stroke="' + C.axis + '" stroke-width="1.5"/>' + stroke(c, C.maroon, 3) + w + p.label([114, 16], 'wall', C.orange, { size: 13 }) + p.label([372, 254], 'x (m)', C.axis, { size: 12, dy: -5 }) + p.label([302, 12], 'area (m\u00B2)', C.axis, { size: 12 });
    },
    draw(s, p) {
      const x = s.x, W = (40 - 2 * x) * 4.6, h = x * 9, l = 114 - W / 2, A = x * (40 - 2 * x), q = [262 + x * 11, 222 - A * .88], m = (40 - 4 * x) * .88 / 11, L = 46 / Math.hypot(1, m);
      return '<rect x="' + l.toFixed(1) + '" y="42" width="' + W.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + C.green + '" fill-opacity=".16"/>' + stroke([[l, 42], [l, 42 + h], [l + W, 42 + h], [l + W, 42]], C.gold, 5)
        + p.label([l + W / 2, 42 + h], txt(40 - 2 * x, 1) + ' m', C.ink, { dy: 16, size: 14 }) + (h > 24 ? p.label([l, 42 + h / 2], txt(x, 1) + ' m', C.ink, { dx: W > 104 ? 30 : -26, size: 14 }) : '')
        + stroke([[q[0] - L, q[1] + m * L], [q[0] + L, q[1] - m * L]], C.orange, 3.2) + p.dot(q, { r: 6 });
    },
    read(s) { const x = s.x, m = 40 - 4 * x; return '$A(' + num(x) + ') = ' + num(x) + ' \\cdot ' + num(40 - 2 * x) + ' = ' + num(x * (40 - 2 * x)) + " \\qquad A'(" + num(x) + ') = ' + num(m) + '$<br>' + (Math.abs(m) < .001 ? 'The slope is 0: <b>the largest area</b>.' : m > 0 ? 'The slope is positive, so a larger $x$ gives more area.' : 'The slope is negative, so $x$ is already too large.'); },
    controls: [{ type: 'range', key: 'x', label: 'Side $x$', min: 1, max: 19, step: .5, fmt: v => txt(v, 1) + ' m' }],
    anim: { dur: 7000, at(s, t) { s.x = snap(keys(t, [[0, 2], [.55, 18], [.65, 18], [1, 10]]), .1); } },
    tip: 'The fence always has 40 m. Only the shape changes.'
  });

  /* ---------- 7.4 ---------- */
  add('three-shapes', {
    aria: 'A surface with a flat point in the middle. It can be a bowl, a dome or a saddle. Two slices through the middle are marked.',
    view: { w: 440, h: 310 }, max: 540,
    state: { a: 1, b: 1, turn: 25 },
    base: () => '',
    draw(s, p) {
      const v = space({ cx: 220, cy: 158 + 30 * (s.a + s.b), u: 114, h: 42, turn: s.turn * Math.PI / 180 }), f = (x, y) => s.a * x * x + s.b * y * y, R = 1.15, O = v.at(0, 0, 0);
      const sx = trace(v, t => [t, 0, f(t, 0)], -R, R), sy = trace(v, t => [0, t, f(0, t)], -R, R);
      return surface(v, f, [-R, R], [-R, R], -2.4, 2.4, 14) + stroke(sx, C.maroon, 3.4) + stroke(sy, C.green, 3.4) + p.dot(O, { r: 6.5 }) + p.label(sx[40], 'x', C.maroon, { dx: 12, dy: -8 }) + p.label(sy[40], 'y', C.green, { dx: -12, dy: -8 });
    },
    read(s) {
      const a = 2 * s.a, b = 2 * s.b, D = a * b;
      return '$f_{xx} = ' + num(a, 1) + ' \\qquad f_{yy} = ' + num(b, 1) + ' \\qquad D = ' + num(D, 1) + '$<br>' + (Math.abs(D) < .05 ? '$D = 0$: the test does not decide.' : D < 0 ? '$D < 0$: up along one slice, down along the other. <b>A saddle point.</b>' : a > 0 ? '$D > 0$ and $f_{xx} > 0$: both slices bend up. <b>A minimum.</b>' : '$D > 0$ and $f_{xx} < 0$: both slices bend down. <b>A maximum.</b>');
    },
    controls: [
      { type: 'choice', label: 'Surface', options: [['Bowl', 1, 1], ['Dome', -1, -1], ['Saddle', 1, -1]].map(q => ({ t: q[0], to: { a: q[1], b: q[2] }, ms: 1100, on: s => Math.abs(s.a - q[1]) + Math.abs(s.b - q[2]) < .01 })) },
      { type: 'range', key: 'turn', label: 'Turn', min: 0, max: 360, step: 1, fmt: v => Math.round(v) + '\u00B0' }],
    anim: { dur: 10000, at(s, t) { s.a = keys(t, [[0, 1], [.22, 1], [.38, -1], [.6, -1], [.76, 1], [1, 1]]); s.b = keys(t, [[0, 1], [.22, 1], [.38, -1], [1, -1]]); s.turn = lerp(25, 385, seg(t, 0, 1)) % 360; if (t >= 1) s.turn = 25; } },
    tip: 'Follow the two marked slices through the middle on each surface.'
  });

  const DATA = [[0, 1], [1, 2], [2, 6]];
  add('fit-line', {
    aria: 'Three data points, a line, and a square on each vertical gap between a point and the line.',
    view: { x: [-1, 4.4], y: [-1, 7.4], w: 420, sy: .56 },
    state: { w: .5, b: 3 },
    draw(s, p) {
      const at = x => s.w * x + s.b;
      return DATA.map(q => { const e = at(q[0]) - q[1], k = Math.abs(e) * .56; return Math.abs(e) < .01 ? '' : p.poly([[q[0], q[1]], [q[0] + k, q[1]], [q[0] + k, q[1] + e], [q[0], q[1] + e]], C.orange, { f: .25 }); }).join('')
        + p.line([-1, at(-1)], [4.4, at(4.4)], C.maroon) + DATA.map(q => p.dot(q, { r: 6 })).join('');
    },
    read(s) {
      const e = DATA.map(q => s.w * q[0] + s.b - q[1]), E = e.reduce((a, v) => a + v * v, 0), g = [10 * s.w + 6 * s.b - 28, 6 * s.w + 6 * s.b - 18], z = Math.abs(g[0]) + Math.abs(g[1]) < .001;
      return '$E = ' + e.map(v => num(v * v)).join(' + ') + ' = ' + num(E) + '$<br>$E_w = ' + num(g[0], 1) + ' \\qquad E_b = ' + num(g[1], 1) + '$ ' + (z ? '&nbsp; <b>The smallest error.</b>' : '');
    },
    controls: [
      { type: 'range', key: 'w', label: 'Slope $w$', min: -1, max: 4, step: .1, fmt: v => txt(v, 1) },
      { type: 'range', key: 'b', label: 'Height $b$', min: -1, max: 4, step: .1, fmt: v => txt(v, 1) },
      { type: 'choice', label: 'Line', quiet: true, options: [{ t: 'Show the best line', to: { w: 2.5, b: .5 }, on: s => Math.abs(s.w - 2.5) + Math.abs(s.b - .5) < .001 }] }],
    anim: { dur: 6500, at(s, t) { s.w = keys(t, [[0, .5], [.45, 2], [.55, 2], [1, 2.5]]); s.b = keys(t, [[0, 3], [.15, 3], [.55, 1.5], [1, .5]]); if (t < 1) { s.w = snap(s.w, .01); s.b = snap(s.b, .01); } else { s.w = 2.5; s.b = .5; } } },
    tip: 'Try to make the total area as small as you can by hand first.'
  });
})();
