/* Shared behaviour for course pages:
   1. KaTeX math    [data-tex] inline, [data-tex-display] display (plain-text fallback stays if the CDN fails)
   2. Read / watch tabs and video placeholders
   3. Check-your-understanding items (.q) and self-scoring practice quizzes (form.quiz)
   4. In-page Python cells (.py-cell) running on Pyodide; Matplotlib figures show in the output
*/
(function () {
  'use strict';

  var PYODIDE_VERSION = '314.0.8';
  var PYODIDE_BASE = 'https://cdn.jsdelivr.net/pyodide/v' + PYODIDE_VERSION + '/full/';

  /* ---------- 1. Math ---------- */
  function renderMath(root) {
    if (!window.katex) return;
    (root || document).querySelectorAll('[data-tex], [data-tex-display]').forEach(function (el) {
      var display = el.hasAttribute('data-tex-display');
      var tex = el.getAttribute(display ? 'data-tex-display' : 'data-tex');
      try { katex.render(tex, el, { displayMode: display, throwOnError: false }); } catch (e) { /* keep fallback */ }
    });
  }

  // Turns $...$ in trusted page text (explanations written by the course author) into KaTeX.
  function inlineTex(html) {
    if (!window.katex) return html.replace(/\$([^$]+)\$/g, '$1');
    return html.replace(/\$([^$]+)\$/g, function (m, tex) {
      try { return katex.renderToString(tex, { throwOnError: false }); } catch (e) { return tex; }
    });
  }

  /* ---------- 2. Tabs and videos ---------- */
  function initTabs() {
    document.querySelectorAll('.tabs').forEach(function (tabs) {
      var buttons = tabs.querySelectorAll('button[role="tab"]');
      buttons.forEach(function (btn) {
        btn.addEventListener('click', function () {
          buttons.forEach(function (b) {
            var on = b === btn;
            b.setAttribute('aria-selected', on ? 'true' : 'false');
            var panel = document.getElementById(b.getAttribute('aria-controls'));
            if (panel) panel.hidden = !on;
          });
        });
      });
    });
  }

  // <div class="video" data-youtube="VIDEO_ID"> or data-src="file.mp4". Empty = placeholder stays.
  function initVideos() {
    document.querySelectorAll('.video').forEach(function (box) {
      var yt = (box.getAttribute('data-youtube') || '').trim();
      var src = (box.getAttribute('data-src') || '').trim();
      var title = box.getAttribute('data-title') || 'Lesson video';
      if (yt) {
        var f = document.createElement('iframe');
        f.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(yt);
        f.title = title;
        f.allow = 'accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen';
        f.allowFullscreen = true;
        f.loading = 'lazy';
        box.textContent = ''; box.appendChild(f); box.classList.add('has-video');
      } else if (src) {
        var v = document.createElement('video');
        v.src = src; v.controls = true; v.preload = 'metadata'; v.setAttribute('aria-label', title);
        box.textContent = ''; box.appendChild(v); box.classList.add('has-video');
      }
    });
  }

  /* ---------- 3. Checks and quizzes ---------- */
  function norm(s) { return String(s == null ? '' : s).trim().toLowerCase().replace(/\s+/g, ' '); }
  function toNum(s) {
    s = String(s).trim().replace(/,/g, '').replace(/\u2212/g, '-');
    if (/^-?\d+\s*\/\s*\d+$/.test(s)) { var p = s.split('/'); return parseFloat(p[0]) / parseFloat(p[1]); }
    return s === '' ? NaN : Number(s);
  }

  // Returns true / false, or null when nothing was answered.
  function grade(q) {
    var kind = q.getAttribute('data-kind');
    var ans = q.getAttribute('data-answer');
    if (kind === 'num') {
      var v = toNum(q.querySelector('input').value);
      if (isNaN(v)) return null;
      var tol = parseFloat(q.getAttribute('data-tol') || '0');
      return Math.abs(v - parseFloat(ans)) <= tol + 1e-9;
    }
    if (kind === 'text') {
      var t = norm(q.querySelector('input').value);
      if (!t) return null;
      return ans.split('|').map(norm).indexOf(t) !== -1;
    }
    if (kind === 'mc') {
      var picked = q.querySelector('input[type="radio"]:checked');
      if (!picked) return null;
      return picked.value === ans;
    }
    if (kind === 'match') {
      var sels = q.querySelectorAll('select'), all = true, any = false;
      sels.forEach(function (s) { if (s.value) any = true; if (s.value !== s.getAttribute('data-answer')) all = false; });
      return any ? all : null;
    }
    if (kind === 'open') {
      return norm(q.querySelector('textarea, input').value) ? true : null;
    }
    return null;
  }

  function feedbackEl(q) {
    var fb = q.querySelector('.feedback');
    if (!fb) { fb = document.createElement('div'); fb.className = 'feedback'; fb.setAttribute('role', 'status'); q.appendChild(fb); }
    return fb;
  }

  function showFeedback(q, ok, reveal) {
    var fb = feedbackEl(q);
    var kind = q.getAttribute('data-kind');
    var explain = q.getAttribute('data-explain') || '';
    var hint = q.getAttribute('data-hint') || '';
    fb.className = 'feedback show ' + (ok ? 'ok' : 'bad');
    q.classList.toggle('correct', !!ok);
    q.classList.toggle('wrong', !ok);
    var head, body = '';
    if (kind === 'open') { fb.className = 'feedback show ok'; head = 'Saved. Compare your answer with this one:'; body = explain; }
    else if (ok) { head = '\u2713 Correct.'; body = explain; }
    else if (reveal) { head = '\u2717 Not quite.'; body = explain; }
    else { head = '\u2717 Not quite. Try again.'; body = hint; }
    fb.innerHTML = '';
    var b = document.createElement('b'); b.textContent = head; fb.appendChild(b);
    if (body) { var s = document.createElement('span'); s.className = 'why'; s.innerHTML = inlineTex(body); fb.appendChild(s); }
  }

  function initChecks() {
    var n = 0;
    document.querySelectorAll('.q').forEach(function (q) {
      n += 1;
      q.querySelectorAll('input[type="radio"]').forEach(function (r) { r.name = 'q' + n; });
      if (q.closest('form.quiz')) return; // quiz items are scored together
      var actions = document.createElement('div'); actions.className = 'actions';
      var btn = document.createElement('button'); btn.type = 'button'; btn.className = 'btn';
      btn.textContent = q.getAttribute('data-kind') === 'open' ? 'Save answer' : 'Check';
      actions.appendChild(btn);
      q.appendChild(actions);
      var tries = 0;
      btn.addEventListener('click', function () {
        var ok = grade(q);
        if (ok === null) { var fb = feedbackEl(q); fb.className = 'feedback show bad'; fb.textContent = 'Enter an answer first.'; return; }
        tries += 1;
        showFeedback(q, ok, tries >= 2);
      });
      q.addEventListener('keydown', function (e) { if (e.key === 'Enter' && e.target.tagName === 'INPUT') { e.preventDefault(); btn.click(); } });
    });
  }

  function initQuizzes() {
    document.querySelectorAll('form.quiz').forEach(function (form) {
      var items = form.querySelectorAll('.q');
      var scoreEl = form.querySelector('.score');
      var total = 0;
      items.forEach(function (q) { total += parseFloat(q.getAttribute('data-points') || '1'); });
      if (scoreEl) scoreEl.textContent = 'Score: \u2013 / ' + total;
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var got = 0, blank = 0;
        items.forEach(function (q) {
          var ok = grade(q);
          if (ok === null) { blank += 1; ok = false; }
          if (ok) got += parseFloat(q.getAttribute('data-points') || '1');
          showFeedback(q, ok, true);
        });
        if (scoreEl) scoreEl.textContent = 'Score: ' + got + ' / ' + total + (blank ? ' (' + blank + ' left blank)' : '');
        var first = form.querySelector('.q.wrong');
        if (first) first.scrollIntoView({ behavior: 'smooth', block: 'center' });
      });
      form.addEventListener('reset', function () {
        items.forEach(function (q) { q.classList.remove('correct', 'wrong'); var fb = q.querySelector('.feedback'); if (fb) fb.className = 'feedback'; });
        if (scoreEl) scoreEl.textContent = 'Score: \u2013 / ' + total;
      });
    });
  }

  /* ---------- 4. Python cells (Pyodide) ---------- */
  var pyReady = null;
  var statusEl = null;
  function setStatus(msg) { if (statusEl) statusEl.textContent = msg; }

  var RUNNER = [
    'import sys, traceback, os, warnings',
    'os.environ["MPLBACKEND"] = "agg"',   // figures are drawn to images, not to a window
    'warnings.filterwarnings("ignore", message=".*non-interactive.*")',
    'from pyodide.code import eval_code_async',
    'async def _run_cell(src):',
    '    try:',
    '        r = await eval_code_async(src, globals(), filename="<cell>")',
    '        if r is not None:',
    '            print(repr(r))',
    '        return True',
    '    except BaseException as e:',
    '        lines = src.splitlines()',
    '        out = []',
    '        if isinstance(e, SyntaxError):',
    '            out.append(f"SyntaxError on line {e.lineno}: {e.msg}")',
    '        else:',
    '            for f in traceback.extract_tb(e.__traceback__):',
    '                if f.filename == "<cell>" and 0 < f.lineno <= len(lines):',
    '                    out.append(f"line {f.lineno}:  {lines[f.lineno - 1].strip()}")',
    '            out.append(f"{type(e).__name__}: {e}")',
    '        sys.stderr.write("\\n".join(out) + "\\n")',
    '        return False',
    'def _take_figures():',
    '    if "matplotlib.pyplot" not in sys.modules:',
    '        return ""',
    '    import base64, io',
    '    plt = sys.modules["matplotlib.pyplot"]',
    '    pics = []',
    '    for n in plt.get_fignums():',
    '        buf = io.BytesIO()',
    '        with warnings.catch_warnings():',
    '            warnings.simplefilter("ignore")',
    '            plt.figure(n).savefig(buf, format="png", dpi=144, bbox_inches="tight")',
    '        pics.append(base64.b64encode(buf.getvalue()).decode())',
    '    plt.close("all")',
    '    return " ".join(pics)'
  ].join('\n');

  function loadPython() {
    if (pyReady) return pyReady;
    pyReady = new Promise(function (resolve, reject) {
      setStatus('Loading Python in your browser (first run takes 10\u201330 seconds)\u2026');
      var s = document.createElement('script');
      s.src = PYODIDE_BASE + 'pyodide.js';
      s.onload = function () {
        loadPyodide({ indexURL: PYODIDE_BASE }).then(function (py) {
          return py.runPythonAsync(RUNNER).then(function () { setStatus('Python is ready. Edit any cell and press Run.'); resolve(py); });
        }).catch(reject);
      };
      s.onerror = function () { reject(new Error('Could not download Python (Pyodide). Check your internet connection.')); };
      document.head.appendChild(s);
    });
    pyReady.catch(function (err) { setStatus(err.message); pyReady = null; });
    return pyReady;
  }

  function runCell(cell, btn) {
    var ta = cell.querySelector('textarea');
    var out = cell.querySelector('pre.out');
    var checkEl = cell.querySelector('script.check');
    var code = ta.value;
    btn.disabled = true; btn.textContent = 'Running\u2026';
    out.className = 'out show'; out.textContent = '';
    function write(text, cls) {
      var span = document.createElement('span');
      if (cls) span.className = cls;
      span.textContent = text;
      out.appendChild(span);
    }
    return loadPython().then(function (py) {
      py.setStdout({ batched: function (s) { write(s + '\n'); } });
      py.setStderr({ batched: function (s) { write(s + '\n', 'err'); } });
      return py.loadPackagesFromImports(code + '\n' + (checkEl ? checkEl.textContent : ''), { messageCallback: function () {} }).then(function () {
        return py.globals.get('_run_cell')(code);
      }).then(function (ok) {
        py.globals.get('_take_figures')().split(' ').filter(Boolean).forEach(function (b64) {
          var img = document.createElement('img');
          img.className = 'plot'; img.alt = 'Graph drawn by the code above';
          img.src = 'data:image/png;base64,' + b64;
          out.appendChild(img);
        });
        if (ok && checkEl) {
          // Checker lines starting with a check mark show in green, anything else as a hint in red.
          py.setStdout({ batched: function (s) { write(s + '\n', /^\s*\u2713/.test(s) ? 'pass' : 'err'); } });
          return py.globals.get('_run_cell')(checkEl.textContent);
        }
      });
    }).catch(function (err) {
      write(String(err && err.message || err) + '\n', 'err');
    }).then(function () {
      if (!out.childNodes.length) write('(no output)');
      btn.disabled = false; btn.textContent = 'Run';
    });
  }


  /* ---------- Python syntax colours (VS Code Dark+) ---------- */
  var PY_KW = /^(False|None|True|and|as|def|class|global|in|is|lambda|nonlocal|not|or|del)$/;
  var PY_CTL = /^(assert|async|await|break|continue|elif|else|except|finally|for|from|if|import|pass|raise|return|try|while|with|yield)$/;
  var PY_TOKEN = /("""[\s\S]*?(?:"""|$)|'''[\s\S]*?(?:'''|$)|[rbfRBF]{0,2}"(?:\\.|[^"\\\n])*"?|[rbfRBF]{0,2}'(?:\\.|[^'\\\n])*'?)|(#[^\n]*)|(\b\d[\d_]*\.?\d*(?:[eE][+-]?\d+)?j?\b|\.\d+\b)|([A-Za-z_\u00C0-\uFFFF][\w\u00C0-\uFFFF]*)|([^\sA-Za-z_\d"'#\u00C0-\uFFFF]+|[^\s])|(\s+)/g;
  function esc(t) { return t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function highlightPython(src) {
    var html = '', m, prev = '';
    PY_TOKEN.lastIndex = 0;
    while ((m = PY_TOKEN.exec(src)) !== null) {
      if (m[0] === '') { PY_TOKEN.lastIndex++; continue; }
      var t = m[0], cls = '';
      if (m[1]) cls = 'str';
      else if (m[2]) cls = 'com';
      else if (m[3]) cls = 'num';
      else if (m[4]) {
        if (PY_CTL.test(t)) cls = 'ctl';
        else if (PY_KW.test(t)) cls = 'kw';
        else if (prev === 'class') cls = 'cls';
        else if (prev === 'def' || /^\s*\(/.test(src.slice(PY_TOKEN.lastIndex))) cls = 'fn';
        else cls = 'var';
      } else if (m[5]) cls = 'op';
      html += cls ? '<span class="tok-' + cls + '">' + esc(t) + '</span>' : esc(t);
      if (!m[6]) prev = t;
    }
    return html;
  }
  function attachEditor(cell, ta) {
    var editor = document.createElement('div'); editor.className = 'editor';
    var gutter = document.createElement('div'); gutter.className = 'gutter'; gutter.setAttribute('aria-hidden', 'true');
    var nums = document.createElement('div'); gutter.appendChild(nums);
    var pre = document.createElement('pre'); pre.className = 'hl'; pre.setAttribute('aria-hidden', 'true');
    var code = document.createElement('code'); pre.appendChild(code);
    ta.parentNode.insertBefore(editor, ta);
    editor.appendChild(gutter); editor.appendChild(pre); editor.appendChild(ta);
    ta.setAttribute('wrap', 'off');
    function sync() {
      code.style.transform = 'translate(' + (-ta.scrollLeft) + 'px,' + (-ta.scrollTop) + 'px)';
      nums.style.transform = 'translateY(' + (-ta.scrollTop) + 'px)';
    }
    function update() {
      code.innerHTML = highlightPython(ta.value) + '\n';
      var n = ta.value.split('\n').length, s = '';
      for (var i = 1; i <= n; i++) s += i + '\n';
      nums.textContent = s;
      sync();
    }
    ta.addEventListener('input', update);
    ta.addEventListener('scroll', sync);
    cell.classList.add('hl-on');
    update();
    return update;
  }

  function initPython() {
    var cells = document.querySelectorAll('.py-cell');
    if (!cells.length) return;
    statusEl = document.querySelector('.py-status');
    cells.forEach(function (cell, i) {
      var ta = cell.querySelector('textarea');
      var original = ta.value;
      ta.spellcheck = false;
      ta.setAttribute('autocapitalize', 'off');
      ta.setAttribute('aria-label', 'Python code, cell ' + (i + 1));
      ta.rows = Math.max(3, original.split('\n').length + 1);
      var bar = document.createElement('div'); bar.className = 'bar';
      var label = document.createElement('span'); label.className = 'label';
      label.textContent = cell.getAttribute('data-label') || ('In [' + (i + 1) + ']');
      var btns = document.createElement('span'); btns.className = 'btns';
      var reset = document.createElement('button'); reset.type = 'button'; reset.className = 'reset'; reset.textContent = 'Reset';
      var run = document.createElement('button'); run.type = 'button'; run.textContent = 'Run';
      btns.appendChild(reset); btns.appendChild(run);
      bar.appendChild(label); bar.appendChild(btns);
      cell.insertBefore(bar, cell.firstChild);
      if (!cell.querySelector('pre.out')) { var pre = document.createElement('pre'); pre.className = 'out'; pre.setAttribute('aria-live', 'polite'); cell.appendChild(pre); }
      run.addEventListener('click', function () { runCell(cell, run); });
      var refresh = attachEditor(cell, ta);
      reset.addEventListener('click', function () { ta.value = original; refresh(); });
      ta.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' && (e.shiftKey || e.ctrlKey || e.metaKey)) { e.preventDefault(); run.click(); return; }
        if (e.key === 'Tab' && !e.shiftKey) {
          e.preventDefault();
          var st = ta.selectionStart, en = ta.selectionEnd;
          ta.value = ta.value.slice(0, st) + '    ' + ta.value.slice(en);
          ta.selectionStart = ta.selectionEnd = st + 4;
          refresh();
        }
      });
    });
  }

  /* ---------- Overview checklist (remembered in this browser) ---------- */
  function initChecklist() {
    document.querySelectorAll('.checklist input[type="checkbox"][data-key]').forEach(function (box) {
      var key = 'mfai:' + box.getAttribute('data-key');
      try { box.checked = localStorage.getItem(key) === '1'; } catch (e) { /* storage blocked */ }
      box.addEventListener('change', function () { try { localStorage.setItem(key, box.checked ? '1' : '0'); } catch (e) { /* ignore */ } });
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    initTabs(); initVideos(); initChecks(); initQuizzes(); initPython(); initChecklist();
    // On narrow screens, bring the current page's tab into view
    var tab = document.querySelector('.stepper a[aria-current="page"]');
    if (tab) { var bar = tab.closest('ol'); bar.scrollLeft = tab.offsetLeft - (bar.clientWidth - tab.offsetWidth) / 2; }
  });
  window.addEventListener('load', function () { renderMath(document); });
})();
