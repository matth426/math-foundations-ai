/* Week 2 figures: Venn diagrams (Lesson 2.2) */
(function () {
  'use strict';
  const { add, C, seg, clamp, lerp, ease } = MFIG;
  const A = [125, 104], B = [195, 104], R = 66;
  const inA = n => n % 2 === 0, inB = n => n % 3 === 0;
  // Where each element of U = {1, ..., 10} belongs
  const HOME = { 1: [34, 70], 2: [80, 86], 3: [232, 84], 4: [106, 68], 5: [34, 148], 6: [160, 104], 7: [287, 160], 8: [80, 122], 9: [232, 124], 10: [106, 140] };
  const ring = c => '<circle cx="' + c[0] + '" cy="' + c[1] + '" r="' + R + '" fill="none" stroke="' + C.maroon + '" stroke-width="2.5"/>';
  const name = (x, y, t) => '<text x="' + x + '" y="' + y + '" font-size="20" font-style="italic" fill="' + C.maroon + '" font-family="Newsreader,serif">' + t + '</text>';
  const base = (a, b) => () => '<rect x="8" y="8" width="304" height="184" rx="3" fill="#fff" stroke="' + C.maroon + '" stroke-width="2"/>' + name(70, 48, a) + name(238, 48, b) + name(17, 29, 'U');
  // hot: 0 plain, 1 highlighted
  const chip = (n, x, y, hot, o) => '<g opacity="' + (o == null ? 1 : o) + '"><circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + (11 + hot * 2) + '" fill="' + (hot > .5 ? C.fill : '#fff') + '" stroke="' + (hot > .5 ? C.ink : '#D3C4AC') + '" stroke-width="1.3"/><text x="' + x.toFixed(1) + '" y="' + (y + 4.6).toFixed(1) + '" text-anchor="middle" font-size="13" font-weight="600" fill="' + C.ink + '">' + n + '</text></g>';

  add('venn-sort', {
    aria: 'Venn diagram. The numbers 1 to 10 move from a row below into the region where they belong.',
    view: { w: 320, h: 236 }, max: 460,
    state: { n: 0, k: 0 },
    base: base('A', 'B'),
    draw(s) {
      let o = ring(A) + ring(B);
      for (let i = 1; i <= 10; i++) {
        const t = ease(clamp((s.n - i + 1) / .6, 0, 1)), x0 = 21 + (i - 1) * 30.9;
        o += chip(i, lerp(x0, HOME[i][0], t), lerp(216, HOME[i][1], t), s.k === i ? 1 : 0);
      }
      return o;
    },
    read(s) {
      const n = s.k;
      if (!n) return 'Where does each number belong?<br>&nbsp;';
      const a = inA(n), b = inB(n);
      return 'Is ' + n + ' even? ' + (a ? '<b class="yes">Yes, so it is in</b> $A$.' : '<b class="no">No, so it is not in</b> $A$.') + '<br>Is ' + n + ' a multiple of 3? ' + (b ? '<b class="yes">Yes, so it is in</b> $B$.' : '<b class="no">No, so it is not in</b> $B$.');
    },
    controls: [{ type: 'choice', label: 'Check a number', options: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map(i => ({ t: String(i), to: { n: 10, k: i }, from: { k: i }, ms: 500, on: s => s.k === i })) }],
    anim: { dur: 15000, at(s, t) { s.n = t * 10; s.k = Math.min(10, Math.floor(t * 10) + 1); } },
    tip: 'Pick a number and decide where it goes before you read the answer.'
  });

  const OPS = [
    { t: '$A \\cup B$', word: 'Union: in $A$ or in $B$, or in both', set: n => inA(n) || inB(n) },
    { t: '$A \\cap B$', word: 'Intersection: in $A$ and in $B$', set: n => inA(n) && inB(n) },
    { t: '$A - B$', word: 'Difference: in $A$ but not in $B$', set: n => inA(n) && !inB(n) },
    { t: '$B - A$', word: 'Difference: in $B$ but not in $A$', set: n => inB(n) && !inA(n) },
    { t: "$A'$", word: 'Complement: in $U$ but not in $A$', set: n => !inA(n) }
  ];
  const one = i => OPS.map((q, j) => i === j ? 1 : 0);
  add('venn-ops', {
    aria: 'Venn diagram of A and B. The shaded part is the result of the chosen operation.',
    view: { w: 320, h: 200 }, max: 460,
    state: { k: 0, w: one(0) },
    base: base('A', 'B'),
    draw(s, p) {
      const c = (q, extra) => '<circle cx="' + q[0] + '" cy="' + q[1] + '" r="' + R + '" fill="' + C.shade + '"' + (extra || '') + '/>', id = p.id;
      const cut = (n, q) => '<mask id="' + id + n + '"><rect width="320" height="200" fill="#fff"/><circle cx="' + q[0] + '" cy="' + q[1] + '" r="' + R + '" fill="#000"/></mask>';
      const shapes = [c(A) + c(B), c(A, ' clip-path="url(#' + id + 'cb)"'), c(A, ' mask="url(#' + id + 'nb)"'), c(B, ' mask="url(#' + id + 'na)"'), '<rect x="9" y="9" width="302" height="182" fill="' + C.shade + '" mask="url(#' + id + 'na)"/>'];
      let o = '<defs><clipPath id="' + id + 'cb"><circle cx="' + B[0] + '" cy="' + B[1] + '" r="' + R + '"/></clipPath>' + cut('na', A) + cut('nb', B) + '</defs>';
      shapes.forEach((q, i) => { if (s.w[i] > .01) o += '<g opacity="' + s.w[i].toFixed(3) + '">' + q + '</g>'; });
      o += ring(A) + ring(B) + name(70, 48, 'A') + name(238, 48, 'B') + name(17, 29, 'U');
      for (let i = 1; i <= 10; i++) { const on = OPS.reduce((q, op, j) => q + s.w[j] * (op.set(i) ? 1 : 0), 0); o += chip(i, HOME[i][0], HOME[i][1], on, .35 + .65 * on); }
      return o;
    },
    read(s) { const q = OPS[s.k], l = []; for (let i = 1; i <= 10; i++) if (q.set(i)) l.push(i); return q.word + '<br>' + q.t.replace(/\$$/, '') + ' = \\{' + l.join(', ') + '\\}$'; },
    controls: [{ type: 'choice', label: 'Operation', quiet: true, options: OPS.map((q, i) => ({ t: q.t, from: { k: i }, to: { w: one(i) }, ms: 450, on: s => s.k === i })) }],
    anim: { dur: 11000, at(s, t) { const x = Math.min(4.999, t * 5), i = Math.floor(x), f = t >= 1 ? 1 : clamp((x - i) / .25, 0, 1); s.k = i; s.w = one(i).map((v, j) => v * (i ? f : 1) + (j === i - 1 ? 1 - f : 0)); } },
    tip: 'Choose an operation. The gold numbers are the elements of the result.'
  });

  const STEPS = [
    '30 watched a comedy, 20 watched a drama, and 8 watched both.',
    'Start inside: $|C \\cap D| = 8$.',
    'Comedy only: $30 - 8 = 22$. Drama only: $20 - 8 = 12$.',
    'At least one: $22 + 8 + 12 = 42$, the same as $30 + 20 - 8$.',
    'Neither: $50 - 42 = 8$.'];
  add('venn-survey', {
    aria: 'Venn diagram of the viewing survey, filled in from the inside out: 8 in both, 22 comedy only, 12 drama only, 8 in neither.',
    view: { w: 320, h: 200 }, max: 460,
    state: { k: 0 },
    base: base('C', 'D'),
    draw(s, p) {
      const id = p.id, now = Math.round(s.k);
      const pop = (x, y, n, i) => { const t = clamp((s.k - i + 1) * 1.4, 0, 1); return t ? '<text x="' + x + '" y="' + (y + 6) + '" text-anchor="middle" font-size="' + (19 + 9 * Math.sin(Math.PI * t)).toFixed(1) + '" font-weight="600" fill="' + (now === i ? C.maroon : C.ink) + '" opacity="' + t.toFixed(2) + '">' + n + '</text>' : ''; };
      const c = (q, x) => '<circle cx="' + q[0] + '" cy="' + q[1] + '" r="' + R + '" fill="' + C.shade + '"' + (x || '') + '/>';
      const no = (n, q) => '<mask id="' + id + n + '"><rect width="320" height="200" fill="#fff"/>' + q.map(r => '<circle cx="' + r[0] + '" cy="' + r[1] + '" r="' + R + '" fill="#000"/>').join('') + '</mask>';
      const shade = { 1: c(A, ' clip-path="url(#' + id + 'c)"'), 2: c(A, ' mask="url(#' + id + 'b)"') + c(B, ' mask="url(#' + id + 'a)"'), 3: c(A) + c(B), 4: '<rect x="9" y="9" width="302" height="182" fill="' + C.shade + '" mask="url(#' + id + 'n)"/>' };
      return '<defs><clipPath id="' + id + 'c"><circle cx="' + B[0] + '" cy="' + B[1] + '" r="' + R + '"/></clipPath>' + no('a', [A]) + no('b', [B]) + no('n', [A, B]) + '</defs>' + (shade[now] || '') + ring(A) + ring(B) + name(70, 48, 'C') + name(238, 48, 'D') + name(17, 29, 'U')
        + pop(160, 104, 8, 1) + pop(91, 104, 22, 2) + pop(229, 104, 12, 2) + pop(284, 172, 8, 4);
    },
    read: s => STEPS[Math.round(s.k)],
    controls: [{ type: 'choice', label: 'Step', options: [1, 2, 3, 4].map(i => ({ t: String(i), to: { k: i }, ms: 600, on: s => Math.round(s.k) === i })) }],
    anim: { dur: 11000, at(s, t) { s.k = [0, 1, 2, 3, 4].reduce((q, i) => q + (i ? seg(t, i * .2 - .04, i * .2 + .03) : 0), 0); } },
    tip: 'Go through the steps one at a time.'
  });
})();
