/* Week 8 figures: area under a curve (8.1), the definite integral (8.2), the fundamental theorem (8.3), using integrals (8.4) */
(function () {
  'use strict';
  const { add, C, seg, clamp, lerp, keys, snap, num, txt } = MFIG;

  const d2 = pts => 'M' + pts.map(q => q[0].toFixed(1) + ' ' + q[1].toFixed(1)).join('L');
  const stroke = (pts, c, w, e) => '<path d="' + d2(pts) + '" fill="none" stroke="' + c + '" stroke-width="' + w + '" stroke-linecap="round" stroke-linejoin="round"' + (e || '') + '/>';
  const area = (pts, c, o) => '<path d="' + d2(pts) + 'Z" fill="' + c + '" fill-opacity="' + o + '"/>';
  // Points of the graph of f from a to b
  const graph = (f, a, b, n) => { const r = []; for (let i = 0; i <= (n || 60); i++) { const x = lerp(a, b, i / (n || 60)); r.push([x, f(x)]); } return r; };
  // The region between two graphs, as a closed list of points
  const region = (f, g, a, b) => graph(f, a, b).concat(graph(g, a, b).reverse());
  const zero = () => 0;
  const about = (v, d) => (Math.abs(v - +(+v).toFixed(d)) < 1e-9 ? '= ' : '\\approx ') + num(v, d);

  /* ---------- 8.1 ---------- */
  const speed = t => t < 2 ? 3 * t : t < 5 ? 6 : 6 - 2 * (t - 5);
  const gone = t => t < 2 ? 1.5 * t * t : t < 5 ? 6 + 6 * (t - 2) : 33 - (8 - t) * (8 - t);
  const TX = t => 46 + t * 54, TY = v => 172 - v * 23;
  add('trip', {
    aria: 'The speed of a tricycle against time: up to 6 meters per second in 2 seconds, level until 5 seconds, down to 0 at 8 seconds. The area under the graph is shaded up to the current time, and a tricycle moves along a road below.',
    view: { w: 500, h: 262 }, max: 620,
    state: { t: 0 },
    base(p) {
      let g = '';
      for (let t = 0; t <= 8; t++) g += '<path d="M' + TX(t) + ' 34V172" stroke="' + C.grid + '"/><text x="' + TX(t) + '" y="188" text-anchor="middle">' + t + '</text>';
      for (let v = 0; v <= 6; v += 2) g += '<path d="M46 ' + TY(v) + 'H478" stroke="' + C.grid + '"/>' + (v ? '<text x="39" y="' + (TY(v) + 4) + '" text-anchor="end">' + v + '</text>' : '');
      let road = '<path d="M46 240H478" stroke="' + C.axis + '" stroke-width="3" stroke-linecap="round"/>';
      for (let m = 0; m <= 33; m += 11) road += '<path d="M' + (46 + m * 12.4) + ' 236v8" stroke="' + C.axis + '" stroke-width="2"/><text x="' + (46 + m * 12.4) + '" y="256" text-anchor="middle">' + m + ' m</text>';
      return '<g font-size="12" fill="' + C.axis + '">' + g + road + '</g><path d="M46 34V172H478" fill="none" stroke="' + C.axis + '" stroke-width="1.5"/>' + p.label([84, 18], 'speed (m/s)', C.axis, { size: 12 }) + p.label([452, 200], 'time (s)', C.axis, { size: 12 });
    },
    draw(s, p) {
      const t = s.t, line = u => [TX(u), TY(speed(u))], x = 46 + gone(t) * 12.4;
      const under = [0].concat([2, 5].filter(k => k < t), [t]).map(line);
      return area(under.concat([[TX(t), 172], [TX(0), 172]]), C.fill, .4) + stroke([0, 2, 5, 8].map(line), C.maroon, 3) + stroke([[TX(t), 172], line(t)], C.orange, 2.6) + p.dot(line(t), { r: 6 })
        + '<g transform="translate(' + x.toFixed(1) + ' 238)"><path d="M-15 -8V-20H3L9 -8Z" fill="' + C.orange + '"/><path d="M-13 -20H4" stroke="' + C.maroon + '" stroke-width="3" stroke-linecap="round"/><g fill="' + C.ink + '"><circle cx="-10" cy="-5" r="5"/><circle cx="7" cy="-5" r="5"/></g></g>';
    },
    read(s) { return '$\\text{time } ' + num(s.t, 1) + ' \\text{ s} \\qquad \\text{speed } ' + num(speed(s.t), 1) + ' \\text{ m/s} \\qquad \\text{distance } ' + num(gone(s.t), 1) + ' \\text{ m}$<br>The distance so far is the shaded area.'; },
    controls: [{ type: 'range', key: 't', label: 'Time', min: 0, max: 8, step: .1, fmt: v => txt(v, 1) + ' s' }],
    anim: { dur: 7000, at(s, t) { s.t = snap(lerp(0, 8, clamp(t / .96, 0, 1)), .02); } },
    tip: 'Move the time. When does the area grow fastest?'
  });

  const sq = x => x * x;
  add('rectangles', {
    aria: 'The parabola y = x squared from 0 to 3 with rectangles of equal width under it.',
    view: { x: [-.5, 3.5], y: [-1.1, 9.9], w: 420, sy: .3 },
    state: { n: 3, k: 0 },
    base: p => p.grid({ y: 3 }),
    draw(s, p) {
      const n = Math.round(s.n), w = 3 / n; let r = '', d = '';
      for (let i = 0; i < n; i++) {
        const h = sq((i + s.k) * w);
        r += p.poly([[i * w, 0], [i * w, h], [(i + 1) * w, h], [(i + 1) * w, 0]], C.orange, { f: .24 });
        if (n <= 12) d += p.dot([(i + s.k) * w, h], { r: 3.6 });
      }
      return r + p.curve(sq, 0, 3, C.maroon) + d;
    },
    read(s) {
      const n = Math.round(s.n), w = 3 / n; let t = 0;
      for (let i = 0; i < n; i++) t += sq((i + s.k) * w) * w;
      const name = s.k < .01 ? 'L' : s.k > .99 ? 'R' : 'M', e = t - 9;
      return '$n = ' + n + ' \\qquad \\Delta x ' + about(w, 3) + ' \\qquad ' + name + '_{' + n + '} ' + about(t, 3) + '$<br>The exact area is 9. This sum is ' + (e < 0 ? 'too small' : 'too large') + ' by about ' + num(Math.abs(e), Math.abs(e) < .01 ? 4 : 2) + '.';
    },
    controls: [
      { type: 'choice', label: 'Height from', options: [['Left end', 0], ['Midpoint', .5], ['Right end', 1]].map(q => ({ t: q[0], to: { k: q[1] }, ms: 500, on: s => Math.abs(s.k - q[1]) < .01 })) },
      { type: 'range', key: 'n', label: 'Rectangles $n$', min: 1, max: 60, step: 1, fmt: v => String(Math.round(v)) }],
    anim: { dur: 9000, at(s, t) {
      s.k = keys(t, [[0, 0], [.12, 0], [.2, 1], [.34, 1], [.42, 0], [.72, 0], [.8, .5], [1, .5]]);
      s.n = Math.round(keys(t, [[0, 3], [.44, 3], [.72, 24], [.8, 24], [1, 12]]));
    } },
    tip: 'Compare left and right ends for the same $n$. Then make $n$ larger.'
  });

  /* ---------- 8.2 ---------- */
  const fall = x => 4 - x;
  add('signed-area', {
    aria: 'The falling line y = 4 minus x. The region between the line and the axis from a to b is shaded: gold above the axis, orange below it.',
    view: { x: [-.8, 7.8], y: [-3.9, 4.9], w: 440, sy: .74 },
    state: { a: 0, b: 6 },
    draw(s, p) {
      const lo = Math.min(s.a, s.b), hi = Math.max(s.a, s.b), m = clamp(4, lo, hi);
      const part = (u, v, c, o) => v - u < .001 ? '' : p.poly([[u, 0], [u, fall(u)], [v, fall(v)], [v, 0]], c, { f: o });
      return part(lo, m, C.fill, .42) + part(m, hi, C.orange, .3) + p.line([-.6, 4.6], [7.6, -3.6], C.maroon)
        + (m - lo > 1.4 ? p.label([lo + (m - lo) * .32, (4 - lo) * .3], '+', C.gold, { size: 24 }) : '') + (hi - m > 1.1 ? p.label([m + (hi - m) * .68, (4 - hi) * .32], '\u2212', C.orange, { size: 24 }) : '')
        + p.dot([s.a, 0], { r: 6 }) + p.dot([s.b, 0], { r: 6 }) + p.label([s.a, 0], 'a', C.ink, { dy: s.a > 4 ? -18 : 28, dx: s.a < .3 ? 12 : 0 }) + p.label([s.b, 0], 'b', C.ink, { dy: s.b > 4 ? -18 : 28, dx: Math.abs(s.a - s.b) < .3 ? 16 : 0 });
    },
    read(s) {
      const lo = Math.min(s.a, s.b), hi = Math.max(s.a, s.b), m = clamp(4, lo, hi), F = x => 4 * x - x * x / 2, up = F(m) - F(lo), dn = F(m) - F(hi), sign = s.a > s.b ? -1 : 1;
      return '$\\text{above: } ' + num(up) + ' \\qquad \\text{below: } ' + num(dn) + '$<br>$\\int_{' + num(s.a) + '}^{' + num(s.b) + '} (4 - x)\\,dx = ' + (sign < 0 ? '-(' + num(up) + ' - ' + num(dn) + ')' : num(up) + ' - ' + num(dn)) + ' = ' + num(sign * (up - dn)) + '$' + (sign < 0 ? '<br>Here $a > b$, so the sign is reversed.' : '');
    },
    handles: [
      { label: 'Limit a', step: .5, at: s => [s.a, 0], set(s, x) { s.a = clamp(snap(x, .5), 0, 7); }, text: s => 'a = ' + txt(s.a) },
      { label: 'Limit b', step: .5, at: s => [s.b, 0], set(s, x) { s.b = clamp(snap(x, .5), 0, 7); }, text: s => 'b = ' + txt(s.b) }],
    controls: [
      { type: 'range', key: 'a', label: 'From $a$', min: 0, max: 7, step: .5, fmt: v => txt(v, 1) },
      { type: 'range', key: 'b', label: 'To $b$', min: 0, max: 7, step: .5, fmt: v => txt(v, 1) }],
    anim: { dur: 6500, at(s, t) { s.a = 0; s.b = t >= 1 ? 6 : snap(keys(t, [[0, 0], [.5, 4], [.62, 4], [1, 6]]), .05); } },
    tip: 'Find limits that make the integral 0. Then put $a$ to the right of $b$.'
  });

  /* ---------- 8.3 ---------- */
  const hill = t => 4 * t - t * t, grown = x => 2 * x * x - x * x * x / 3;
  const LX = t => 36 + t * 43, LY = v => 158 - v * 30, RX = t => 288 + t * 43, RY = v => 208 - v * 15.5;
  add('accumulate', {
    aria: 'Two graphs side by side. Left: the curve 4t minus t squared with the area from 0 to x shaded. Right: the value of that area as a function of x, with a tangent line at x.',
    view: { w: 500, h: 256 }, max: 640,
    state: { x: .4 },
    base(p) {
      let g = '';
      for (let i = 0; i <= 4; i++) g += '<path d="M' + LX(i) + ' 30V232M' + RX(i) + ' 30V232" stroke="' + C.grid + '"/>' + (i ? '<text x="' + LX(i) + '" y="' + (LY(0) + 15) + '" text-anchor="middle">' + i + '</text><text x="' + RX(i) + '" y="' + (RY(0) + 15) + '" text-anchor="middle">' + i + '</text>' : '');
      for (let v = 1; v <= 4; v++) g += '<path d="M36 ' + LY(v) + 'H232" stroke="' + C.grid + '"/><text x="30" y="' + (LY(v) + 4) + '" text-anchor="end">' + v + '</text>';
      for (let v = 2; v <= 10; v += 2) g += '<path d="M288 ' + RY(v) + 'H484" stroke="' + C.grid + '"/><text x="282" y="' + (RY(v) + 4) + '" text-anchor="end">' + v + '</text>';
      return '<g font-size="12" fill="' + C.axis + '">' + g + '</g>' + stroke([[36, LY(0)], [232, LY(0)]], C.axis, 1.5) + stroke([[36, 30], [36, 232]], C.axis, 1.5) + stroke([[288, RY(0)], [484, RY(0)]], C.axis, 1.5) + stroke([[288, 30], [288, 232]], C.axis, 1.5)
        + p.label([134, 12], 'height f(t)', C.maroon, { size: 14 }) + p.label([386, 12], 'area so far A(x)', C.gold, { size: 14 });
    },
    draw(s, p) {
      const x = s.x, L = graph(hill, 0, 4.5).map(q => [LX(q[0]), LY(q[1])]), put = (u, v) => graph(hill, u, v).map(q => [LX(q[0]), LY(q[1])]).concat([[LX(v), LY(0)], [LX(u), LY(0)]]);
      const R = graph(grown, 0, 4.5).map(q => [RX(q[0]), RY(q[1])]), done = graph(grown, 0, x).map(q => [RX(q[0]), RY(q[1])]);
      const m = hill(x) * 15.5 / 43, k = 40 / Math.hypot(1, m), P = [RX(x), RY(grown(x))], H = [LX(x), LY(hill(x))];
      return area(put(0, Math.min(x, 4)), C.fill, .42) + (x > 4 ? area(put(4, x), C.orange, .3) : '') + stroke(L, C.maroon, 3) + stroke([[LX(x), LY(0)], H], C.orange, 4) + p.dot(H, { r: 5.5 })
        + stroke(R, C.line, 3) + stroke(done, C.gold, 3.4) + stroke([[P[0] - k, P[1] + m * k], [P[0] + k, P[1] - m * k]], C.orange, 3.2) + p.dot(P, { r: 5.5 });
    },
    read(s) {
      const x = s.x, f = hill(x);
      return '$A(' + num(x) + ') ' + about(grown(x), 2) + ' \\qquad \\text{height } f(' + num(x) + ') = ' + num(f) + ' \\qquad \\text{slope of } A = ' + num(f) + '$<br>' + (Math.abs(f) < .001 ? 'The height is 0, so the area is not growing at this moment.' : f > 0 ? 'The height is positive, so the area is growing. The taller the strip, the faster it grows.' : 'Below the axis the strips subtract, so $A$ falls.');
    },
    controls: [{ type: 'range', key: 'x', label: 'Right end $x$', min: 0, max: 4.5, step: .1, fmt: v => txt(v, 1) }],
    anim: { dur: 8000, at(s, t) { s.x = t >= 1 ? 3 : snap(keys(t, [[0, .1], [.62, 4], [.7, 4], [.78, 4.5], [.84, 4.5], [1, 3]]), .02); } },
    tip: 'Where is $A$ steepest? Look at the height on the left at that $x$.'
  });

  /* ---------- 8.4 ---------- */
  const top = x => x + 2, part = x => x * x / 2 + 2 * x - x * x * x / 3 + 7 / 6;
  add('between', {
    aria: 'The line y = x + 2 above the parabola y = x squared. They meet at (-1, 1) and (2, 4). A vertical strip reaches from the parabola to the line.',
    view: { x: [-2.2, 3.2], y: [-.9, 5.6], w: 430, sy: .62 },
    state: { x: -1 },
    draw(s, p) {
      const x = s.x, w = .06;
      return p.poly(region(top, sq, -1, 2), C.fill, { f: .12, o: .8 }) + (x > -.995 ? p.poly(region(top, sq, -1, x), C.fill, { f: .4 }) : '')
        + p.curve(sq, -2.2, 2.35, C.maroon) + p.line([-2.2, -.2], [3.2, 5.2], C.orange)
        + p.poly([[x - w, sq(x)], [x - w, top(x)], [x + w, top(x)], [x + w, sq(x)]], C.ink, { f: .55 }) + p.dot([-1, 1]) + p.dot([2, 4])
        + p.label([-1.5, 3.1], 'x\u00B2', C.maroon, { dx: 26, size: 15 }) + p.label([2.75, 4], 'x + 2', C.orange, { dy: 6, size: 15 });
    },
    read(s) {
      const x = s.x;
      return '$\\text{height of the strip: } ' + num(top(x)) + ' - ' + num(sq(x)) + ' = ' + num(top(x) - sq(x)) + '$<br>$\\text{area from } {-1} \\text{ to } ' + num(x) + '\\text{: } ' + num(part(x)) + '$' + (x > 1.999 ? ' &nbsp; <b>The whole region.</b>' : '');
    },
    controls: [{ type: 'range', key: 'x', label: 'Strip at $x$', min: -1, max: 2, step: .1, fmt: v => txt(v, 1) }],
    anim: { dur: 6500, at(s, t) { s.x = t >= 1 ? 2 : snap(lerp(-1, 2, seg(t, .05, .95)), .02); } },
    tip: 'Move the strip. Where is it tallest?'
  });

  add('average', {
    aria: 'The parabola y = x squared from 0 to 3 and a level line at height h. The part of the region above the line and the gap below the line are shaded.',
    view: { x: [-.5, 3.7], y: [-1.1, 9.9], w: 420, sy: .3 },
    state: { h: 3 },
    base: p => p.grid({ y: 3 }),
    draw(s, p) {
      const h = s.h, c = Math.sqrt(h), flat = () => h;
      return p.poly([[0, 0], [0, h], [3, h], [3, 0]], C.fill, { f: .14 }) + (h > .02 ? p.poly(region(flat, sq, 0, c), C.green, { f: .28 }) : '') + (h < 8.98 ? p.poly(region(sq, flat, c, 3), C.orange, { f: .32 }) : '')
        + p.curve(sq, 0, 3, C.maroon) + p.line([0, h], [3, h], C.ink, { w: 2.6 }) + p.dash([c, 0], [c, h]) + p.dot([c, h], { r: 6 });
    },
    read(s) {
      const h = s.h, gap = 2 / 3 * Math.pow(h, 1.5), over = 9 - 3 * h + gap;
      return '$\\text{above the line: } ' + num(over) + ' \\qquad \\text{gap below it: } ' + num(gap) + '$<br>' + (Math.abs(h - 3) < .001 ? 'Both are equal: <b>3 is the average value</b>. The curve reaches it at $x = \\sqrt{3}$.' : h < 3 ? 'The rectangle has the area $' + num(3 * h) + '$, less than 9. The line is too low.' : 'The rectangle has the area $' + num(3 * h) + '$, more than 9. The line is too high.');
    },
    handles: [{ label: 'Height of the line', step: .1, at: s => [Math.sqrt(s.h), s.h], set(s, x, y) { s.h = clamp(snap(y, .1), 0, 9); }, text: s => 'h = ' + txt(s.h) }],
    controls: [{ type: 'range', key: 'h', label: 'Height $h$', min: 0, max: 9, step: .1, fmt: v => txt(v, 1) }],
    anim: { dur: 6500, at(s, t) { s.h = t >= 1 ? 3 : snap(keys(t, [[0, .5], [.45, 6.5], [.55, 6.5], [1, 3]]), .02); } },
    tip: 'Move the line until the two shaded parts have the same size.'
  });

  const wait = x => Math.exp(-x);
  add('share', {
    aria: 'The falling curve y = e to the minus x for x from 0 to 5. The area under it from a to b is shaded.',
    view: { x: [-.4, 5.4], y: [-.2, 1.15], w: 440, sy: 2.6 },
    state: { a: 0, b: 2 },
    draw(s, p) {
      const lo = Math.min(s.a, s.b), hi = Math.max(s.a, s.b);
      return (hi - lo > .005 ? p.poly(region(wait, zero, lo, hi), C.fill, { f: .42 }) : '') + p.curve(wait, 0, 5.3, C.maroon) + p.line([lo, 0], [lo, wait(lo)], C.orange, { w: 2.4 }) + p.line([hi, 0], [hi, wait(hi)], C.orange, { w: 2.4 })
        + (hi - lo > .75 ? p.label([lo + (hi - lo) * .36, wait(lo + (hi - lo) * .36) * .42], Math.round(100 * (wait(lo) - wait(hi))) + '%', C.ink, { size: 17 }) : '') + p.label([4.6, .1], 'seconds', C.axis, { size: 13, dy: -14 });
    },
    read(s) {
      const lo = Math.min(s.a, s.b), hi = Math.max(s.a, s.b), v = wait(lo) - wait(hi);
      return '$\\int_{' + num(lo) + '}^{' + num(hi) + '} e^{-x}\\,dx = e^{-' + num(lo) + '} - e^{-' + num(hi) + '} ' + (v === 0 ? '= 0' : '\\approx ' + num(v, 3)) + '$<br>About ' + num(100 * v, 0) + '% of the answers arrive between ' + num(lo) + ' and ' + num(hi) + ' seconds.';
    },
    controls: [
      { type: 'range', key: 'a', label: 'From $a$', min: 0, max: 5, step: .1, fmt: v => txt(v, 1) + ' s' },
      { type: 'range', key: 'b', label: 'To $b$', min: 0, max: 5, step: .1, fmt: v => txt(v, 1) + ' s' }],
    anim: { dur: 6000, at(s, t) { s.a = 0; s.b = t >= 1 ? 2 : snap(keys(t, [[0, 0], [.55, 5], [.68, 5], [1, 2]]), .02); } },
    tip: 'Which $b$ gives half of all answers? Then move $a$ as well.'
  });
})();
