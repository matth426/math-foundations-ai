/* Week 6 figures: limits (6.1), the derivative (6.2), the product rule (6.3), the chain rule (6.4) */
(function () {
  'use strict';
  const { add, C, seg, clamp, lerp, keys, snap, num, txt } = MFIG;

  /* ---------- 6.1 ---------- */
  // Two points at distance h from a, one on each side. The slider holds e, with h = 10^(-e).
  const gap = e => +Math.pow(10, -e).toPrecision(e % 1 ? 2 : 1);
  const near = { type: 'range', key: 'e', label: 'Distance from', min: 0, max: 3, step: .1, fmt: e => num(gap(+(+e).toFixed(1)), 4) };
  const H = s => gap(+s.e.toFixed(1));

  add('limit-hole', {
    aria: 'The line y = x + 1 with a hole at (1, 2). Two points, one from each side, move toward the hole.',
    view: { x: [-1, 4], y: [-1, 4], w: 400, sy: .78 },
    state: { e: 0 },
    draw(s, p) {
      const h = Math.pow(10, -s.e), l = [1 - h, 2 - h], r = [1 + h, 2 + h];
      return p.dash([1, 0], [1, 2]) + p.dash([0, 2], [1, 2]) + p.curve(x => x + 1, -1, 3, C.maroon) + p.dash([l[0], 0], l, C.gold) + p.dash([r[0], 0], r, C.orange) + p.dash(l, [0, l[1]], C.gold) + p.dash(r, [0, r[1]], C.orange) + p.dot(l) + p.dot(r, { c: C.orange }) + p.hole([1, 2], C.maroon) + p.label([1, 2], '(1, 2)', C.ink, { dx: 34, dy: 14 });
    },
    read(s) { const h = H(s); return '$f(' + num(1 - h, 4) + ') = ' + num(2 - h, 4) + ' \\qquad f(' + num(1 + h, 4) + ') = ' + num(2 + h, 4) + '$<br>' + (h <= .011 ? 'Both sides get as close to 2 as you like, so the limit is 2.' : 'Bring both points closer to $x = 1$.'); },
    controls: [Object.assign({}, near, { label: 'Distance from $x = 1$' })],
    anim: { dur: 6500, at(s, t) { s.e = 3 * seg(t, .06, .96); } },
    tip: 'The points can come as close as you like, but $f(1)$ itself does not exist.'
  });

  add('limit-jump', {
    aria: 'A step function: height 1 to the left of x = 2 and height 3 from x = 2 on. Two points move toward x = 2 from the two sides and end at different heights.',
    view: { x: [-1, 5], y: [-1, 4], w: 400, sy: .82 },
    state: { e: -.18 },
    draw(s, p) {
      const h = Math.pow(10, -s.e);
      return p.dash([2, -1], [2, 4]) + p.line([-1, 1], [2, 1], C.maroon) + p.line([2, 3], [5, 3], C.orange) + p.hole([2, 1], C.maroon) + p.dot([2, 3], { r: 5.4, c: C.orange }) + p.label([.2, 1], 'left: 1', C.maroon, { dy: -16 }) + p.label([4, 3], 'right: 3', C.orange, { dy: -16 }) + p.dot([2 - h, 1], { r: 6 }) + p.dot([2 + h, 3], { r: 6 });
    },
    read(s) { const h = H({ e: Math.max(0, s.e) }); return '$f(' + num(2 - h, 4) + ') = 1 \\qquad f(' + num(2 + h, 4) + ') = 3$<br>' + (h <= .011 ? 'The left limit is 1 and the right limit is 3, so there is no limit at 2.' : 'Bring both points closer to $x = 2$.'); },
    controls: [Object.assign({}, near, { label: 'Distance from $x = 2$' })],
    anim: { dur: 5500, at(s, t) { s.e = lerp(-.18, 3, seg(t, .06, .96)); } },
    tip: 'However close the points get, their heights stay 2 apart.'
  });

  const sig = x => 1 / (1 + Math.exp(-x));
  add('sigmoid', {
    aria: 'The sigmoid curve rises from near 0 to near 1. A point moves along it.',
    view: { x: [-8, 8], y: [-.25, 1.25], w: 460, sy: 4 },
    state: { x: -7.5 },
    base: p => '<path d="M10 ' + p.Y(0) + 'H450M' + p.X(0) + ' 10V' + (p.H - 10) + '" stroke="' + C.axis + '" stroke-width="1.5"/>' + p.dash([-8, 1], [8, 1]) + '<g font-size="11.5" fill="' + C.axis + '" text-anchor="middle">' + [-6, -4, -2, 2, 4, 6].map(i => '<text x="' + p.X(i) + '" y="' + (p.Y(0) + 15) + '">' + txt(i) + '</text>').join('') + '<text x="' + (p.X(0) - 9) + '" y="' + (p.Y(1) - 6) + '">1</text></g>',
    draw: (s, p) => p.curve(sig, -8, 8, C.orange) + p.dash([s.x, 0], [s.x, sig(s.x)], C.maroon) + p.dash([0, sig(s.x)], [s.x, sig(s.x)], C.maroon) + p.dot([s.x, sig(s.x)], { r: 6 }),
    read(s) { const y = sig(s.x); return 'Score $x = ' + num(s.x, 1) + '$ gives $\\sigma(x) ' + (s.x === 0 ? '= 0.5' : '\\approx ' + num(y, 4)) + '$<br>' + (s.x > 4 ? 'Close to 1, but never 1.' : s.x < -4 ? 'Close to 0, but never 0.' : 'Between 0 and 1.'); },
    handles: [{ label: 'Point on the sigmoid curve', step: .5, at: s => [s.x, sig(s.x)], set(s, x) { s.x = clamp(snap(x, .1), -7.5, 7.5); }, text: s => 'x = ' + txt(s.x, 1) }],
    controls: [{ type: 'range', key: 'x', label: 'Score $x$', min: -7.5, max: 7.5, step: .1, fmt: v => txt(v, 1) }],
    anim: { dur: 7000, at(s, t) { s.x = snap(keys(t, [[0, -7.5], [.7, 7.5], [.8, 7.5], [1, 0]]), .1); } },
    tip: 'Slide the score as far as it goes in both directions.'
  });

  /* ---------- 6.2 ---------- */
  const sq = x => x * x;
  add('secant', {
    aria: 'The curve y = x squared with a line through (1, 1) and a second point. As the second point slides toward (1, 1), the line turns into the tangent line.',
    view: { x: [-1, 3], y: [-1, 5], w: 400, sy: .62 },
    state: { h: 1 },
    draw(s, p) {
      const h = s.h, b = 1 + h, m = 2 + h, L = (c, col, o) => p.line([-1, 1 - 2 * c], [3, 1 + 2 * c], col, o), zero = Math.abs(h) < 1e-6;
      return p.curve(sq, -1, 2.3, C.maroon) + L(2, C.orange, { w: 2, dash: '7 6', o: zero ? 0 : .6 }) + L(m, zero ? C.orange : C.gold) + (Math.abs(h) > .12 ? p.dash([1, 1], [b, 1], C.ink) + p.dash([b, 1], [b, sq(b)], C.ink) + p.label([1 + h / 2, 1], 'h', C.ink, { dy: h > 0 ? 14 : -12, size: 14 }) : '') + p.dot([1, 1], { r: 6 }) + p.label([1, 1], '(1, 1)', C.ink, { dx: h < 0 ? 34 : -34, dy: -8, size: 14 });
    },
    read(s) { const h = s.h, d = Math.abs(h) < .1 ? 3 : 2; return Math.abs(h) < 1e-6 ? 'At $h = 0$ the formula gives $\\frac{0}{0}$. The slopes approach 2, the slope of the <b>tangent line</b>.' : '$\\text{slope} = \\frac{f(1 + h) - f(1)}{h} = \\frac{' + num(sq(1 + h) - 1, d + 1) + '}{' + num(h, d) + '} = ' + num(2 + h, d) + '$'; },
    handles: [{ label: 'Second point on the curve', step: .05, at: s => [1 + s.h, sq(1 + s.h)], set(s, x) { s.h = clamp(snap(x - 1, .05), -1.5, 1.2); }, text: s => 'h = ' + txt(s.h) }],
    controls: [{ type: 'range', key: 'h', label: 'Gap $h$', min: -1.5, max: 1.2, step: .05 }],
    anim: { dur: 6500, at(s, t) { s.h = t >= 1 ? 0 : Math.max(.01, lerp(1, .01, seg(t, .12, .92))); } },
    tip: 'Slide the second point toward $(1, 1)$, from the right and then from the left.'
  });

  add('corner', {
    aria: 'The graph of the absolute value of x, a V with a corner at 0. A point moves along it and shows the slope.',
    view: { x: [-3, 3], y: [-1, 3], w: 400, sy: .85 },
    state: { x: -2.6 },
    draw(s, p) {
      const x = s.x, y = Math.abs(x), z = y < 1e-6, L = (m, c, o) => p.line([x - .8, y - .8 * m], [x + .8, y + .8 * m], c, Object.assign({ w: 7 }, o));
      return p.path([[-3, 3], [0, 0], [3, 3]], C.maroon) + (z ? p.dash([-.8, .8], [.8, -.8], C.gold, { w: 4 }) + p.dash([-.8, -.8], [.8, .8], C.orange, { w: 4 }) : L(x < 0 ? -1 : 1, x < 0 ? C.gold : C.orange, { o: .55 })) + p.label([-2, 2], 'slope \u22121', C.gold, { dx: -34, dy: 26 }) + p.label([2, 2], 'slope 1', C.orange, { dx: 34, dy: 26 }) + p.dot([x, y], { r: 6 });
    },
    read: s => Math.abs(s.x) < 1e-6 ? 'At $x = 0$ the left side says $-1$ and the right side says 1.<br><b>There is no derivative at 0.</b>' : 'At $x = ' + num(s.x) + '$ the slope is $' + (s.x < 0 ? -1 : 1) + '$.<br>&nbsp;',
    handles: [{ label: 'Point on the graph', step: .1, at: s => [s.x, Math.abs(s.x)], set(s, x) { s.x = clamp(snap(x, .1), -2.7, 2.7); }, text: s => 'x = ' + txt(s.x) }],
    controls: [{ type: 'range', key: 'x', label: '$x$', min: -2.7, max: 2.7, step: .1 }],
    anim: { dur: 6500, at(s, t) { s.x = t >= 1 ? 0 : snap(keys(t, [[0, -2.6], [.55, 2.6], [.65, 2.6], [1, 0]]), .02); } },
    tip: 'Move the point through the corner.'
  });

  /* ---------- 6.3 ---------- */
  add('product-rect', {
    aria: 'A rectangle with sides f = 4 and g = 3. Both sides grow by h, which adds a strip on the right, a strip at the bottom and a small corner.',
    view: { w: 330, h: 262 }, max: 440,
    state: { h: 0 },
    base: () => '',
    draw(s) {
      const x = 42, y = 30, k = 45, a = 4 * k, b = 3 * k, d = s.h * k;
      const r = (X, Y, w, h, f, o, st, e) => '<rect x="' + X + '" y="' + Y + '" width="' + Math.max(0, w).toFixed(1) + '" height="' + Math.max(0, h).toFixed(1) + '" fill="' + f + '" fill-opacity="' + o + '" stroke="' + st + '" stroke-width="2"' + (e || '') + '/>';
      const t = (X, Y, q, c, z) => '<text x="' + X.toFixed(1) + '" y="' + Y.toFixed(1) + '" text-anchor="middle" font-size="' + (z || 16) + '" font-weight="600" fill="' + c + '">' + q + '</text>';
      return r(x, y, a, b, C.maroon, .14, C.maroon) + r(x + a, y, d, b, C.orange, .3, C.orange) + r(x, y + b, a, d, C.fill, .3, C.gold) + r(x + a, y + b, d, d, C.ink, .55, C.ink)
        + t(x + a / 2, y + b / 2 + 6, 'f \u00B7 g', C.maroon, 19) + t(x + a / 2, y - 9, 'f = 4', C.ink) + t(x - 21, y + b / 2 + 6, 'g = 3', C.ink, 14)
        + (d > 40 ? t(x + a + d / 2, y + b / 2 + 6, '\u0394f \u00B7 g', C.orange, 14) : '') + (d > 17 ? t(x + a / 2, y + b + d / 2 + 5, 'f \u00B7 \u0394g', C.gold, 15) + t(x + a + d / 2, y - 9, '\u0394f', C.ink) + t(x - 19, y + b + d / 2 + 5, '\u0394g', C.ink) : '');
    },
    read(s) { const h = s.h; return h < .005 ? 'Both sides start to grow by the same amount $h$.<br>&nbsp;' : '$\\text{strips: } 3h + 4h = ' + num(7 * h, 3) + ' \\qquad \\text{corner: } h^2 = ' + num(h * h, 4) + '$<br>The corner is ' + num(100 * h / (7 + h), 1) + '% of what was added.'; },
    controls: [{ type: 'range', key: 'h', label: 'Growth $h$', min: .01, max: 1, step: .01 }],
    anim: { dur: 7500, at(s, t) { s.h = keys(t, [[0, 0], [.3, 1], [.45, 1], [.8, .1], [.86, .1], [1, .5]]); if (t >= 1) s.h = .5; } },
    tip: 'Make $h$ small. The corner shrinks much faster than the strips.'
  });

  /* ---------- 6.4 ---------- */
  // Three boxes joined by two arrows, with a dot that travels along them while s.ph runs from 0 to 1
  function chain(s, names, vals, ops) {
    const col = [C.maroon, C.gold, C.orange]; let o = '';
    [10, 230, 450].forEach((x, i) => {
      const on = clamp(1 - Math.abs(s.ph * 2 - i) * 3, 0, 1);
      o += '<rect x="' + x + '" y="22" width="116" height="68" rx="10" fill="' + col[i] + '" fill-opacity="' + (.05 + .2 * on).toFixed(2) + '" stroke="' + col[i] + '" stroke-width="2.4"/><text x="' + (x + 58) + '" y="46" text-anchor="middle" font-size="19" font-weight="600" fill="' + col[i] + '">' + names[i] + '</text><text x="' + (x + 58) + '" y="77" text-anchor="middle" font-size="25" font-weight="600" fill="' + C.ink + '">' + vals[i] + '</text>';
      if (i < 2) { const f = clamp(s.ph * 2 - i, 0, 1); o += '<path d="M' + (x + 124) + ' 57H' + (x + 202) + '" stroke="' + C.ink + '" stroke-width="2.4"/><path d="M' + (x + 212) + ' 57l-12 -6.5v13z" fill="' + C.ink + '"/><text x="' + (x + 168) + '" y="42" text-anchor="middle" font-size="18" fill="' + C.ink + '">' + ops[i] + '</text>' + (f > .02 && f < .98 ? '<circle cx="' + (x + 126 + 76 * f).toFixed(1) + '" cy="57" r="7" fill="' + C.fill + '" stroke="' + C.ink + '" stroke-width="1.3"/>' : ''); }
    });
    return o;
  }
  const go = () => ({ from: { ph: 0 }, to: { ph: 1 }, ms: 900 });
  add('chain-fuel', {
    aria: 'Distance gives fuel, times 0.02, and fuel gives cost, times 60. The three values change together.',
    view: { w: 576, h: 104 }, max: 640,
    state: { d: 0, ph: 0 }, base: () => '',
    draw: s => chain(s, ['distance', 'fuel', 'cost'], [Math.round(s.d) + ' km', (Math.round(s.d) * .02).toFixed(2) + ' L', '\u20B1' + (Math.round(s.d) * 1.2).toFixed(2)], ['\u00D7 0.02', '\u00D7 60']),
    read(s) { const d = Math.round(s.d); return '$60 \\cdot 0.02 \\cdot ' + d + ' = ' + (1.2 * d).toFixed(2) + '$ pesos for ' + d + ' km<br>Each extra kilometer adds 0.02 liters, and so $60 \\cdot 0.02 = 1.20$ pesos.'; },
    controls: [{ type: 'range', key: 'd', label: 'Distance', min: 0, max: 50, step: 1, fmt: v => Math.round(v) + ' km', go }],
    anim: { dur: 7000, at(s, t) { const q = Math.min(3.999, t * 4); s.d = Math.floor(q) + 1; s.ph = t >= 1 ? 1 : seg(q % 1, 0, .85); } },
    tip: 'Slide the distance and watch the fuel and the cost follow.'
  });
  add('chain-model', {
    aria: 'The weight w gives the prediction p = 2w, and the prediction gives the error E = (p minus 6) squared.',
    view: { w: 576, h: 104 }, max: 640,
    state: { w: 5, ph: 0 }, base: () => '',
    draw(s) { const p = 2 * s.w; return chain(s, ['weight w', 'p = 2w', 'error E'], [txt(s.w), txt(p), txt((p - 6) * (p - 6))], ['\u00D7 2', '(p \u2212 6)\u00B2']); },
    read(s) { const p = 2 * s.w, r = 2 * (p - 6); return '$\\frac{dp}{dw} = 2 \\qquad \\frac{dE}{dp} = 2(' + num(p) + ' - 6) = ' + num(r) + ' \\qquad \\frac{dE}{dw} = ' + (r < 0 ? '(' + num(r) + ')' : num(r)) + ' \\cdot 2 = ' + num(2 * r) + '$'; },
    controls: [{ type: 'range', key: 'w', label: 'Weight $w$', min: 0, max: 5, step: .25, go }],
    anim: { dur: 7000, at(s, t) { const q = Math.min(3.999, t * 4); s.w = [5, 4, 3, 2][Math.floor(q)]; s.ph = t >= 1 ? 1 : seg(q % 1, 0, .8); } },
    tip: 'Find the weight that makes both the error and its rate 0.'
  });
})();
