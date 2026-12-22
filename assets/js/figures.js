/* Animated, interactive lesson figures.

   Page:   <figure class="ix" data-fig="secant">
             <div class="ix-static"> ...the static SVG(s)... </div>
             <figcaption>...</figcaption>
           </figure>
           <script defer src="../../assets/js/figures.js"></script>
           <script defer src="../../assets/js/figures/week-06.js"></script>
   The static drawing stays when scripts are off or a figure fails to start.

   Figure: MFIG.add('secant', {
     aria:     what the drawing shows (string),
     view:     {x: [min, max], y: [min, max], w: px, sy: y-scale / x-scale}  or raw pixels {w, h},
     state:    starting values. Numbers and arrays of numbers can be tweened.
     base:     p => svg        drawn once, under everything (default: grid and axes),
     draw:     (s, p) => svg   redrawn on every change,
     read:     s => html       live result under the drawing; $...$ is KaTeX,
     controls: [{type: 'range', key, label, min, max, step, fmt, when, go}
                {type: 'choice', label, options: [{t, to, from, on}]}],
     handles:  [{label, at: s => [x, y], set: (s, x, y) => {}, text: s => string, step}]  draggable points,
     anim:     {dur: ms, at: (s, t) => {}}   t runs from 0 to 1. End on the state the caption describes.
     tip:      one short line that says what to try
   });

   A figure plays once when it scrolls into view. With "reduce motion" on it opens on the last frame and moves
   only when Play is pressed. Any control stops the animation. */
(function () {
  'use strict';

  const C = { maroon: '#7A1F2B', orange: '#B4531C', gold: '#8F6F10', fill: '#C9A227', ink: '#2B2B2B', axis: '#6E675F', grid: '#F1E8DA', line: '#E7DED0', shade: '#F0B086', green: '#2E6B3A' };
  const still = window.matchMedia('(prefers-reduced-motion: reduce)');
  const defs = {};
  let uid = 0;

  /* ---------- numbers and text ---------- */
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const lerp = (a, b, t) => a + (b - a) * t;
  const ease = t => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
  const snap = (v, step) => +(Math.round(v / step) * step).toFixed(6);
  // Part of the way from a to b, for steps inside one animation: seg(t, .2, .5) runs 0 to 1 while t runs .2 to .5
  const seg = (t, a, b) => ease(clamp((t - a) / (b - a), 0, 1));
  // Keyframes [[time, value], ...], eased between neighbours. Equal neighbours make a pause.
  function keys(t, ks) {
    if (t <= ks[0][0]) return ks[0][1];
    for (let i = 1; i < ks.length; i++) if (t <= ks[i][0]) return lerp(ks[i - 1][1], ks[i][1], seg(t, ks[i - 1][0], ks[i][0]));
    return ks[ks.length - 1][1];
  }
  const num = (v, d) => { const r = +(+v).toFixed(d == null ? 2 : d); return String(r === 0 ? 0 : r); };   // for KaTeX: 1.5, -2
  const txt = (v, d) => num(v, d).replace('-', '\u2212');                                                  // for SVG labels
  const par = (v, d) => { const n = num(v, d); return n[0] === '-' ? '(' + n + ')' : n; };                // (-2) after a sign or a dot
  const vec = (v, d) => '\\begin{bmatrix} ' + v.map(q => num(q, d)).join(' \\\\ ') + ' \\end{bmatrix}';     // column
  const mat = (m, d) => '\\begin{bmatrix} ' + m.map(r => r.map(q => num(q, d)).join(' & ')).join(' \\\\ ') + ' \\end{bmatrix}';  // list of rows
  const pt = (v, d) => '(' + v.map(q => num(q, d)).join(', ') + ')';
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

  // Plain wording of our own TeX, for screen readers and for when the KaTeX download fails
  function plain(tex) {
    let t = tex.replace(/\\begin\{bmatrix\}(.*?)\\end\{bmatrix\}/g, (m, b) => {
      const rows = b.split('\\\\').map(r => r.split('&').map(c => c.trim()));
      return rows[0].length === 1 ? '(' + rows.map(r => r[0]).join(', ') + ')' : 'the matrix with rows ' + rows.map(r => '(' + r.join(', ') + ')').join(' and ');
    });
    t = t.replace(/\\bar\{([A-Za-z])\}/g, '$1\u0304').replace(/\\hat\{([A-Za-z])\}/g, '$1\u0302');   // x bar, p hat
    for (let i = 0; i < 4; i++) t = t.replace(/\\d?frac\{([^{}]*)\}\{([^{}]*)\}/g, '($1)/($2)').replace(/\\sqrt\{([^{}]*)\}/g, '\u221A($1)').replace(/\\(?:mathbf|text|mathrm)\{([^{}]*)\}/g, '$1');
    const names = { alpha: '\u03B1', beta: '\u03B2', cdot: '\u00B7', approx: '\u2248', le: '\u2264', ge: '\u2265', ne: '\u2260', theta: '\u03B8', lambda: '\u03BB', sigma: '\u03C3', nabla: '\u2207', int: '\u222B', Delta: '\u0394', cup: '\u222A', cap: '\u2229', mid: 'given', mu: '\u03BC', pm: '\u00B1', lVert: '\u2016', rVert: '\u2016', circ: '\u00B0', log: 'log', det: 'det', infty: '\u221E', qquad: ' ; ', quad: ' ', left: '', right: '', times: '\u00D7' };
    return t.replace(/\\([A-Za-z]+)/g, (m, w) => w in names ? names[w] : w).replace(/\\[,;! ]/g, ' ').replace(/\\([{}])/g, '\u0001$1')
      .replace(/(^|[^\u0001])[{}]/g, '$1').replace(/\u0001/g, '').replace(/\^\u00B0/g, '\u00B0').replace(/-/g, '\u2212').replace(/\s+/g, ' ').trim();
  }
  const cache = new Map();
  // Formulas joined by \qquad become separate pieces, so a phone breaks the line between them and not inside one
  const pieces = html => html.replace(/\$([^$]*\\qquad[^$]*)\$/g, (m, tex) => tex.split('\\qquad').map(q => '<span class="ix-part">$' + q.trim() + '$</span>').join(' '));
  function math(html) {
    return pieces(html).replace(/\$([^$]+)\$/g, (m, tex) => {
      if (!window.katex) return esc(plain(tex));
      if (!cache.has(tex)) {
        if (cache.size > 400) cache.clear();
        try { cache.set(tex, katex.renderToString(tex, { throwOnError: false })); } catch (e) { cache.set(tex, esc(plain(tex))); }
      }
      return cache.get(tex);
    });
  }
  const spoken = html => { const d = document.createElement('div'); d.innerHTML = html.replace(/\$([^$]+)\$/g, (m, tex) => esc(plain(tex))).replace(/<br>/g, '. '); return d.textContent; };

  /* ---------- drawing helpers: every one returns an SVG string ---------- */
  function plot(v) {
    const P = 10, raw = !v.x, w = v.w || 420;
    const sy = v.sy || 1, u = raw ? 1 : (w - 2 * P) / (v.x[1] - v.x[0]);
    const H = raw ? v.h : Math.round((v.y[1] - v.y[0]) * u * sy + 2 * P);
    const X = raw ? a => a : a => P + (a - v.x[0]) * u;
    const Y = raw ? a => a : a => H - P - (a - v.y[0]) * u * sy;
    const f = n => n.toFixed(1);
    const xy = a => f(X(a[0])) + ' ' + f(Y(a[1]));
    const at = o => (o && o.o != null ? ' opacity="' + (+o.o).toFixed(3) + '"' : '');
    const id = 'ix' + (++uid);
    const p = {
      w, H, X, Y, id, u, v,
      unX: px => raw ? px : v.x[0] + (px - P) / u,
      unY: py => raw ? py : v.y[0] + (H - P - py) / (u * sy),
      frame: () => '<rect x="1" y="1" width="' + (w - 2) + '" height="' + (H - 2) + '" rx="8" fill="#fff" stroke="' + C.line + '"/><clipPath id="' + id + '"><rect x="2" y="2" width="' + (w - 4) + '" height="' + (H - 4) + '" rx="7"/></clipPath>',
      grid(o) {
        o = o || {};
        const sx = o.x || 1, st = o.y || 1; let d = '', t = '';
        for (let i = Math.ceil(v.x[0]); i <= v.x[1]; i++) {
          d += 'M' + f(X(i)) + ' ' + P + 'V' + (H - P);
          if (i && o.ticks !== false && i % sx === 0 && i > v.x[0] && i < v.x[1]) t += '<text x="' + f(X(i)) + '" y="' + f(Y(0) + 15) + '" text-anchor="middle">' + txt(i) + '</text>';
        }
        for (let i = Math.ceil(v.y[0]); i <= v.y[1]; i++) {
          d += 'M' + P + ' ' + f(Y(i)) + 'H' + (w - P);
          if (i && o.ticks !== false && i % st === 0 && i > v.y[0] && i < v.y[1]) t += '<text x="' + f(X(0) - 6) + '" y="' + f(Y(i) + 4) + '" text-anchor="end">' + txt(i) + '</text>';
        }
        return '<path d="' + d + '" stroke="' + C.grid + '"/><path d="M' + P + ' ' + f(Y(0)) + 'H' + (w - P) + 'M' + f(X(0)) + ' ' + P + 'V' + (H - P) + '" stroke="' + C.axis + '" stroke-width="1.5"/><g font-size="11.5" fill="' + C.axis + '">' + t + '</g>';
      },
      line: (a, b, c, o) => '<path d="M' + xy(a) + 'L' + xy(b) + '" stroke="' + c + '" stroke-width="' + (o && o.w || 3) + '" stroke-linecap="round"' + (o && o.dash ? ' stroke-dasharray="' + o.dash + '"' : '') + at(o) + '/>',
      dash: (a, b, c, o) => p.line(a, b, c || C.axis, Object.assign({ w: 1.6, dash: '5 5' }, o)),
      // The whole line a x + b y = c, cut at the edges of the view
      eq(a, b, c, col, o) {
        const q = Math.abs(b) > Math.abs(a) ? v.x.map(x => [x, (c - a * x) / b]) : v.y.map(y => [(c - b * y) / a, y]);
        return p.line(q[0], q[1], col, o);
      },
      curve(fn, a, b, c, o) {
        const n = 140; let d = '', pen = false;
        for (let i = 0; i <= n; i++) {
          const x = lerp(a, b, i / n), y = fn(x);
          if (!isFinite(y) || y < v.y[0] - 3 || y > v.y[1] + 3) { pen = false; continue; }
          d += (pen ? 'L' : 'M') + xy([x, y]); pen = true;
        }
        return d ? '<path d="' + d + '" fill="none" stroke="' + c + '" stroke-width="' + (o && o.w || 3) + '" stroke-linecap="round" stroke-linejoin="round"' + at(o) + '/>' : '';
      },
      path(pts, c, o) { return pts.length < 2 ? '' : '<path d="M' + pts.map(xy).join('L') + '" fill="none" stroke="' + c + '" stroke-width="' + (o && o.w || 3) + '" stroke-linejoin="round" stroke-linecap="round"' + at(o) + '/>'; },
      poly: (pts, c, o) => '<path d="M' + pts.map(xy).join('L') + 'Z" fill="' + c + '" fill-opacity="' + (o && o.f != null ? o.f : .22) + '" stroke="' + c + '" stroke-width="1.6" stroke-linejoin="round"' + at(o) + '/>',
      arrow(a, b, c, o) {
        const ax = X(a[0]), ay = Y(a[1]), bx = X(b[0]), by = Y(b[1]), L = Math.hypot(bx - ax, by - ay);
        if (L < 1.5) return '<circle cx="' + f(ax) + '" cy="' + f(ay) + '" r="3.5" fill="' + c + '"' + at(o) + '/>';
        const h = Math.min(12, L * .8), dx = (bx - ax) / L, dy = (by - ay) / L;
        return '<g' + at(o) + '><path d="M' + f(ax) + ' ' + f(ay) + 'L' + f(bx - dx * h * .8) + ' ' + f(by - dy * h * .8) + '" stroke="' + c + '" stroke-width="' + (o && o.w || 3.2) + '" fill="none"' + (o && o.dash ? ' stroke-dasharray="' + o.dash + '"' : '') + '/><path d="M' + f(bx) + ' ' + f(by) + 'L' + f(bx - dx * h - dy * h * .5) + ' ' + f(by - dy * h + dx * h * .5) + 'L' + f(bx - dx * h + dy * h * .5) + ' ' + f(by - dy * h - dx * h * .5) + 'Z" fill="' + c + '"/></g>';
      },
      // Angle mark at the origin between two directions, in radians
      arc(a, b, r, c) { const q = []; for (let i = 0; i <= 24; i++) { const t = lerp(a, b, i / 24); q.push([r * Math.cos(t), r * Math.sin(t)]); } return p.path(q, c || C.ink, { w: 1.8 }); },
      dot: (a, o) => '<circle cx="' + f(X(a[0])) + '" cy="' + f(Y(a[1])) + '" r="' + (o && o.r || 5) + '" fill="' + (o && o.c || C.fill) + '" stroke="' + C.ink + '" stroke-width="1.3"' + at(o) + '/>',
      hole: (a, c) => '<circle cx="' + f(X(a[0])) + '" cy="' + f(Y(a[1])) + '" r="5.4" fill="#fff" stroke="' + c + '" stroke-width="2.4"/>',
      // o.dx, o.dy: offset in pixels. The label is kept inside the drawing.
      label(a, s, c, o) {
        o = o || {};
        const size = o.size || 15, half = String(s).length * size * .29;
        const x = clamp(X(a[0]) + (o.dx || 0), half + 6, w - half - 6), y = clamp(Y(a[1]) + 5 + (o.dy || 0), size + 4, H - 7);
        return '<text x="' + f(x) + '" y="' + f(y) + '" text-anchor="middle" font-size="' + size + '" font-weight="600" fill="' + c + '" stroke="#fff" stroke-width="4" stroke-linejoin="round" paint-order="stroke"' + at(o) + '>' + esc(s) + '</text>';
      },
      // Label just past the tip of an arrow from a to b
      tip(a, b, s, c, o) {
        const dx = X(b[0]) - X(a[0]), dy = Y(b[1]) - Y(a[1]), L = Math.hypot(dx, dy) || 1, k = 15 + String(s).length * 2.2 * Math.abs(dx / L);
        return p.label(b, s, c, Object.assign({ dx: dx / L * k, dy: dy / L * 17 }, o));
      }
    };
    return p;
  }

  /* ---------- one figure on the page ---------- */
  function mount(fig, def) {
    const p = plot(def.view);
    const s = JSON.parse(JSON.stringify(def.state));
    const el = (tag, cls, parent) => { const e = document.createElement(tag); if (cls) e.className = cls; if (parent) parent.appendChild(e); return e; };
    const box = el('div', 'ix-box');
    box.innerHTML = '<svg class="ix-svg" viewBox="0 0 ' + p.w + ' ' + p.H + '" style="max-width:' + (def.max || p.w * 1.15) + 'px" role="group" aria-label="' + esc(def.aria) + '">' + p.frame() + '<g aria-hidden="true" clip-path="url(#' + p.id + ')"><g>' + (def.base ? def.base(p) : p.grid()) + '</g><g class="ix-live"></g></g></svg>';
    const svg = box.firstChild, live = svg.querySelector('.ix-live');
    const read = el('div', 'ix-read', box), say = el('div', 'ix-say', box), ctl = el('div', 'ix-ctl', box);
    read.setAttribute('aria-hidden', 'true'); say.setAttribute('role', 'status');
    let tall = 0, tallCtl = 0, sayTimer = 0, touched = false;
    const updates = [];

    function render() {
      live.innerHTML = def.draw(s, p);
      if (def.read) {
        read.innerHTML = math(def.read(s));
        if (read.offsetHeight > tall) { tall = read.offsetHeight; read.style.minHeight = tall + 'px'; }  // keeps the page from jumping
      }
      updates.forEach(fn => fn());
      if (ctl.offsetHeight > tallCtl) { tallCtl = ctl.offsetHeight; ctl.style.minHeight = tallCtl + 'px'; }
    }
    // Reserve room for the tallest moment of the animation, so the text below never moves while it plays
    function reserve() {
      const keep = JSON.stringify(s);
      tall = tallCtl = 0; read.style.minHeight = ctl.style.minHeight = '';
      if (def.anim) for (let i = 0; i <= 12; i++) { def.anim.at(s, i / 12); render(); }
      Object.assign(s, JSON.parse(keep)); render();
    }
    // Read the result aloud only after the person has changed something, and only once it settles
    function announce() {
      clearTimeout(sayTimer);
      if (touched && def.read) sayTimer = setTimeout(() => { say.textContent = spoken(def.read(s)); }, 500);
    }

    /* motion: one job at a time, either the figure's own animation or a tween */
    let raf = 0, last = 0, step = null, t = 0, playing = false;
    const visible = { now: false };
    function loop(now) {
      const dt = last ? Math.min(60, now - last) : 16;
      last = now; raf = 0;
      if (step && step(dt)) raf = requestAnimationFrame(loop); else { step = null; last = 0; }
    }
    function run(fn) { step = fn; last = 0; if (!raf) raf = requestAnimationFrame(loop); }
    function halt() { step = null; if (raf) cancelAnimationFrame(raf); raf = 0; last = 0; playing = false; }
    function tween(to, ms) {
      halt();
      const from = {}; Object.keys(to).forEach(k => { from[k] = Array.isArray(s[k]) ? s[k].slice() : s[k]; });
      const put = k => Object.keys(to).forEach(q => { s[q] = Array.isArray(to[q]) ? to[q].map((v, i) => lerp(from[q][i], v, k)) : typeof to[q] === 'number' && typeof from[q] === 'number' ? lerp(from[q], to[q], k) : to[q]; });
      const done = () => { Object.keys(to).forEach(k => { s[k] = Array.isArray(to[k]) ? to[k].slice() : to[k]; }); render(); announce(); };
      if (still.matches) { done(); return; }
      let q = 0;
      run(dt => { q += dt / (ms || 800); if (q >= 1) { done(); return false; } put(ease(q)); render(); return true; });
    }
    function play() {
      if (t >= 1) t = 0;
      if (t === 0) Object.assign(s, JSON.parse(JSON.stringify(def.state)));
      playing = true;
      run(dt => {
        if (!visible.now) { playing = false; label(); return false; }
        t = Math.min(1, t + dt / def.anim.dur); def.anim.at(s, t);
        if (t >= 1) playing = false;
        render(); label();
        return t < 1;
      });
      label();
    }
    // The person takes over: stop, and let the next Play start from the beginning
    function take() { halt(); t = 1; touched = true; label(); }

    let btn = null;
    function label() {
      if (!btn) return;
      const k = playing ? 'Pause' : t > 0 && t < 1 ? 'Continue' : 'Play';
      if (btn.dataset.k !== k) { btn.dataset.k = k; btn.innerHTML = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="' + (playing ? 'M2 1h3v10H2zM7 1h3v10H7z' : 'M2.5 1v10l8-5z') + '" fill="currentColor"/></svg>' + k; }
    }
    if (def.anim) {
      btn = el('button', 'ix-play', ctl); btn.type = 'button';
      btn.addEventListener('click', () => { touched = true; if (playing) { halt(); label(); } else play(); });
      label();
    }

    (def.controls || []).forEach(c => {
      if (c.type === 'range') {
        const row = el('label', 'ix-range', ctl), name = el('span', 'ix-name', row), inp = el('input', '', row), out = el('output', '', row);
        name.innerHTML = math(c.label);
        inp.type = 'range'; inp.min = c.min; inp.max = c.max; inp.step = c.step;
        const show = c.fmt || (v => txt(v));
        inp.setAttribute('aria-label', spoken(c.label));
        inp.addEventListener('input', () => { take(); s[c.key] = +inp.value; render(); announce(); if (c.go) { const g = c.go(s); Object.assign(s, g.from); tween(g.to, g.ms); } });
        updates.push(() => {
          row.hidden = !!(c.when && !c.when(s));
          if (document.activeElement !== inp || playing || step) inp.value = s[c.key];
          const v = show(s[c.key], s); out.textContent = v; inp.setAttribute('aria-valuetext', v);
        });
      } else {
        const row = el('div', 'ix-choice', ctl); row.setAttribute('role', 'group');
        row.setAttribute('aria-label', spoken(c.label));
        if (!c.quiet) el('span', 'ix-name', row).innerHTML = math(c.label);
        c.options.forEach(o => {
          const b = el('button', '', row); b.type = 'button'; b.innerHTML = math(o.t); b.setAttribute('aria-label', spoken(o.t));
          b.addEventListener('click', () => { take(); if (o.from) Object.assign(s, typeof o.from === 'function' ? o.from(s) : o.from); tween(typeof o.to === 'function' ? o.to(s) : o.to, o.ms); });
          updates.push(() => b.setAttribute('aria-pressed', o.on && o.on(s) ? 'true' : 'false'));
        });
      }
    });

    /* draggable points: pointer, touch and arrow keys */
    (def.handles || []).forEach(h => {
      const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
      g.setAttribute('class', 'ix-handle'); g.setAttribute('tabindex', '0'); g.setAttribute('role', 'slider');
      g.setAttribute('aria-label', h.label + '. Drag it, or use the arrow keys.');
      g.innerHTML = '<circle class="hit" r="22"/><circle class="halo" r="11"/><circle class="knob" r="6"/>';
      svg.appendChild(g);
      const move = (x, y) => { h.set(s, x, y); render(); announce(); };
      let off = null;
      const where = e => { const r = svg.getBoundingClientRect(); return [(e.clientX - r.left) * p.w / r.width, (e.clientY - r.top) * p.H / r.height]; };
      g.addEventListener('pointerdown', e => { e.preventDefault(); take(); g.focus({ preventScroll: true }); g.setPointerCapture(e.pointerId); const w = where(e), a = h.at(s); off = [p.X(a[0]) - w[0], p.Y(a[1]) - w[1]]; svg.classList.add('dragging'); });
      g.addEventListener('pointermove', e => { if (!off) return; const w = where(e); move(p.unX(w[0] + off[0]), p.unY(w[1] + off[1])); });
      const up = () => { off = null; svg.classList.remove('dragging'); };
      g.addEventListener('pointerup', up); g.addEventListener('pointercancel', up);
      g.addEventListener('keydown', e => {
        const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] }[e.key];
        if (!d) return;
        e.preventDefault(); take();
        const a = h.at(s), k = h.step || .5; move(a[0] + d[0] * k, a[1] + d[1] * k);
      });
      updates.push(() => {
        const a = h.at(s); g.setAttribute('transform', 'translate(' + p.X(a[0]).toFixed(1) + ' ' + p.Y(a[1]).toFixed(1) + ')');
        const say = h.text ? h.text(s) : txt(a[0]) + ', ' + txt(a[1]);
        g.setAttribute('aria-valuetext', say); g.setAttribute('aria-valuenow', num(a[0])); g.setAttribute('aria-valuemin', def.view.x[0]); g.setAttribute('aria-valuemax', def.view.x[1]);
      });
    });

    if (def.tip) el('p', 'ix-tip', ctl).innerHTML = math(def.tip);

    if (def.anim) { if (still.matches) { def.anim.at(s, 1); t = 1; } else def.anim.at(s, 0); }
    render(); label();   // throws here, before the page is touched, if a figure is broken

    fig.insertBefore(box, fig.firstChild);
    const old = fig.querySelector('.ix-static'); if (old) old.hidden = true;
    fig.classList.add('ix-on');
    reserve();
    let wide = fig.clientWidth;
    window.addEventListener('resize', () => { if (fig.clientWidth !== wide) { wide = fig.clientWidth; reserve(); } });

    let started = still.matches || !def.anim;
    new IntersectionObserver(es => es.forEach(e => {
      visible.now = e.isIntersecting;
      if (!started && !touched && e.intersectionRatio >= .55) { started = true; play(); }
    }), { threshold: [0, .55] }).observe(svg);
  }

  /* ---------- the unit square under a matrix with columns s.c and s.d, part s.t of the way there (Weeks 4 and 5) ---------- */
  const half = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t)];
  function square(s, p) {
    const c = half([1, 0], s.c, s.t), d = half([0, 1], s.d, s.t), at = (x, y) => [x * c[0] + y * d[0], x * c[1] + y * d[1]];
    let o = '';
    for (let i = -8; i <= 8; i++) o += p.line(at(i, -8), at(i, 8), C.shade, { w: 1, o: .55 }) + p.line(at(-8, i), at(8, i), C.shade, { w: 1, o: .55 });
    return o + p.poly([[0, 0], [1, 0], [1, 1], [0, 1]], C.axis, { f: .12 }) + p.poly([[0, 0], c, at(1, 1), d], C.orange, { f: .28 }) + p.arrow([0, 0], c, C.maroon) + p.arrow([0, 0], d, C.gold);
  }

  window.MFIG = {
    add: (name, def) => { defs[name] = def; },
    C, clamp, lerp, ease, seg, keys, snap, num, txt, par, vec, mat, pt, half, square
  };

  document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('figure.ix[data-fig]').forEach(fig => {
      const def = defs[fig.getAttribute('data-fig')];
      try { if (!def) throw new Error('no figure with this name'); mount(fig, def); }
      catch (e) { console.error('Figure "' + fig.getAttribute('data-fig') + '" kept its static drawing:', e); }
    });
  });
})();
