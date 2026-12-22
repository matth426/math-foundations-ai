/* Week 3 figures: inequalities (3.1), summation (3.2), functions and graphs (3.3) */
(function () {
  'use strict';
  const { add, C, seg, clamp, lerp, keys, snap, num, txt, ease } = MFIG;
  const yes = b => b ? '<b class="yes">True</b>' : '<b class="no">False</b>';

  /* ---------- 3.1 number lines ---------- */
  function numline(name, o) {
    const [a, b] = o.range, u = 392 / (b - a), X = v => 24 + (v - a) * u, Y = 46;   // pixels per unit, x and the line's height
    add(name, {
      aria: o.aria, view: { x: [a - 14 / u, b + 14 / u], y: [0, 1], w: 440, sy: 80 / u },
      state: { x: o.start, seen: o.start },
      base(p) {
        let d = '<path d="M8 ' + Y + 'H432M14 ' + (Y - 6) + 'L8 ' + Y + 'L14 ' + (Y + 6) + 'M426 ' + (Y - 6) + 'L432 ' + Y + 'L426 ' + (Y + 6) + '" stroke="' + C.axis + '" stroke-width="1.6" fill="none"/>';
        for (let i = a; i <= b; i++) d += '<path d="M' + X(i) + ' ' + (Y - 6) + 'v12" stroke="' + C.axis + '" stroke-width="1.4"/><text x="' + X(i) + '" y="' + (Y + 27) + '" text-anchor="middle" font-size="14" fill="' + C.ink + '">' + txt(i) + '</text>';
        return d;
      },
      draw(s) {
        const to = Math.min(s.seen, o.hi == null ? Infinity : o.hi); let d = '';
        if (to >= o.lo) {
          const end = o.hi == null && s.seen >= b ? 430 : X(to);
          d += '<path d="M' + X(o.lo) + ' ' + Y + 'H' + end + '" stroke="' + C.orange + '" stroke-width="7"/>';
          if (end === 430) d += '<path d="M434 ' + Y + 'l-13 -9v18z" fill="' + C.orange + '"/>';
          d += '<circle cx="' + X(o.lo) + '" cy="' + Y + '" r="7" fill="' + C.orange + '" stroke="' + C.orange + '" stroke-width="2.6"/>';
        }
        if (o.hi != null && s.seen >= o.hi) d += '<circle cx="' + X(o.hi) + '" cy="' + Y + '" r="7" fill="#fff" stroke="' + C.orange + '" stroke-width="2.6"/>';
        return d + '<path d="M' + X(s.x) + ' ' + (Y - 25) + 'V' + (Y - 5) + '" stroke="' + (o.ok(s.x) ? C.green : '#A3271A') + '" stroke-width="2.5"/>';
      },
      read: s => o.read(num(s.x), s.x) + ' &nbsp; ' + yes(o.ok(s.x)),
      handles: [{ label: 'Test value x', step: o.step, at: s => [s.x, .89], set(s, x) { s.x = clamp(snap(x, o.step), a, b); s.seen = b; }, text: s => 'x = ' + txt(s.x) }],
      controls: [{ type: 'range', key: 'x', label: 'Test $x$', min: a, max: b, step: o.step, go: () => ({ from: { seen: b }, to: { seen: b }, ms: 1 }) }],
      anim: { dur: 8000, at(s, t) { const end = seg(t, .82, 1); s.seen = lerp(a, b, Math.min(1, t / .8)); s.x = t < .8 ? snap(s.seen, o.step) : snap(lerp(b, o.end, end), o.step); if (t >= 1) s.seen = b; } },
      tip: 'Drag the marker to test a value. The values that make the inequality true are orange.'
    });
  }
  numline('ineq-ray', {
    aria: 'Number line from 0 to 7. A marker tests values of x, and the values from 3 up make 7 minus 2x at most 1.', range: [0, 7], start: 0, end: 3, step: .5, lo: 3, hi: null, ok: x => x >= 3,
    read: (n, x) => '$7 - 2(' + n + ') = ' + num(7 - 2 * x) + '$. &nbsp; Is $' + num(7 - 2 * x) + ' \\le 1$?'
  });
  numline('ineq-interval', {
    aria: 'Number line from negative 4 to 5. A marker tests values of x, and the values from negative 2 up to, but not including, 3 make the compound inequality true.', range: [-4, 5], start: -4, end: 3, step: .5, lo: -2, hi: 3, ok: x => x >= -2 && x < 3,
    read: (n, x) => '$2(' + n + ') + 3 = ' + num(2 * x + 3) + '$. &nbsp; Is $-1 \\le ' + num(2 * x + 3) + ' < 9$?'
  });

  const quad = x => x * x - 5 * x + 6;
  add('quad-ineq', {
    aria: 'Parabola y = x squared minus 5x plus 6 with a point that moves along it. Between 2 and 3 the curve is below the x-axis.',
    view: { x: [-.5, 5.5], y: [-1, 7], w: 420, sy: .58 },
    state: { x: 0 },
    draw(s, p) {
      const y = quad(s.x), neg = y < -1e-9, c = neg ? C.green : C.maroon;
      return p.curve(quad, -.5, 5.5, C.maroon) + p.line([2, 0], [3, 0], C.orange, { w: 6 }) + p.curve(quad, 2, 3, C.orange, { w: 4.5 })
        + p.dash([s.x, 0], [s.x, y], c, { w: 2 }) + p.hole([2, 0], C.orange) + p.hole([3, 0], C.orange) + p.dot([s.x, y], { r: 6 });
    },
    read: s => '$x = ' + num(s.x) + '$ gives $x^2 - 5x + 6 = ' + num(quad(s.x)) + '$. &nbsp; Less than 0? ' + (quad(s.x) < -1e-9 ? '<b class="yes">Yes</b>' : '<b class="no">No</b>'),
    handles: [{ label: 'Test value x', step: .1, at: s => [s.x, quad(s.x)], set(s, x) { s.x = clamp(snap(x, .1), 0, 5); }, text: s => 'x = ' + txt(s.x) }],
    controls: [{ type: 'range', key: 'x', label: 'Test $x$', min: 0, max: 5, step: .1 }],
    anim: { dur: 8000, at(s, t) { s.x = snap(keys(t, [[0, 0], [.45, 2], [.55, 2], [.75, 3], [.82, 3], [1, 2.5]]), .05); } },
    tip: 'Slide the point through 2 and 3 and watch the sign change.'
  });

  /* ---------- 3.2 summation ---------- */
  const XS = [4, 7, 1, 8];
  add('sigma', {
    aria: 'Summation notation with its parts labeled, and the list 4, 7, 1, 8 being added one term at a time as the index i goes from 1 to 4.',
    view: { w: 460, h: 262 }, max: 560,
    state: { i: 0 },
    base: () => '',
    draw(s) {
      const i = Math.min(4, Math.floor(s.i + 1e-6)), on = i > 0, it = (x, y, z, t, c, a) => '<text x="' + x + '" y="' + y + '" font-size="' + z + '" font-style="italic" text-anchor="' + (a || 'middle') + '" fill="' + c + '" font-family="Newsreader,serif">' + t + '</text>';
      const note = (x, y, t, a) => '<text x="' + x + '" y="' + y + '" font-size="14" text-anchor="' + a + '" fill="' + C.ink + '">' + t + '</text>';
      let o = '<path d="M244 72V58H190L222 96L190 134H244V120" stroke="' + C.maroon + '" stroke-width="6" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
        + it(217, 44, 24, 'n = 4', i === 4 ? C.maroon : C.orange) + it(217, 164, 24, on ? 'i = ' + i : 'i = 1', C.orange)
        + '<text x="268" y="108" font-size="40" font-style="italic" fill="' + C.maroon + '" font-family="Newsreader,serif">x<tspan font-size="24" dy="8" fill="' + C.orange + '">' + (on ? i : 'i') + '</tspan></text>'
        + '<path d="M146 38H174M146 158H176M308 96H332" stroke="' + C.fill + '" stroke-width="2"/>' + note(138, 43, 'stop here', 'end') + note(138, 156, 'the index i', 'end') + note(138, 173, 'starts at 1', 'end') + note(340, 92, 'the term to add', 'start') + note(340, 110, 'for each i', 'start');
      let sum = 0;
      XS.forEach((v, k) => {
        const x = 62 + k * 62, a = k < i; if (a) sum += v;
        o += '<rect x="' + x + '" y="196" width="50" height="40" rx="7" fill="' + (k === i - 1 ? C.fill : a ? '#F3E7C0' : '#fff') + '" stroke="' + (a ? C.gold : '#D3C4AC') + '" stroke-width="1.8"/><text x="' + (x + 25) + '" y="222" text-anchor="middle" font-size="18" font-weight="600" fill="' + C.ink + '">' + v + '</text><text x="' + (x + 25) + '" y="252" text-anchor="middle" font-size="12.5" font-style="italic" font-family="Newsreader,serif" fill="' + C.axis + '">x<tspan font-size="9" dy="3">' + (k + 1) + '</tspan></text>';
      });
      return o + '<text x="352" y="211" font-size="13" text-anchor="middle" fill="' + C.axis + '">sum so far</text><text x="352" y="239" font-size="26" font-weight="600" text-anchor="middle" fill="' + C.maroon + '">' + sum + '</text>';
    },
    read(s) {
      const i = Math.min(4, Math.floor(s.i + 1e-6)), l = XS.slice(0, i);
      if (!i) return 'The list is $x_1 = 4,\\; x_2 = 7,\\; x_3 = 1,\\; x_4 = 8$.';
      return '$' + l.map((v, k) => 'x_' + (k + 1)).join(' + ') + (i > 1 ? ' = ' + l.join(' + ') : '') + ' = ' + l.reduce((a, b) => a + b, 0) + '$';
    },
    controls: [{ type: 'range', key: 'i', label: 'Index $i$', min: 0, max: 4, step: 1, fmt: v => v < 1 ? 'start' : String(Math.min(4, Math.floor(v + 1e-6))) }],
    anim: { dur: 7500, at(s, t) { s.i = t >= 1 ? 4 : Math.min(4, Math.floor(t * 5.2)); } },
    tip: 'Each step puts the next value of $i$ into the term and adds it.'
  });

  /* ---------- 3.3 functions ---------- */
  add('machine', {
    aria: 'A function machine for f of x = 2x + 1. The input goes in on the left and the output comes out on the right.',
    view: { w: 460, h: 130 }, max: 560,
    state: { x: 0, ph: 0 },
    base: () => '<path d="M20 61H142M318 61H440" stroke="' + C.line + '" stroke-width="20" stroke-linecap="round"/><text x="60" y="24" font-size="13" text-anchor="middle" fill="' + C.axis + '">input</text><text x="400" y="24" font-size="13" text-anchor="middle" fill="' + C.axis + '">output</text>',
    draw(s) {
      const ball = (x, v, c) => '<circle cx="' + x.toFixed(1) + '" cy="61" r="21" fill="' + c + '"/><text x="' + x.toFixed(1) + '" y="67.5" text-anchor="middle" font-size="18" font-weight="600" fill="#fff">' + txt(v) + '</text>';
      const a = seg(s.ph, 0, .42), b = seg(s.ph, .55, 1), hum = s.ph > .4 && s.ph < .6 ? 3 : 0, v = Math.round(s.x);
      return (a < 1 ? ball(lerp(42, 200, a), v, C.gold) : '') + (b > 0 ? ball(lerp(260, 402, b), 2 * v + 1, C.orange) : '')
        + '<rect x="' + (150 - hum) + '" y="' + (22 - hum) + '" width="' + (160 + 2 * hum) + '" height="' + (78 + 2 * hum) + '" rx="12" fill="' + C.maroon + '"/><text x="230" y="68" font-size="22" text-anchor="middle" fill="#fff" font-style="italic" font-family="Newsreader,serif">f(x) = 2x + 1</text>';
    },
    read: s => '$f(' + num(s.x, 0) + ') = 2(' + num(s.x, 0) + ') + 1' + (s.ph > .55 ? ' = ' + num(2 * Math.round(s.x) + 1) : ' = \\;?') + '$',
    controls: [{ type: 'range', key: 'x', label: 'Input $x$', min: -5, max: 5, step: 1, go: () => ({ from: { ph: 0 }, to: { ph: 1 }, ms: 1500 }) }],
    anim: { dur: 8800, at(s, t) { const q = Math.min(3.999, t * 4); s.x = Math.floor(q); s.ph = t >= 1 ? 1 : Math.min(1, (q % 1) * 1.25); } },
    tip: 'Choose an input and work out the output before it comes out.'
  });

  const up = x => x * x / 2 - 2;
  add('vline', {
    aria: 'A vertical line sweeps across a graph. Marked points show where it meets the graph.',
    view: { x: [-3, 3], y: [-3.6, 3], w: 400, sy: .8 },
    state: { k: 0, x: -2.5 },
    draw(s, p) {
      const side = []; for (let i = -40; i <= 40; i++) side.push([up(i / 12.5), i / 12.5]);
      const hits = meet(s), many = hits.length > 1;
      return (s.k ? p.path(side.filter(q => q[0] <= 3), C.maroon) : p.curve(up, -3, 3, C.maroon)) + p.line([s.x, -3.6], [s.x, 3], many ? '#A3271A' : C.gold, { w: 2.4, dash: '7 5' }) + hits.map(y => p.dot([s.x, y], { r: 6 })).join('');
    },
    read(s) {
      const h = meet(s), n = h.length, where = n ? ': $y ' + (Math.abs(h[0] * 100 - Math.round(h[0] * 100)) < 1e-6 ? '= ' : '\\approx ') + num(h[0]) + '$' + (n > 1 ? ' and $y \\approx ' + num(h[1]) + '$' : '') : '';
      return 'At $x = ' + num(s.x) + '$ the line meets the graph ' + ['<b>nowhere</b>', '<b class="yes">once</b>', '<b class="no">twice</b>'][n] + where + '.<br>' + (s.k ? 'One input with two outputs: <b>not a function</b>.' : 'Never more than one output: <b>a function</b>.');
    },
    handles: [{ label: 'Vertical line', step: .1, at: s => [s.x, -3.3], set(s, x) { s.x = clamp(snap(x, .1), -2.5, 2.5); }, text: s => 'x = ' + txt(s.x) }],
    controls: [{ type: 'choice', label: 'Graph', options: [{ t: 'opens up', from: { k: 0 }, to: { k: 0 }, on: s => !s.k }, { t: 'opens sideways', from: { k: 1 }, to: { k: 1 }, on: s => !!s.k }] }, { type: 'range', key: 'x', label: 'Line at $x$', min: -2.5, max: 2.5, step: .1 }],
    anim: { dur: 9000, at(s, t) { s.k = t < .5 ? 0 : 1; const q = t < .5 ? t * 2 : t * 2 - 1; s.x = snap(q < 1 ? lerp(-2.5, 2.5, ease(q)) : 2.5, .05); if (t >= 1) s.x = 1; } },
    tip: 'Drag the line across both graphs.'
  });
  function meet(s) { if (!s.k) return [up(s.x)]; const q = 2 * (s.x + 2); return q < -1e-9 ? [] : q < 1e-9 ? [0] : [Math.sqrt(q), -Math.sqrt(q)]; }

  const FAM = [
    { t: 'Linear', f: s => x => s.m * x + s.b, tex: s => 'y = ' + num(s.m) + 'x' + sg(s.b), note: s => s.m > 0 ? 'A straight line that rises.' : s.m < 0 ? 'A straight line that falls.' : 'With $m = 0$ the line is flat, so $x$ has no effect.' },
    { t: 'Quadratic', f: s => x => s.a * x * x + s.p * x + s.q, tex: s => 'y = ' + co(s.a) + 'x^2' + (s.p ? (s.p < 0 ? ' - ' : ' + ') + co(Math.abs(s.p)) + 'x' : '') + sg(s.q), note: s => s.a > 0 ? 'A parabola that opens up.' : s.a < 0 ? 'A parabola that opens down.' : 'With $a = 0$ there is no $x^2$, so this is a line and not a parabola.' },
    { t: 'Exponential', f: s => x => Math.pow(s.e, x), tex: s => 'y = ' + num(s.e) + '^x', note: s => s.e > 1 ? 'It grows: slow at first, then steeper and steeper.' : s.e < 1 ? 'It decays toward 0.' : 'Base 1 is not allowed: $1^x$ is always 1.' },
    { t: 'Logarithmic', f: s => x => x > 0 && s.g !== 1 ? Math.log(x) / Math.log(s.g) : NaN, tex: s => 'y = \\log_{' + num(s.g) + '} x', note: s => s.g > 1 ? 'It rises: steep at first, then flatter and flatter.' : s.g < 1 ? 'With a base below 1 it falls.' : 'Base 1 is not allowed, so there is no graph.' }];
  function sg(v) { return v ? (v < 0 ? ' - ' : ' + ') + num(Math.abs(v)) : ''; }
  function co(v) { return v === 1 ? '' : v === -1 ? '-' : num(v); }
  const sl = (k, key, label, min, max, step) => ({ type: 'range', key, label, min, max, step, when: s => s.k === k });
  add('families', {
    aria: 'Graph of the chosen function family. The sliders change the numbers in its formula.',
    view: { x: [-4, 6], y: [-4, 6], w: 420, sy: .82 },
    state: { k: 0, pen: 0, m: 2, b: 1, a: 1, p: -4, q: 3, e: 2, g: 2 },
    draw(s, p) {
      const lo = s.k === 3 ? .002 : -4, f = FAM[s.k].f(s), x = lerp(lo, 6, s.pen);
      let o = '';
      if (s.k === 3) { const q = []; for (let i = 0; i <= 240; i++) { const u = lo + (6 - lo) * Math.pow(i / 240, 2) * s.pen, y = f(u); if (isFinite(y) && Math.abs(y) < 9) q.push([u, y]); } o = p.path(q, C.maroon); }
      else o = p.curve(f, lo, x, C.maroon);
      const y = f(x); return o + (s.pen < 1 && Math.abs(y - 1) < 5 ? p.dot([x, y], { r: 5 }) : '');
    },
    read: s => '$' + FAM[s.k].tex(s) + '$<br>' + FAM[s.k].note(s),
    controls: [{ type: 'choice', label: 'Family', quiet: true, options: FAM.map((q, i) => ({ t: q.t, from: { k: i, pen: 0 }, to: { pen: 1 }, ms: 1300, on: s => s.k === i })) },
      sl(0, 'm', 'Slope $m$', -3, 3, .5), sl(0, 'b', 'Intercept $b$', -3, 4, .5), sl(1, 'a', '$a$', -2, 2, .5), sl(1, 'p', '$b$', -5, 5, 1), sl(1, 'q', '$c$', -3, 5, 1), sl(2, 'e', 'Base $b$', .25, 4, .25), sl(3, 'g', 'Base $b$', .25, 4, .25)],
    anim: { dur: 10000, at(s, t) { const q = Math.min(3.999, t * 4); s.k = Math.floor(q); s.pen = t >= 1 ? 1 : seg(q % 1, 0, .75); } },
    tip: 'Pick a family, then move the sliders to see what each number does.'
  });

  const par2 = x => x * x - 4 * x + 3;
  add('parabola', {
    aria: 'Parabola y = x squared minus 4x plus 3 with its axis of symmetry x = 2. A point and its mirror image move along the curve.',
    view: { x: [-1, 5], y: [-2, 6], w: 400, sy: .62 },
    state: { x: -.4 },
    draw(s, p) {
      const y = par2(s.x), m = 4 - s.x, top = Math.abs(s.x - 2) < .01;
      return p.dash([2, -2], [2, 6]) + p.curve(par2, -1, 5, C.maroon) + (top ? '' : p.dash([s.x, y], [m, y], C.orange, { w: 1.8 }) + p.dot([m, y], { c: C.orange }))
        + p.dot([2, -1], { r: 3.4 }) + p.dot([1, 0], { r: 3.4 }) + p.dot([3, 0], { r: 3.4 }) + p.dot([0, 3], { r: 3.4 }) + p.label([2, -1], 'vertex (2, \u22121)', C.maroon, { dy: 20, dx: 62, size: 14 }) + p.dot([s.x, y], { r: 6 });
    },
    read(s) {
      const x = s.x, n = Math.abs(x - 2) < .01 ? 'the <b>vertex</b>, the lowest point' : Math.abs(x - 1) < .01 || Math.abs(x - 3) < .01 ? 'an <b>$x$-intercept</b>. The other one is its mirror image.' : Math.abs(x) < .01 ? 'the <b>$y$-intercept</b>' : '$' + num(4 - x) + '$ gives the same output, as far from 2 on the other side.';
      return '$f(' + num(x) + ') = ' + num(par2(x)) + '$<br>' + (n[0] === '$' ? n : 'This is ' + n + (/\.$/.test(n) ? '' : '.'));
    },
    handles: [{ label: 'Point on the parabola', step: .1, at: s => [s.x, par2(s.x)], set(s, x) { s.x = clamp(snap(x, .1), -.5, 4.5); }, text: s => 'x = ' + txt(s.x) }],
    controls: [{ type: 'choice', label: 'Go to', options: [['vertex', 2], ['$x$-intercept', 1], ['$y$-intercept', 0]].map(q => ({ t: q[0], to: { x: q[1] }, on: s => Math.abs(s.x - q[1]) < .01 })) }],
    anim: { dur: 8500, at(s, t) { s.x = snap(keys(t, [[0, -.4], [.12, 0], [.28, 0], [.45, 1], [.62, 1], [.82, 2], [1, 2]]), .02); } },
    tip: 'Drag the point. The orange point is its mirror image in the dashed line.'
  });

  add('exp-log', {
    aria: 'The curves y = 2 to the x and y = log base 2 of x. A point on one and its mirror image on the other move together across the line y = x.',
    view: { x: [-3, 5], y: [-3, 5], w: 390 },
    state: { a: -2.8, seen: -2.8 },
    draw(s, p) {
      const q = [], r = [], b = Math.pow(2, s.a); for (let i = 0; i <= 120; i++) { const u = lerp(-3, s.seen, i / 120); q.push([u, Math.pow(2, u)]); r.push([Math.pow(2, u), u]); }
      return p.dash([-3, -3], [5, 5]) + p.path(q, C.maroon) + p.path(r, C.orange) + p.dash([s.a, b], [b, s.a], C.ink, { w: 1.5 }) + p.label([1.15, 3.6], 'y = 2\u02E3', C.maroon, { dx: -10 }) + p.label([3.7, 1.2], 'y = log\u2082 x', C.orange, { dy: 14 }) + p.dot([s.a, b], { r: 6 }) + p.dot([b, s.a], { c: C.orange, r: 6 });
    },
    read(s) { const b = Math.pow(2, s.a), e = Math.abs(b * 100 - Math.round(b * 100)) < 1e-6 ? '=' : '\\approx', B = num(b); return '$2^{' + num(s.a) + '} ' + e + ' ' + B + '$ &nbsp; so &nbsp; $\\log_2 ' + B + ' ' + e + ' ' + num(s.a) + '$<br>$(' + num(s.a) + ', ' + B + ')$ and $(' + B + ', ' + num(s.a) + ')$ are mirror images.'; },
    handles: [{ label: 'Point on the exponential curve', step: .5, at: s => [s.a, Math.pow(2, s.a)], set(s, x) { s.a = clamp(snap(x, .5), -2.5, 2); s.seen = 2.5; }, text: s => 'x = ' + txt(s.a) }],
    controls: [{ type: 'range', key: 'a', label: 'Exponent', min: -2.5, max: 2, step: .5, go: () => ({ from: { seen: 2.5 }, to: { seen: 2.5 }, ms: 1 }) }],
    anim: { dur: 7000, at(s, t) { s.seen = lerp(-2.8, 2.5, seg(t, 0, .72)); s.a = t < .72 ? Math.min(s.seen, 2.3) : lerp(2.3, 1, seg(t, .75, 1)); if (t >= 1) s.a = 1; } },
    tip: 'Move the gold point and watch the two coordinates trade places.'
  });
})();
