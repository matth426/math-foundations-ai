"""Beamer-style PowerPoint theme for the course, built with python-pptx.

Look: maroon headline bar with the frame title, gold rule, three-part footline
(course | lesson | page), triangle bullets, beamer-like blocks (block, alert,
example), an outline slide that shades the other sections, and native
PowerPoint equations (OMML) converted from LaTeX with pandoc.

Usage: see build_week01.py. Requires python-pptx, lxml and pandoc on PATH.
Set KATEX_DIR (an unpacked katex npm package) and have Node with Playwright to add
a typeset picture of each equation for viewers that cannot show PowerPoint equations.
"""
import base64
import copy
import functools
import io
import json
import math
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn as _pptx_qn
from pptx.util import Emu, Inches, Pt

# Palette and fonts
MAROON = RGBColor(0x7A, 0x1F, 0x2B)
MAROON_DEEP = RGBColor(0x5C, 0x16, 0x20)
ORANGE = RGBColor(0xD9, 0x69, 0x2A)
ORANGE_INK = RGBColor(0xB4, 0x53, 0x1C)
GOLD = RGBColor(0xC9, 0xA2, 0x27)
GOLD_SOFT = RGBColor(0xF3, 0xE7, 0xC0)
CREAM = RGBColor(0xFF, 0xFD, 0xF8)
PAPER = RGBColor(0xF8, 0xF2, 0xE7)
INK = RGBColor(0x2B, 0x2B, 0x2B)
MUTED = RGBColor(0x8A, 0x84, 0x7C)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
HEAD_FONT = "Newsreader"
BODY_FONT = "Source Serif 4"
CODE_FONT = "Consolas"
MATH_FONT = "Cambria Math"

SW, SH = Inches(13.333), Inches(7.5)
MARGIN = Inches(0.6)
HEADLINE_H = Inches(1.0)
FOOT_H = Inches(0.34)
BODY_TOP = HEADLINE_H + Inches(0.35)
BODY_BOTTOM = SH - FOOT_H - Inches(0.25)
BODY_W = SW - 2 * MARGIN

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
    "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
    "a14": "http://schemas.microsoft.com/office/drawing/2010/main",
}

def qn(tag):
    pfx, local = tag.split(":")
    if pfx in ("m", "mc", "a14"):
        return "{%s}%s" % (NS[pfx], local)
    return _pptx_qn(tag)


BLOCK_COLORS = {  # kind: (title fill, title text, body fill)
    "block": (MAROON, WHITE, PAPER),
    "alert": (ORANGE_INK, WHITE, RGBColor(0xFB, 0xEA, 0xDD)),
    "example": (GOLD, INK, RGBColor(0xFA, 0xF3, 0xDC)),
}


def _hex(rgb):
    return str(rgb)


# ---------------------------------------------------------------- equations
@functools.lru_cache(maxsize=None)
def latex_to_omml(latex):
    """Return the <m:oMathPara> XML string pandoc produces for a display equation."""
    docx = subprocess.run(
        ["pandoc", "-f", "markdown", "-t", "docx", "-o", "-"],
        input=("$$" + latex + "$$\n").encode(), capture_output=True, check=True).stdout
    xml = zipfile.ZipFile(io.BytesIO(docx)).read("word/document.xml")
    root = etree.fromstring(xml)
    para = root.find(".//m:oMathPara", NS)
    if para is None:
        raise ValueError("pandoc could not convert: " + latex)
    return etree.tostring(para)


def _omml_for_pptx(latex, size_pt, color):
    para = etree.fromstring(latex_to_omml(latex))
    jc = para.find("m:oMathParaPr/m:jc", NS)
    if jc is not None:
        jc.set(qn("m:val"), "centerGroup")
    for ctrl in para.iter("{%s}ctrlPr" % NS["m"]):
        ctrl.getparent().remove(ctrl)
    for r in para.iter("{%s}r" % NS["m"]):
        rpr = r.find("m:rPr", NS)
        upright = rpr is not None and rpr.find("m:sty", NS) is not None
        a_rpr = etree.Element(qn("a:rPr"), lang="en-US", sz=str(int(size_pt * 100)), i="0" if upright else "1")
        fill = etree.SubElement(a_rpr, qn("a:solidFill"))
        etree.SubElement(fill, qn("a:srgbClr"), val=_hex(color))
        etree.SubElement(a_rpr, qn("a:latin"), typeface=MATH_FONT, panose="02040503050406030204",
                         pitchFamily="18", charset="0")
        etree.SubElement(a_rpr, qn("a:cs"), typeface=MATH_FONT, panose="02040503050406030204",
                         pitchFamily="18", charset="0")
        t = r.find("m:t", NS)
        t.addprevious(a_rpr)
    etree.cleanup_namespaces(para)
    return para


def add_equation(slide, latex, fallback, left, top, width, height, size=26, color=INK):
    """Native, editable PowerPoint equation. Other viewers show the fallback:
    plain text here, replaced by a typeset picture in add_equation_pictures()."""
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = fallback
    _font(run, BODY_FONT, size, color)
    sp = tb._element
    fallback_sp = copy.deepcopy(sp)

    a_p = sp.find(".//a:p", NS)
    for r in a_p.findall("a:r", NS):
        a_p.remove(r)
    m_wrap = etree.SubElement(a_p, qn("a14:m"), nsmap={"a14": NS["a14"]})
    m_wrap.append(_omml_for_pptx(latex, size, color))
    etree.SubElement(a_p, qn("a:endParaRPr"), lang="en-US", sz=str(size * 100))

    ac = etree.Element(qn("mc:AlternateContent"), nsmap={"mc": NS["mc"]})
    choice = etree.SubElement(ac, qn("mc:Choice"), nsmap={"a14": NS["a14"]}, Requires="a14")
    fb = etree.SubElement(ac, qn("mc:Fallback"))
    sp.addprevious(ac)
    choice.append(sp)  # moves sp out of spTree into the Choice
    fb.append(fallback_sp)
    return fb, slide, latex, size, color


def add_equation_pictures(pending):
    """Swap each plain-text fallback for a picture of the typeset equation."""
    katex = os.environ.get("KATEX_DIR")
    if not pending:
        return
    if not katex:
        print("KATEX_DIR is not set: equations keep a plain-text fallback", file=sys.stderr)
        return
    items = [{"tex": latex, "size": size, "color": _hex(color)} for _, _, latex, size, color in pending]
    out = subprocess.run(["node", str(Path(__file__).with_name("render_equations.js"))],
                         input=json.dumps({"katex": os.path.abspath(katex), "items": items}).encode(),
                         stdout=subprocess.PIPE, check=True).stdout
    for (fb, slide, latex, _, _), img in zip(pending, json.loads(out), strict=True):
        xfrm = fb[0].spPr.xfrm  # read now: frames move their content after it is placed
        left, top, width, height = xfrm.off.x, xfrm.off.y, xfrm.ext.cx, xfrm.ext.cy
        w, h = Pt(img["w"]), Pt(img["h"])
        k = min(1, width / w, height / h)
        w, h = int(w * k), int(h * k)
        pic = slide.shapes.add_picture(io.BytesIO(base64.b64decode(img["png"])),
                                       int(left + (width - w) / 2), int(top + (height - h) / 2), w, h)
        pic._element.nvPicPr.cNvPr.set("descr", latex)
        fb[:] = [pic._element]


# ---------------------------------------------------------------- helpers
def _font(run, name, size, color, bold=False, italic=False):
    f = run.font
    f.name = name
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    f.color.rgb = color
    rpr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        el = rpr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rpr, qn(tag))
        el.set("typeface", name)


def _rect(slide, left, top, width, height, fill, shape=MSO_SHAPE.RECTANGLE, adj=None):
    s = slide.shapes.add_shape(shape, left, top, width, height)
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    s.line.fill.background()
    s.shadow.inherit = False
    if adj is not None:
        s.adjustments[0] = adj
    return s


def _rich(p, text, size, color, font=BODY_FONT, bold=False, italic=False):
    """Add runs to paragraph p. **bold**, *italic*, `code` and subscripts such as f_xy are supported."""
    for part in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", text):
        if not part:
            continue
        b, i, fnt, col = bold, italic, font, color
        if part.startswith("**"):
            part, b = part[2:-2], True
        elif part.startswith("`"):
            part, fnt, col = part[1:-1], CODE_FONT, MAROON_DEEP
        elif part.startswith("*"):
            part, i = part[1:-1], True
        # f_xy: a single letter, then one or two lowercase letters set as a subscript
        bits = [part] if fnt == CODE_FONT else re.split(r"(?<![A-Za-z_])([A-Za-z])_([a-z]{1,2})(?![A-Za-z_])", part)
        for k, bit in enumerate(bits):
            if not bit:
                continue
            r = p.add_run()
            r.text = bit
            _font(r, fnt, size, col, bold=b, italic=i or k % 3 > 0)
            if k % 3 == 2:
                r._r.get_or_add_rPr().set("baseline", "-25000")


def _set_bullet(p, char, color, size_pct=80, indent_emu=Inches(0.32), level=0):
    ppr = p._p.get_or_add_pPr()
    left = indent_emu * (level + 1)
    ppr.set("marL", str(int(left)))
    ppr.set("indent", str(-int(indent_emu)))
    for tag in ("a:buClr", "a:buSzPct", "a:buFont", "a:buChar", "a:buNone"):
        for el in ppr.findall(qn(tag)):
            ppr.remove(el)
    clr = etree.SubElement(ppr, qn("a:buClr"))
    etree.SubElement(clr, qn("a:srgbClr"), val=_hex(color))
    etree.SubElement(ppr, qn("a:buSzPct"), val=str(size_pct * 1000))
    etree.SubElement(ppr, qn("a:buFont"), typeface="Arial")
    etree.SubElement(ppr, qn("a:buChar"), char=char)


def _no_bullet(p):
    ppr = p._p.get_or_add_pPr()
    ppr.set("marL", "0")
    ppr.set("indent", "0")
    etree.SubElement(ppr, qn("a:buNone"))


def est_lines(text, width_emu, size):
    chars = max(10, int(width_emu / 914400 * 72 / (size * 0.47)))
    plain = re.sub(r"[*`]", "", text)
    return max(1, -(-len(plain) // chars))


# ---------------------------------------------------------------- deck
class Deck:
    def __init__(self, course, short_title, lesson_label):
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = SW, SH
        self.layout = self.prs.slide_layouts[6]  # blank
        self.course = course
        self.short_title = short_title
        self.lesson_label = lesson_label
        self.slides = []  # (slide, needs_footer)
        self.equations = []  # waiting for a picture, see add_equation_pictures()

    # -- chrome
    def _bg(self, slide):
        fill = slide.background.fill
        fill.solid()
        fill.fore_color.rgb = CREAM

    def _headline(self, slide, title, section=None):
        _rect(slide, 0, 0, SW, HEADLINE_H, MAROON)
        _rect(slide, 0, HEADLINE_H, SW, Inches(0.06), GOLD)
        tb = slide.shapes.add_textbox(MARGIN, 0, SW - 2 * MARGIN - Inches(3.2), HEADLINE_H)
        tf = tb.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.word_wrap = True
        _rich(tf.paragraphs[0], title, 30, WHITE, font=HEAD_FONT, bold=True)
        if section:
            sb = slide.shapes.add_textbox(SW - MARGIN - Inches(3.2), 0, Inches(3.2), HEADLINE_H)
            st = sb.text_frame
            st.vertical_anchor = MSO_ANCHOR.MIDDLE
            st.word_wrap = True
            p = st.paragraphs[0]
            p.alignment = PP_ALIGN.RIGHT
            _rich(p, section, 13, GOLD_SOFT, font=BODY_FONT, italic=True)

    def _footline(self, slide, n, total):
        y = SH - FOOT_H
        widths = [SW * 0.38, SW * 0.47, SW - SW * 0.38 - SW * 0.47]
        fills = [MAROON, ORANGE_INK, GOLD]
        texts = [self.course, self.lesson_label + " · " + self.short_title, f"{n} / {total}"]
        colors = [WHITE, WHITE, INK]
        x = 0
        for w, f, t, c in zip(widths, fills, texts, colors):
            _rect(slide, int(x), y, int(w) + 1, FOOT_H, f)
            tb = slide.shapes.add_textbox(int(x), y, int(w), FOOT_H)
            tf = tb.text_frame
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf.margin_top = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            _rich(p, t, 12, c)
            x += w

    def _new(self, footer=True):
        s = self.prs.slides.add_slide(self.layout)
        self._bg(s)
        self.slides.append((s, footer))
        return s

    def notes(self, slide, text):
        slide.notes_slide.notes_text_frame.text = text.strip()

    # -- slide types
    def title_slide(self, title, subtitle, presenter="Your name", notes=""):
        s = self._new(footer=True)
        box_w, box_h = Inches(10.4), Inches(2.3)
        bx = (SW - box_w) // 2
        _rect(s, bx, Inches(1.75), box_w, box_h, MAROON, MSO_SHAPE.ROUNDED_RECTANGLE, 0.08)
        tb = s.shapes.add_textbox(bx + Inches(0.4), Inches(1.75), box_w - Inches(0.8), box_h)
        tf = tb.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        _rich(p, title, 40, WHITE, font=HEAD_FONT, bold=True)
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(8)
        _rich(p2, subtitle, 22, GOLD_SOFT, font=HEAD_FONT, italic=True)
        _rect(s, (SW - Inches(3)) // 2, Inches(4.45), Inches(3), Inches(0.05), GOLD)
        tb = s.shapes.add_textbox(MARGIN, Inches(4.75), BODY_W, Inches(1.6))
        tf = tb.text_frame
        tf.word_wrap = True
        for i, (t, sz, col, it) in enumerate([(presenter, 22, INK, False),
                                              (self.course, 18, MAROON, False),
                                              (self.lesson_label, 16, MUTED, True)]):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.CENTER
            _rich(p, t, sz, col, italic=it)
        self.notes(s, notes)
        return s

    def outline(self, sections, current=None, notes=""):
        s = self._new()
        self._headline(s, "Outline" if current is None else "Where we are")
        y = BODY_TOP + Inches(0.3)
        for i, name in enumerate(sections):
            active = current is None or i == current
            col = MAROON if active else RGBColor(0xC8, 0xBE, 0xB2)
            circ = _rect(s, MARGIN + Inches(0.5), y, Inches(0.5), Inches(0.5),
                         col, MSO_SHAPE.OVAL)
            tf = circ.text_frame
            tf.margin_left = tf.margin_right = 0
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            _rich(p, str(i + 1), 16, GOLD_SOFT if active else WHITE, font=HEAD_FONT, bold=True)
            tb = s.shapes.add_textbox(MARGIN + Inches(1.2), y - Inches(0.05), BODY_W - Inches(1.5), Inches(0.6))
            tb.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
            tb.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT
            tb.text_frame.word_wrap = True
            _rich(tb.text_frame.paragraphs[0], name, 24, INK if active else MUTED, font=BODY_FONT, bold=(current == i))
            y += Inches(0.82)
        self.notes(s, notes)
        return s

    def frame(self, title, items, section=None, notes=""):
        """items: list of elements placed top to bottom. Element forms:
           ("bullets", [str | (str, level)], size=22)
           ("text", str, size=22)
           ("eq", latex, fallback, size=28)
           ("block", kind, title, [lines], size=20)
           ("code", code_text, output_text or None)
           ("table", [header], [[row]], col_widths_in or None)
           ("cols", [left elements], [right elements]), or more columns
           ("flow", [(heading, title, caption), ...])  boxes joined by arrows
           ("venn", shade, height_in, {region: text})  two-set Venn diagram; see _venn
           ("plot", height_in, options)  function graphs on axes; see _plot
           ("numline", lo, hi, segments, dots)  solution set on a number line; see _numline
           ("gap", inches)
        """
        s = self._new()
        self._headline(s, title, section)
        tree = s.shapes._spTree
        first = len(tree)
        end = self._place(s, items, MARGIN, BODY_TOP, BODY_W) - Inches(0.18)
        free = BODY_BOTTOM - end
        if free < 0:
            print(f"  warning: '{title}' may overflow by {-free / 914400:.2f} in")
        elif free > 0:  # centre the frame body vertically, as beamer does
            shift = int(free // 2)
            for el in list(tree)[first:]:
                for off in el.iter(qn("a:off")):
                    off.set("y", str(int(off.get("y")) + shift))
        self.notes(s, notes)
        return s

    def _place(self, s, items, x, y, w):
        for it in items:
            y = self._element(s, it, x, y, w) + Inches(0.18)
        return y

    def _element(self, s, it, x, y, w):
        kind = it[0]
        if kind == "gap":
            return y + Inches(it[1])
        if kind == "cols":
            gap = Inches(0.4)
            cw = (w - gap * (len(it) - 2)) // (len(it) - 1)  # two or more columns
            return max(self._place(s, c, x + i * (cw + gap), y, cw) for i, c in enumerate(it[1:])) - Inches(0.18)
        if kind == "bullets":
            size = it[2] if len(it) > 2 else 22
            return self._bullets(s, it[1], x, y, w, size)
        if kind == "text":
            size = it[2] if len(it) > 2 else 22
            h = int(est_lines(it[1], w, size) * Pt(size) * 1.3) + Inches(0.12)
            tb = s.shapes.add_textbox(x, y, w, h)
            tf = tb.text_frame
            tf.word_wrap = True
            _rich(tf.paragraphs[0], it[1], size, INK)
            return y + h
        if kind == "eq":
            size = it[3] if len(it) > 3 else 28
            grid = "matrix" in it[1] or "aligned" in it[1]
            tall = 1.3 * (it[1].count(r"\\") // max(1, it[1].count(r"\begin")) - 1) if grid else 0  # rows after 2
            h = Inches(0.4) + Pt(size) * (max(0, tall) + 2.2 if "frac" in it[1] or "binom" in it[1] or grid or "sum" in it[1] or "\\int" in it[1] else 1.3)
            self.equations.append(add_equation(s, it[1], it[2], x, y, w, int(h), size=size))
            return y + int(h)
        if kind == "block":
            return self._block(s, it[1], it[2], it[3], x, y, w, it[4] if len(it) > 4 else 20)
        if kind == "code":
            return self._code(s, it[1], it[2], x, y, w)
        if kind == "flow":
            return self._flow(s, it[1], x, y, w)
        if kind == "table":
            return self._table(s, it[1], it[2], it[3] if len(it) > 3 else None, x, y, w)
        if kind == "venn":
            return self._venn(s, it[1], it[2] if len(it) > 2 else 2.6, it[3] if len(it) > 3 else {}, x, y, w)
        if kind == "plot":
            return self._plot(s, it[1], it[2], x, y, w)
        if kind == "numline":
            return self._numline(s, it[1], it[2], it[3], it[4], x, y, w)
        raise ValueError(kind)

    def _bullets(self, s, items, x, y, w, size):
        lines = 0
        for b in items:
            text, lvl = (b, 0) if isinstance(b, str) else b
            lines += est_lines(text, w - Inches(0.35) * (lvl + 1), size - 2 * lvl) + 0.35
        h = int(lines * Pt(size) * 1.25) + Inches(0.1)
        tb = s.shapes.add_textbox(x, y, w, h)
        tf = tb.text_frame
        tf.word_wrap = True
        for i, b in enumerate(items):
            text, lvl = (b, 0) if isinstance(b, str) else b
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.space_after = Pt(8)
            _set_bullet(p, "\u25B8" if lvl == 0 else "\u2013", MAROON if lvl == 0 else ORANGE_INK,
                        size_pct=100, level=lvl)
            _rich(p, text, size - 2 * lvl, INK)
        return y + h

    def _block(self, s, kind, title, lines, x, y, w, size):
        tfill, tcol, bfill = BLOCK_COLORS[kind]
        head_h = Inches(0.5)
        body_lines = sum(est_lines(l, w - Inches(0.5), size) for l in lines if isinstance(l, str))
        eq_h = lambda l: int(Pt(28) * (3.6 if "matrix" in l[1] and l[1].count(r"\\") > l[1].count(r"\begin") else  # 3 rows
                                       2.4 if "sum_" in l[1] or "matrix" in l[1] or "frac" in l[1] or "binom" in l[1] or "\\int" in l[1] else 1.6)) + Inches(0.1)  # noqa: E731
        eq_extra = sum(eq_h(l) for l in lines if not isinstance(l, str))
        body_h = int(body_lines * Pt(size) * 1.35 + body_lines * Inches(0.05) + eq_extra) + Inches(0.25)
        _rect(s, x, y, w, head_h + body_h, bfill, MSO_SHAPE.ROUNDED_RECTANGLE, 0.06)
        hd = _rect(s, x, y, w, head_h, tfill, MSO_SHAPE.ROUND_2_SAME_RECTANGLE, 0.25)
        tf = hd.text_frame
        tf.margin_left = Inches(0.2)
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        _rich(p, title, 19, tcol, font=HEAD_FONT, bold=True)
        cy = y + head_h + Inches(0.1)
        for l in lines:
            if isinstance(l, str):
                lh = int(est_lines(l, w - Inches(0.5), size) * Pt(size) * 1.35) + Inches(0.05)
                tb = s.shapes.add_textbox(x + Inches(0.1), cy, w - Inches(0.2), lh)
                tb.text_frame.word_wrap = True
                _rich(tb.text_frame.paragraphs[0], l, size, INK)
                cy += lh
            else:  # ("eq", latex, fallback)
                eh = eq_h(l)
                self.equations.append(add_equation(s, l[1], l[2], x + Inches(0.1), cy, w - Inches(0.2), eh, size=24))
                cy += eh
        return y + head_h + body_h

    def _code(self, s, code, output, x, y, w):
        n = code.count("\n") + 1
        longest = max(len(l) for l in code.split("\n"))
        csize = max(12, min(17, int((w - Inches(0.4)) / 12700 / (0.6 * longest))))
        h = int(n * Pt(csize) * 1.25) + Inches(0.3)
        box = _rect(s, x, y, w, h, RGBColor(0xFF, 0xFE, 0xFB), MSO_SHAPE.ROUNDED_RECTANGLE, 0.04)
        box.line.color.rgb = RGBColor(0xD8, 0xCC, 0xB8)
        box.line.width = Pt(1)
        _rect(s, x, y, Inches(0.09), h, GOLD)
        tb = s.shapes.add_textbox(x + Inches(0.2), y + Inches(0.08), w - Inches(0.3), h - Inches(0.1))
        tf = tb.text_frame
        tf.word_wrap = True
        for i, line in enumerate(code.split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            r = p.add_run()
            r.text = line if line else " "
            is_comment = line.strip().startswith("#")
            _font(r, CODE_FONT, csize, MUTED if is_comment else INK, italic=is_comment)
        y += h
        if output:
            n = output.count("\n") + 1
            oh = int(n * Pt(16) * 1.25) + Inches(0.25)
            ob = _rect(s, x, y + Inches(0.08), w, oh, PAPER, MSO_SHAPE.RECTANGLE)
            tf = ob.text_frame
            tf.margin_left = Inches(0.2)
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            for i, line in enumerate(output.split("\n")):
                p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                p.alignment = PP_ALIGN.LEFT
                r = p.add_run()
                r.text = line
                _font(r, CODE_FONT, min(16, csize), MAROON_DEEP)
            y += oh + Inches(0.08)
        return y

    def _flow(self, s, steps, x, y, w):
        fills = [(MAROON, GOLD_SOFT, WHITE), (ORANGE_INK, RGBColor(0xFB, 0xE3, 0xD2), WHITE), (GOLD, INK, INK)]
        n = len(steps)
        arrow_w = Inches(0.7)
        bw = (w - arrow_w * (n - 1)) // n
        bh = Inches(1.9)
        tsize = 28 if max(len(t) for _, t, _ in steps) <= 12 or n < 4 else 22  # long words must fit into narrow boxes
        for i, (head, title, cap) in enumerate(steps):
            bx = x + i * (bw + arrow_w)
            fill, c1, c2 = fills[i % len(fills)]
            box = _rect(s, bx, y, bw, bh, fill, MSO_SHAPE.ROUNDED_RECTANGLE, 0.1)
            tf = box.text_frame
            tf.word_wrap = True
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            for j, (t, sz, col, b, it) in enumerate([(head, 16, c1, False, False), (title, tsize, c2, True, False),
                                                     (cap, 16, c1, False, True)]):
                p = tf.paragraphs[0] if j == 0 else tf.add_paragraph()
                p.alignment = PP_ALIGN.CENTER
                _rich(p, t, sz, col, font=HEAD_FONT, bold=b, italic=it)
            if i < n - 1:
                a = _rect(s, bx + bw + Inches(0.12), y + bh // 2 - Inches(0.22), arrow_w - Inches(0.24),
                          Inches(0.44), GOLD, MSO_SHAPE.RIGHT_ARROW)
        return y + bh

    def _table(self, s, header, rows, widths, x, y, w):
        size = 18
        rh = Inches(0.46)
        h = rh * (len(rows) + 1)
        gt = s.shapes.add_table(len(rows) + 1, len(header), x, y, w, h)
        tbl = gt.table
        tbl_pr = gt._element.graphic.graphicData.tbl.tblPr
        tbl_pr.set("firstRow", "1")
        tbl_pr.set("bandRow", "0")
        style = tbl_pr.find(qn("a:tableStyleId"))
        if style is not None:
            style.text = "{5940675A-B579-460E-94D1-54222C63F5DA}"  # No Style, Table Grid
        if widths:
            for i, wi in enumerate(widths):
                tbl.columns[i].width = Inches(wi)
        for r in range(len(rows) + 1):
            tbl.rows[r].height = rh
            for c in range(len(header)):
                cell = tbl.cell(r, c)
                text = header[c] if r == 0 else rows[r - 1][c]
                cell.fill.solid()
                cell.fill.fore_color.rgb = MAROON if r == 0 else (PAPER if r % 2 == 0 else WHITE)
                cell.margin_left = Inches(0.12)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                tf = cell.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                _rich(p, text, size, WHITE if r == 0 else INK,
                      font=HEAD_FONT if r == 0 else BODY_FONT, bold=(r == 0))
        return y + h

    def _venn(self, s, shade, height_in, labels, x, y, w):
        """Two-set Venn diagram drawn with native shapes, so it stays editable.
        shade: "A", "B", "AB" (intersection), "AuB" (union), "A-B", "B-A",
               "A'" (complement of A), "(AuB)'" (outside both) or "" for none.
        labels: optional text per region: "A-B", "AB", "B-A", "out". "U" renames the box."""
        h = Inches(height_in)
        vw = int(h * 1.6)
        vx = x + (w - vw) // 2
        r = int(h * 0.36)
        d = int(r * 1.05)
        cy = y + h // 2
        c1 = vx + vw // 2 - d // 2
        c2 = c1 + d
        a = math.atan2(math.sqrt(r * r - (d / 2) ** 2), d / 2)

        def arc(cx, t0, t1, n=40):
            return [(int(cx + r * math.cos(t0 + (t1 - t0) * k / n)), int(cy + r * math.sin(t0 + (t1 - t0) * k / n)))
                    for k in range(n + 1)]

        regions = {
            "AB": arc(c1, -a, a) + arc(c2, math.pi - a, math.pi + a),
            "A-B": arc(c1, a, 2 * math.pi - a) + arc(c2, math.pi + a, math.pi - a),
            "B-A": arc(c2, math.pi + a, 3 * math.pi - a) + arc(c1, a, -a),
            "AuB": arc(c1, a, 2 * math.pi - a) + arc(c2, math.pi + a, 3 * math.pi - a),
            "A": arc(c1, 0, 2 * math.pi, 80),
            "B": arc(c2, 0, 2 * math.pi, 80),
        }
        shade_fill = RGBColor(0xF0, 0xB0, 0x86)

        def poly(pts, fill):
            ff = s.shapes.build_freeform(pts[0][0], pts[0][1], scale=1.0)
            ff.add_line_segments(pts[1:], close=True)
            shp = ff.convert_to_shape()
            shp.fill.solid()
            shp.fill.fore_color.rgb = fill
            shp.line.fill.background()
            shp.shadow.inherit = False
            return shp

        uni = _rect(s, vx, y, vw, h, shade_fill if shade in ("A'", "(AuB)'") else WHITE)
        uni.line.color.rgb = MAROON
        uni.line.width = Pt(1.5)
        if shade == "A'":
            poly(regions["A"], WHITE)
        elif shade == "(AuB)'":
            poly(regions["AuB"], WHITE)
        elif shade:
            poly(regions[shade], shade_fill)
        for cx in (c1, c2):
            o = s.shapes.add_shape(MSO_SHAPE.OVAL, cx - r, cy - r, 2 * r, 2 * r)
            o.fill.background()
            o.line.color.rgb = MAROON
            o.line.width = Pt(2)
            o.shadow.inherit = False

        def label(text, lx, ly, size=18, color=INK, font=BODY_FONT, bold=False, italic=False):
            tw, th = Inches(1.6), Inches(0.45)
            tb = s.shapes.add_textbox(int(lx - tw / 2), int(ly - th / 2), tw, th)
            tf = tb.text_frame
            tf.word_wrap = True
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            _rich(p, text, size, color, font=font, bold=bold, italic=italic)

        label("A", c1 - r * 0.75, cy - r * 0.95, 22, MAROON, HEAD_FONT, italic=True)
        label("B", c2 + r * 0.75, cy - r * 0.95, 22, MAROON, HEAD_FONT, italic=True)
        label(labels.get("U", "U"), vx + Inches(0.3), y + Inches(0.25), 20, MAROON, HEAD_FONT, italic=True)
        spots = {"A-B": (c1 - r * 0.5, cy), "AB": ((c1 + c2) / 2, cy), "B-A": (c2 + r * 0.5, cy),
                 "out": (vx + vw - Inches(0.8), y + h - Inches(0.3))}
        for k, t in labels.items():
            if k != "U":
                label(t, *spots[k], 16)
        return y + h

    @staticmethod
    def _stroke(s, pts, color, width_pt, dashed=False):
        """An open polyline through pts (EMU), drawn as one editable freeform."""
        ff = s.shapes.build_freeform(int(pts[0][0]), int(pts[0][1]), scale=1.0)
        ff.add_line_segments([(int(a), int(b)) for a, b in pts[1:]], close=False)
        shp = ff.convert_to_shape()
        shp.fill.background()
        shp.line.color.rgb = color
        shp.line.width = Pt(width_pt)
        shp.shadow.inherit = False
        if dashed:
            shp.line.dash_style = MSO_LINE.DASH
        return shp

    @staticmethod
    def _label(s, text, cx, cy, size=14, color=INK, italic=False, width_in=1.8, align=PP_ALIGN.CENTER):
        tw, th = Inches(width_in), Inches(0.36)
        left = {PP_ALIGN.CENTER: cx - tw / 2, PP_ALIGN.LEFT: cx, PP_ALIGN.RIGHT: cx - tw}[align]
        tb = s.shapes.add_textbox(int(left), int(cy - th / 2), tw, th)
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.paragraphs[0].alignment = align
        _rich(tf.paragraphs[0], text, size, color, font=BODY_FONT, italic=italic)

    def _plot(self, s, height_in, o, x, y, w):
        """Function graphs on axes, drawn with native shapes.
        o: x=(lo, hi), y=(lo, hi), curves=[(fn, lo, hi, color)],
           points=[(px, py, text, "left"|"right"|"above"|"below")],
           dashes=[((x1, y1), (x2, y2))], labels=[(px, py, text, color)],
           arrows=[((x1, y1), (x2, y2), color)] for vectors, polys=[([(x, y), ...], fill)] for shaded shapes,
           arcs=[(from_deg, to_deg, radius)] for angles at the origin,
           paths=[([(x, y), ...], color, width_pt)] for any other line, axes=False to hide the axes,
           tick=spacing of the axis numbers (default 1; 0 hides them), aspect=width/height (default 1.4)."""
        h = Inches(height_in)
        pw = min(int(h * o.get("aspect", 1.4)), int(w))
        px, (x0, x1), (y0, y1) = x + (w - pw) // 2, o["x"], o["y"]
        X = lambda v: px + (v - x0) / (x1 - x0) * pw
        Y = lambda v: y + h - (v - y0) / (y1 - y0) * h
        frame = _rect(s, px, y, pw, h, WHITE)
        frame.line.color.rgb = RGBColor(0xD8, 0xCC, 0xB8)
        frame.line.width = Pt(1)
        for pts, fill in o.get("polys", []):
            ff = s.shapes.build_freeform(int(X(pts[0][0])), int(Y(pts[0][1])), scale=1.0)
            ff.add_line_segments([(int(X(a)), int(Y(b))) for a, b in pts[1:]], close=True)
            shp = ff.convert_to_shape()
            shp.fill.solid()
            shp.fill.fore_color.rgb = fill
            shp.line.fill.background()
            shp.shadow.inherit = False
        if o.get("axes", True):
            self._stroke(s, [(px, Y(0)), (px + pw, Y(0))], MUTED, 1.25)
            self._stroke(s, [(X(0), y), (X(0), y + h)], MUTED, 1.25)
        t = o.get("tick", 1) if o.get("axes", True) else 0
        for k in range(math.ceil(x0 / t), math.floor(x1 / t) + 1) if t else ():
            if k and x0 < k * t < x1:
                self._stroke(s, [(X(k * t), Y(0) - Pt(3)), (X(k * t), Y(0) + Pt(3))], MUTED, 1)
                self._label(s, str(k * t).replace("-", "\u2212"), X(k * t), Y(0) + Pt(12), 12, MUTED, width_in=0.4)
        for k in range(math.ceil(y0 / t), math.floor(y1 / t) + 1) if t else ():
            if k and y0 < k * t < y1:
                self._stroke(s, [(X(0) - Pt(3), Y(k * t)), (X(0) + Pt(3), Y(k * t))], MUTED, 1)
                self._label(s, str(k * t).replace("-", "\u2212"), X(0) - Pt(6), Y(k * t), 12, MUTED,
                            width_in=0.4, align=PP_ALIGN.RIGHT)
        for a, b in o.get("dashes", []):
            self._stroke(s, [(X(a[0]), Y(a[1])), (X(b[0]), Y(b[1]))], MUTED, 1.5, dashed=True)
        for fn, lo, hi, color in o.get("curves", []):
            n = 240
            pts = [(lo + (hi - lo) * i / n, fn(lo + (hi - lo) * i / n)) for i in range(n + 1)]
            pts = [(X(a), Y(b)) for a, b in pts if y0 <= b <= y1]  # keep the curve inside the frame
            if len(pts) > 1:
                self._stroke(s, pts, color, 3)
        for pts, color, width in o.get("paths", []):
            self._stroke(s, [(X(a), Y(b)) for a, b in pts], color, width)
        for d0, d1, rad in o.get("arcs", []):
            turn = [math.radians(d0 + (d1 - d0) * i / 24) for i in range(25)]
            self._stroke(s, [(X(rad * math.cos(v)), Y(rad * math.sin(v))) for v in turn], INK, 1.5)
        for a, b, color in o.get("arrows", []):
            line = self._stroke(s, [(X(a[0]), Y(a[1])), (X(b[0]), Y(b[1]))], color, 3)
            etree.SubElement(line.line._get_or_add_ln(), qn("a:tailEnd"), type="triangle", w="med", len="med")
        for qx, qy, text, side in o.get("points", []):
            r = Pt(5)
            dot = _rect(s, int(X(qx) - r), int(Y(qy) - r), 2 * r, 2 * r, GOLD, MSO_SHAPE.OVAL)
            dot.line.color.rgb = INK
            dot.line.width = Pt(1)
            dx, dy, al = {"left": (-10, 0, PP_ALIGN.RIGHT), "right": (10, 0, PP_ALIGN.LEFT),
                          "above": (0, -16, PP_ALIGN.CENTER), "below": (0, 17, PP_ALIGN.CENTER)}[side]
            if text:
                self._label(s, text, X(qx) + Pt(1) * dx, Y(qy) + Pt(1) * dy, 14, INK, align=al)
        for qx, qy, text, color in o.get("labels", []):
            self._label(s, text, X(qx), Y(qy), 17, color, italic=True)
        return y + h

    def _numline(self, s, lo, hi, segments, dots, x, y, w):
        """Number line from lo to hi with a tick at each integer.
        segments: [(a, b)], with None for an end that runs on forever.
        dots: [(value, included)]: filled when the endpoint is included, open when not."""
        h, lw = Inches(0.95), min(int(w), Inches(8))
        lx, cy = x + (w - lw) // 2, y + Inches(0.32)
        X = lambda v: lx + Inches(0.5) + (v - lo) / (hi - lo) * (lw - Inches(1))
        self._stroke(s, [(lx, cy), (lx + lw, cy)], MUTED, 1.75)
        for v in range(lo, hi + 1):
            self._stroke(s, [(X(v), cy - Pt(6)), (X(v), cy + Pt(6))], MUTED, 1.5)
            self._label(s, str(v).replace("-", "\u2212"), X(v), cy + Pt(22), 16, width_in=0.6)
        for a, b in segments:
            xa, xb = (lx if a is None else X(a)), (lx + lw if b is None else X(b))
            self._stroke(s, [(xa, cy), (xb, cy)], ORANGE_INK, 6)
            d = Pt(9)
            if a is None:
                self._stroke(s, [(xa + d, cy - d), (xa, cy), (xa + d, cy + d)], ORANGE_INK, 5)
            if b is None:
                self._stroke(s, [(xb - d, cy - d), (xb, cy), (xb - d, cy + d)], ORANGE_INK, 5)
        for v, included in dots:
            r = Pt(8)
            dot = _rect(s, int(X(v) - r), int(cy - r), 2 * r, 2 * r, ORANGE_INK if included else CREAM, MSO_SHAPE.OVAL)
            dot.line.color.rgb = ORANGE_INK
            dot.line.width = Pt(3)
        return y + h

    def save(self, path):
        add_equation_pictures(self.equations)
        total = len(self.slides)
        for i, (s, footer) in enumerate(self.slides, 1):
            if footer:
                self._footline(s, i, total)
        self.prs.core_properties.title = f"{self.lesson_label}: {self.short_title}"
        self.prs.core_properties.author = "Mathematical Foundations for AI (CC BY 4.0)"
        self.prs.save(path)
