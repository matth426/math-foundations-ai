"""Draw the site's illustrations and icons as self-contained, animated SVG files.

Run from the repo root:  python tools/illustrations/build.py
Output: assets/img/*.svg and assets/img/icons/*.svg

Every scene uses the course palette. Motion is plain CSS inside each file, so it
plays when the file is used in an <img>. Browsers don't pass the reduced-motion
setting into an <img>, so each scene also gets a motionless copy in
assets/img/still/, which the pages pick with <picture>.
"""
import math
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "img")

DEEP, MAROON, ROSE = "#4A111A", "#7A1F2B", "#B8404B"
RUST, ORANGE, PEACH = "#B4531C", "#E0702A", "#F5B37A"
GOLD, GOLD_L, CREAM, PAPER, INK = "#C9A227", "#EBCB5B", "#FFFDF8", "#F6E9D6", "#2B2B2B"
SKIN, SKIN_D = "#C98A5E", "#A96C43"

CSS = """
.sway{animation:sway 5s ease-in-out infinite alternate}
.sway.b{animation-duration:6.5s;animation-delay:-2s}
.sway.c{animation-duration:7.5s;animation-delay:-4s}
@keyframes sway{from{transform:rotate(-3deg)}to{transform:rotate(4deg)}}
.float{animation:float 4s ease-in-out infinite alternate}
.float.b{animation-duration:5s;animation-delay:-2s}
.float.c{animation-duration:5.6s;animation-delay:-3.4s}
@keyframes float{from{transform:translateY(5px)}to{transform:translateY(-7px)}}
"""
CALM = "*{animation:none!important}"


def svg(name, w, h, body, css="", defs=""):
    grads = f"""<linearGradient id="gFrame" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{GOLD_L}"/><stop offset="1" stop-color="{ORANGE}"/></linearGradient>
<linearGradient id="gRose" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#D4606A"/><stop offset="1" stop-color="{MAROON}"/></linearGradient>
<linearGradient id="gOrange" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{PEACH}"/><stop offset="1" stop-color="{ORANGE}"/></linearGradient>
<linearGradient id="gGold" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{GOLD_L}"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>"""
    for folder, extra in ((".", ""), ("still", CALM)):
        text = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" fill="none">\n'
                f"<style>{CSS}{css}{extra}</style>\n<defs>{grads}{defs}</defs>\n{body}\n</svg>\n")
        with open(os.path.join(OUT, folder, name + ".svg"), "w", encoding="utf-8") as f:
            f.write(text)


# ---------- shared pieces ----------
def leaf(x, y, h, w, rot, fill, cls="sway", vein="#fff"):
    veins = "".join(f"M0 {-h*t:.0f}L{-w*.5:.0f} {-h*(t+.16):.0f}M0 {-h*t:.0f}L{w*.5:.0f} {-h*(t+.16):.0f}" for t in (.28, .46, .62))
    return (f'<g transform="translate({x} {y}) rotate({rot})"><g class="{cls}">'
            f'<path d="M0 0C{-w} {-h*.25:.0f} {-w*.95:.0f} {-h*.75:.0f} 0 {-h}C{w*.95:.0f} {-h*.75:.0f} {w} {-h*.25:.0f} 0 0Z" fill="url(#{fill})"/>'
            f'<path d="M0 0V{-h*.86:.0f}{veins}" stroke="{vein}" stroke-opacity=".32" stroke-width="2.5" stroke-linecap="round"/></g></g>')


def bush(x, y, s, fill="url(#gGold)"):
    return (f'<path transform="translate({x} {y}) scale({s})" fill="{fill}" '
            'd="M0 0C-4 -26 18 -40 36 -32C42 -62 84 -70 100 -44C124 -58 152 -40 148 -14C160 -14 164 -6 162 0Z"/>')


def ground(x, y, w, o=.28):
    return f'<rect x="{x}" y="{y}" width="{w}" height="9" rx="4.5" fill="#2E0910" fill-opacity="{o}"/>'


def books(x, y, s=1):
    return f"""<g transform="translate({x} {y}) scale({s})">
<path d="M34 -52H250V0H34Z" fill="{PAPER}"/><path d="M34 -30H250V-20H34Z" fill="#E3CFB2"/>
<path d="M22 -60H250V-50H36Q44 -30 36 -10H250V0H22Q34 -30 22 -60Z" fill="{ROSE}"/>
<path d="M66 -50h14v22l-7 -6l-7 6Z" fill="{MAROON}"/>
<path d="M26 -112H226V-68H26Q8 -68 8 -90T26 -112Z" fill="{CREAM}"/><path d="M26 -92H226V-82H14Q16 -92 26 -92Z" fill="#E9D9C0"/>
<path d="M226 -122H24Q-8 -120 -8 -91T24 -60H226V-70H28Q8 -70 8 -91T28 -112H226Z" fill="url(#gFrame)"/>
<path d="M170 -112h16v26l-8 -7l-8 7Z" fill="{ORANGE}"/></g>"""


SIGMA = "M13 -13V-17H-13L3 0L-13 17H13V13"
PIPS = {1: ((0, 0),), 2: ((-6, -6), (6, 6)), 3: ((-7, -7), (0, 0), (7, 7)), 4: ((-6, -6), (6, -6), (-6, 6), (6, 6))}  # dots on a tile
PI = "M-16 -10Q-14 -14 -8 -14H16M-6 -14Q-6 6 -11 14M7 -14V8Q7 15 14 13"
ROOT = "M-17 2H-11L-4 15L4 -14H18"
INTEGRAL = "M10 -16Q2 -22 0 -8V8Q-2 22 -10 16"


def chip(x, y, r, glyph, bg, fg, cls="float"):
    return (f'<g transform="translate({x} {y})"><g class="{cls}"><circle r="{r}" fill="{bg}"/>'
            f'<path transform="scale({r/36:.2f})" d="{glyph}" stroke="{fg}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></g></g>')


def person(x, y, s=1):
    """Presenter facing left, one arm raised toward the screen, a laptop in the other."""
    return f"""<g transform="translate({x} {y}) scale({s})">
<path d="M-24 -140L-38 -8H-17L4 -96L16 -8H38L31 -140Z" fill="#35101A"/>
<path d="M4 -96L8 -128" stroke="#5A2430" stroke-width="2"/>
<path d="M-38 -9H-16V0H-52Q-51 -7 -38 -9ZM16 -9H38V0H2Q3 -7 16 -9Z" fill="#1D070C"/>
<g transform="translate(-42 -186)"><g class="tap"><path d="M0 0Q-34 -12 -54 -34" stroke="{GOLD}" stroke-width="17" stroke-linecap="round"/>
<path d="M-56 -37L-66 -48" stroke="{SKIN}" stroke-width="12" stroke-linecap="round"/><path d="M-66 -48L-80 -58" stroke="{SKIN}" stroke-width="6" stroke-linecap="round"/></g></g>
<path d="M-6 -200Q-24 -186 -42 -186" stroke="{GOLD}" stroke-width="20" stroke-linecap="round"/>
<path d="M-26 -130C-32 -168 -30 -206 -4 -214C22 -221 42 -206 42 -178C42 -158 35 -142 33 -130Z" fill="url(#gGold)"/>
<path d="M-26 -130H33V-138H-27Z" fill="#A98516"/>
<path d="M-4 -232H12V-210Q4 -203 -4 -210Z" fill="{SKIN_D}"/>
<g class="nod"><path d="M-14 -254Q-15 -228 0 -226Q17 -226 17 -248V-262H-13Z" fill="{SKIN}"/><path d="M-17 -256Q-24 -272 -8 -274Q2 -284 14 -276Q29 -275 26 -259Q29 -247 19 -241Q15 -244 14 -252Q4 -252 2 -259Q-8 -253 -17 -256Z" fill="#35101A"/></g>
<path d="M-54 -172L-14 -166L-6 -138L-48 -142Z" fill="{PEACH}" stroke="{RUST}" stroke-width="2" stroke-linejoin="round"/><path d="M-48 -142L-6 -138L6 -141L-2 -168L-14 -166Z" fill="#D9C6A8"/><circle cx="-31" cy="-155" r="4" fill="{ROSE}"/>
<path d="M28 -194Q50 -162 32 -148Q20 -140 0 -142" stroke="#DDB53A" stroke-width="18" stroke-linecap="round"/><circle cx="-6" cy="-141" r="7.5" fill="{SKIN}"/></g>"""


def tangent_css():
    """Keyframes for a dot with a tangent line on the week 6 curve, from left to right and back."""
    move, turn = [], []
    for i in range(17):
        t = .12 + .76 * i / 16
        x, y = 124 + 168 * t, 106 + 400 * t * (1 - t)
        a = math.degrees(math.atan2(400 * (1 - 2 * t), 168))
        move.append(f"{i*6.25:g}%{{transform:translate({x:.1f}px,{y:.1f}px)}}")
        turn.append(f"{i*6.25:g}%{{transform:rotate({a:.1f}deg)}}")
    return (".go{transform:translate(243.300px,188.400px);animation:go 7s ease-in-out infinite alternate}.tl{transform:rotate(-45deg);animation:tl 7s ease-in-out infinite alternate}\n"
            "@keyframes go{" + "".join(move) + "}\n@keyframes tl{" + "".join(turn) + "}")


CURVE_CSS = tangent_css()


# ---------- landing hero ----------
def hero():
    rows = ""
    lines = lambda y: "".join(f'<rect x="436" y="{y+i*15}" width="{w}" height="7" rx="3.5" fill="#EBD6BE"/>' for i, w in enumerate((118, 104, 72)))
    for y in (268, 330, 392):
        rows += f'<rect x="348" y="{y}" width="74" height="50" rx="5" fill="#F6E3CF"/>' + lines(y + 4)
    pics = f"""<g stroke-width="2.6"><circle cx="376" cy="293" r="14" fill="{ROSE}" fill-opacity=".25" stroke="{MAROON}"/><circle cx="393" cy="293" r="14" fill="{ORANGE}" fill-opacity=".3" stroke="{RUST}"/></g>
<path d="M357 372V338M355 370H414" stroke="{RUST}" stroke-width="2"/><path class="curve" pathLength="1" d="M359 366C372 366 374 341 384 341S398 366 412 366" stroke="{MAROON}" stroke-width="3" stroke-linecap="round"/>
<path d="M368 401h-6v32h6M402 401h6v32h-6" stroke="{MAROON}" stroke-width="2.6"/><g fill="{ORANGE}"><circle cx="376" cy="409" r="3.4"/><circle cx="394" cy="409" r="3.4"/><circle cx="376" cy="425" r="3.4"/><circle cx="394" cy="425" r="3.4"/></g>"""
    body = "\n".join([
        ground(30, 476, 726),
        leaf(236, 420, 330, 74, -16, "gRose"),
        leaf(196, 430, 220, 56, -44, "gOrange", "sway b"),
        leaf(630, 470, 250, 56, 20, "gRose", "sway c"),
        leaf(656, 474, 150, 38, 40, "gOrange", "sway b"),
        bush(140, 420, 1.35), bush(600, 476, .62, RUST),
        books(46, 476, 1.16),
        f'<rect x="318" y="44" width="276" height="434" rx="24" fill="url(#gFrame)"/>',
        f'<path d="M346 58H374Q376 72 390 72H522Q536 72 538 58H566Q580 58 580 72V448Q580 464 566 464H346Q332 464 332 448V72Q332 58 346 58Z" fill="{CREAM}"/>',
        '<circle cx="456" cy="58" r="3.5" fill="#fff"/><rect x="418" y="452" width="76" height="6" rx="3" fill="#EBD6BE"/>',
        '<rect x="348" y="88" width="216" height="164" rx="8" fill="#F3DCC6"/>',
        # The lesson on screen: two vectors, then the play button
        f'<path d="M372 232V108M364 224H548" stroke="{RUST}" stroke-opacity=".35" stroke-width="2"/>',
        f'<path d="M372 224L520 196M508 191L521 196L511 205" stroke="{MAROON}" stroke-opacity=".5" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<path d="M372 224L404 120M394 129L405 118L410 133" stroke="{ORANGE}" stroke-opacity=".75" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>',
        '<g transform="translate(458 166)"><circle class="ring" r="38" fill="#fff"/><circle r="38" fill="#fff"/>'
        f'<path d="M-10 -17Q-10 -20 -7 -18L18 -2Q20 0 18 2L-7 18Q-10 20 -10 17Z" fill="{ORANGE}"/></g>',
        rows, pics,
        '<path d="M318 390V454Q318 478 342 478H250Z" fill="#2E0910" fill-opacity=".16"/>',
        person(626, 478, 1.24),
        chip(92, 226, 30, SIGMA, CREAM, MAROON), chip(274, 60, 24, PI, GOLD_L, DEEP, "float b"), chip(712, 132, 27, INTEGRAL, CREAM, RUST, "float c"),
    ])
    css = f"""
.ring{{animation:ring 3.2s ease-out infinite;opacity:0}}
@keyframes ring{{0%,30%{{transform:scale(1);opacity:.75}}85%,100%{{transform:scale(1.75);opacity:0}}}}
.tap{{animation:tap 3.2s ease-in-out infinite}}
@keyframes tap{{0%,55%,100%{{transform:rotate(-7deg)}}22%,32%{{transform:rotate(3deg)}}}}
.nod{{animation:nod 6.4s ease-in-out infinite;transform-origin:4px -226px}}
@keyframes nod{{0%,60%,100%{{transform:rotate(0)}}75%{{transform:rotate(5deg)}}}}
.curve{{stroke-dasharray:1;animation:draw 6s ease-in-out infinite}}
@keyframes draw{{0%{{stroke-dashoffset:1}}35%,90%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:-1}}}}
"""
    svg("hero-learning", 780, 500, body, css)


# ---------- robot mascot: peeks over the top edge of a panel ----------
def robot():
    body = f"""<path d="M120 44V24" stroke="{GOLD_L}" stroke-width="7"/><circle class="lamp" cx="120" cy="17" r="12" fill="{GOLD_L}"/>
<path d="M58 176Q58 158 78 158H162Q182 158 182 176Z" fill="{ORANGE}"/><rect x="98" y="146" width="44" height="16" fill="{PEACH}"/>
<rect x="24" y="76" width="18" height="42" rx="9" fill="{ORANGE}"/><rect x="198" y="76" width="18" height="42" rx="9" fill="{ORANGE}"/>
<rect x="38" y="42" width="164" height="108" rx="36" fill="{CREAM}"/><rect x="56" y="62" width="128" height="68" rx="28" fill="{DEEP}"/>
<g class="look"><g class="blink" fill="{GOLD_L}"><rect x="83" y="80" width="18" height="32" rx="9"/><rect x="139" y="80" width="18" height="32" rx="9"/></g></g>
<path d="M14 176Q12 156 32 156T50 176ZM190 176Q188 156 208 156T226 176Z" fill="{PEACH}"/>"""
    css = """
.blink{transform-origin:120px 96px;animation:blink 5s infinite}
@keyframes blink{0%,91%,97%,100%{transform:scaleY(1)}94%{transform:scaleY(.1)}}
.look{animation:look 10s ease-in-out infinite}
@keyframes look{0%,20%,100%{transform:translate(0,3px)}28%,48%{transform:translate(-13px,5px)}58%,80%{transform:translate(13px,5px)}}
.lamp{animation:lamp 1.8s ease-in-out infinite alternate}@keyframes lamp{from{fill-opacity:.5}to{fill-opacity:1}}
"""
    svg("robot", 240, 176, body, css)


# ---------- explorer: line art that stands on the panel's ground line ----------
def explorer():
    s = f'stroke="{MAROON}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'
    def lf(x, y, h, w, r, cls, col=MAROON, fill=CREAM):
        return (f'<g transform="translate({x} {y}) rotate({r})"><g class="{cls}"><path d="M0 0C{-w} {-h*.3:.0f} {-w} {-h*.8:.0f} 0 {-h}C{w} {-h*.8:.0f} {w} {-h*.3:.0f} 0 0Z" fill="{fill}" stroke="{col}" stroke-width="2.6"/>'
                f'<path d="M0 0V{-h*.7:.0f}" stroke="{col}" stroke-width="2"/></g></g>')
    def pot(x, w):
        return f'<path d="M{x-w} 140H{x+w}V158H{x+w-7}L{x+w-16} 228H{x-w+16}L{x-w+7} 158H{x-w}Z" fill="{CREAM}" {s}/><path d="M{x-w+7} 158H{x+w-7}" {s}/>'
    left = "".join(lf(78, 146, h, w, r, c, col) for h, w, r, c, col in
                   ((104, 17, -48, "sway", ORANGE), (104, 17, 46, "sway b", ORANGE), (124, 18, -24, "sway c", MAROON), (124, 18, 22, "sway", MAROON), (136, 19, -1, "sway b", MAROON)))
    right = "".join(lf(338, 146, h, w, r, c, col, f) for h, w, r, c, col, f in
                    ((96, 24, -52, "sway b", ORANGE, CREAM), (96, 24, 52, "sway", ORANGE, CREAM), (116, 27, -26, "sway c", ORANGE, "#FBE3CE"), (116, 27, 26, "sway b", ORANGE, "#FBE3CE"), (124, 27, 0, "sway", MAROON, CREAM)))
    man = f"""<path d="M136 228C138 190 152 166 184 162H232C262 168 274 196 276 228Z" fill="{MAROON}"/>
<path d="M190 142V168Q208 184 226 166V136Z" fill="{CREAM}" {s}/>
<g class="scan"><path d="M178 92Q176 150 208 152Q238 150 238 104V84H180Z" fill="{CREAM}" {s}/>
<path d="M178 116Q166 112 168 122T180 130" fill="{CREAM}" {s}/>
<path d="M170 110Q154 102 164 88Q154 70 174 64Q180 46 202 52Q220 40 234 54Q254 54 250 74Q258 86 242 92Q226 96 214 86Q206 98 192 92Q184 98 184 112Q176 116 170 110Z" fill="{DEEP}"/>
<g stroke="{ORANGE}" stroke-width="3"><circle cx="201" cy="111" r="10.5"/><circle cx="227" cy="111" r="10.5"/><path d="M211.5 110H216.5M190.5 110L182 108"/></g>
</g>
<path d="M262 228Q284 214 300 222Q314 224 310 214Q296 202 278 204Q262 204 248 214" fill="{CREAM}" {s}/><path d="M300 222Q292 218 286 220" {s}/>
<path d="M150 228Q128 214 112 222Q98 224 102 214Q116 202 134 204Q150 204 164 214" fill="{CREAM}" {s}/><path d="M112 222Q120 218 126 220" {s}/>"""
    body = pot(338, 44) and right + pot(338, 44) + left + pot(78, 46) + man + f'<path d="M0 228.7H420" stroke="{MAROON}" stroke-width="2.6"/>'
    css = """
.scan{animation:scan 9s ease-in-out infinite;transform-origin:208px 160px}
@keyframes scan{0%,15%,100%{transform:rotate(-2deg)}40%,60%{transform:rotate(3deg)}78%,88%{transform:rotate(1deg)}}
"""
    svg("explorer", 420, 230, body, css)
    # A ball that hops along ever-smaller parabolas: what the explorer is watching
    path = "M20 200Q100 0 180 200Q240 60 300 200Q345 110 390 200Q420 150 450 200"
    svg("hopper", 480, 230, f"""<path d="{path}" stroke="{ORANGE}" stroke-width="2.4" stroke-dasharray="2 9" stroke-linecap="round"/>
<g fill="{CREAM}" {s}><circle cx="180" cy="228" r="3"/><circle cx="300" cy="228" r="3"/><circle cx="390" cy="228" r="3"/></g>
<path d="M452 228V136" {s}/><path class="flag" d="M452 138L418 150L452 162Z" fill="{GOLD}" {s}/>
<circle class="ball" cx="0" cy="0" r="13" fill="{ORANGE}" {s}/><path d="M0 228.7H480" stroke="{MAROON}" stroke-width="2.6"/>""",
        f""".ball{{offset-path:path('M20 214Q100 14 180 214Q240 74 300 214Q345 124 390 214Q420 164 450 214');offset-distance:30%;animation:hop 7s linear infinite}}
@keyframes hop{{0%{{offset-distance:0%}}80%,100%{{offset-distance:100%}}}}
.flag{{animation:flag 1.6s ease-in-out infinite alternate;transform-origin:452px 150px}}
@keyframes flag{{from{{transform:skewY(-5deg)}}to{{transform:skewY(5deg)}}}}""")


# ---------- page scenes (420 x 300), shown on the maroon header ----------
def scene(name, main, css="", leaves=True):
    back = (leaf(92, 264, 176, 38, -12, "gRose") + leaf(92, 268, 104, 28, -46, "gOrange", "sway b")
            + leaf(344, 264, 150, 36, 16, "gOrange", "sway c") + bush(296, 268, .62)) if leaves else ""
    svg(name, 420, 300, ground(24, 266, 372) + back + main, css)


def scenes():
    # Week 1: a stack of books and the course symbols
    scene("week-01", books(92, 268, .98) + chip(150, 92, 32, SIGMA, CREAM, MAROON) + chip(232, 58, 26, PI, GOLD_L, DEEP, "float b") + chip(296, 112, 28, INTEGRAL, CREAM, RUST, "float c"))

    # 1.1: a course calendar filling with ticks
    ticks = ""
    for i in range(18):
        x, y = 136 + (i % 6) * 30, 134 + (i // 6) * 36
        hot = i in (8, 17)
        ticks += f'<rect x="{x-11}" y="{y-13}" width="22" height="26" rx="5" fill="{GOLD_L if hot else "#F6E3CF"}"/>'
        if i < 8:
            ticks += f'<path class="tk" style="animation-delay:{i*.35:.2f}s" d="M{x-6} {y}l4 5l8 -10" stroke="{MAROON}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
    scene("lesson-1-1", f'<rect x="106" y="62" width="210" height="206" rx="16" fill="{CREAM}"/><path d="M106 104V78Q106 62 122 62H300Q316 62 316 78V104Z" fill="url(#gFrame)"/>'
          f'<path d="M152 50V76M270 50V76" stroke="{DEEP}" stroke-width="9" stroke-linecap="round"/>{ticks}<rect x="126" y="240" width="110" height="8" rx="4" fill="#EBD6BE"/>',
          ".tk{animation:tk 9s infinite}@keyframes tk{0%{opacity:0;}4%,92%{opacity:1}100%{opacity:0}}")

    # 1.2: a friendly robot whose chest shows a curve
    scene("lesson-1-2", f"""<g class="float"><path d="M210 52V30" stroke="{GOLD_L}" stroke-width="6"/><circle class="lamp" cx="210" cy="24" r="10" fill="{GOLD_L}"/>
<rect x="142" y="50" width="136" height="88" rx="28" fill="{CREAM}"/><rect x="158" y="68" width="104" height="52" rx="22" fill="{DEEP}"/>
<g class="eyes" fill="{GOLD_L}"><rect x="178" y="82" width="14" height="22" rx="7"/><rect x="228" y="82" width="14" height="22" rx="7"/></g>
<rect x="130" y="80" width="12" height="30" rx="6" fill="{ORANGE}"/><rect x="278" y="80" width="12" height="30" rx="6" fill="{ORANGE}"/></g>
<rect x="192" y="138" width="36" height="16" fill="{PEACH}"/><path d="M146 170Q146 150 166 150H254Q274 150 274 170V238Q274 254 258 254H162Q146 254 146 238Z" fill="url(#gFrame)"/>
<rect x="164" y="168" width="92" height="62" rx="8" fill="{CREAM}"/><path d="M174 220V178M172 218H246" stroke="{RUST}" stroke-opacity=".5" stroke-width="2.5"/>
<path class="curve" pathLength="1" d="M178 214C196 214 200 182 211 182S228 214 244 214" stroke="{MAROON}" stroke-width="4" stroke-linecap="round"/>
<path d="M146 178Q112 184 116 220" stroke="{PEACH}" stroke-width="14" stroke-linecap="round"/><g transform="translate(274 178)"><g class="wave"><path d="M0 0Q38 -4 40 -44" stroke="{PEACH}" stroke-width="14" stroke-linecap="round"/><circle cx="40" cy="-50" r="12" fill="{CREAM}"/></g></g>
<path d="M172 254h24v14h-32q0 -10 8 -14ZM224 254h24q8 4 8 14h-32Z" fill="{DEEP}"/>""",
          """.eyes{transform-origin:210px 93px;animation:bl 4.5s infinite}@keyframes bl{0%,92%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}
.wave{animation:wv 1.4s ease-in-out infinite alternate}@keyframes wv{from{transform:rotate(-7deg)}to{transform:rotate(9deg)}}
.lamp{animation:lp 1.8s ease-in-out infinite alternate}@keyframes lp{from{fill-opacity:.45}to{fill-opacity:1}}
.curve{stroke-dasharray:1;animation:cv 5s ease-in-out infinite}@keyframes cv{0%{stroke-dashoffset:1}40%,100%{stroke-dashoffset:0}}""")

    # 1.3: a laptop where code types itself
    rows = [(70, ORANGE, 40, "#9CDCFE"), (34, GOLD_L, 86, CREAM), (96, "#9CDCFE", 26, GOLD_L), (50, ORANGE, 60, CREAM), (28, GOLD_L, 44, "#9CDCFE")]
    code = ""
    for i, (a, c1, b, c2) in enumerate(rows):
        y = 104 + i * 22
        code += f'<g class="ln" style="animation-delay:{i*.7:.1f}s"><rect x="136" y="{y}" width="{a}" height="8" rx="4" fill="{c1}"/><rect x="{144+a}" y="{y}" width="{b}" height="8" rx="4" fill="{c2}"/></g>'
    scene("lesson-1-3", f'<rect x="102" y="58" width="216" height="172" rx="14" fill="url(#gFrame)"/><rect x="112" y="68" width="196" height="152" rx="7" fill="#1E1E1E"/>'
          f'<g><circle cx="126" cy="81" r="4" fill="{ROSE}"/><circle cx="140" cy="81" r="4" fill="{GOLD}"/><circle cx="154" cy="81" r="4" fill="{PEACH}"/></g>{code}<rect class="cur" x="242" y="190" width="5" height="14" fill="#fff"/>'
          f'<path d="M66 230H354L342 262Q340 268 332 268H88Q80 268 78 262Z" fill="{CREAM}"/><path d="M176 230H244L240 240H180Z" fill="#E3CFB2"/>' + chip(342, 66, 26, SIGMA, CREAM, MAROON, "float b"),
          """.ln{animation:ln 9s steps(18) infinite backwards;transform-origin:136px 0}@keyframes ln{0%{transform:scaleX(0)}8%,95%{transform:scaleX(1)}100%{transform:scaleX(0)}}
.cur{animation:cu 1s steps(2) infinite}@keyframes cu{from{opacity:1}to{opacity:0}}""")

    tri = lambda x, y, c: f'<path d="M{x} {y-12}L{x+13} {y+10}H{x-13}Z" fill="{c}"/>'
    sq = lambda x, y, c: f'<rect x="{x-10}" y="{y-10}" width="20" height="20" rx="4" fill="{c}"/>'
    dot = lambda x, y, c: f'<circle cx="{x}" cy="{y}" r="11" fill="{c}"/>'
    f = lambda g, k="": f'<g class="float {k}">{g}</g>'

    # Week 2: a set beside a truth table
    cells = "".join(f'<rect x="{262+c*32}" y="{112+r*32}" width="26" height="26" rx="6" fill="{(GOLD_L if v else "#F6E3CF")}"/>' + (f'<path d="M{269+c*32} {125+r*32}l4 5l8 -10" stroke="{MAROON}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>' if v else f'<path d="M{270+c*32} {125+r*32}h10" stroke="{RUST}" stroke-width="3.2" stroke-linecap="round"/>')
                    for r, row in enumerate(((1, 1, 1), (1, 0, 0), (0, 1, 0), (0, 0, 0))) for c, v in enumerate(row))
    scene("week-02", f'<circle cx="156" cy="162" r="100" fill="{CREAM}"/><circle cx="156" cy="162" r="100" stroke="{GOLD_L}" stroke-width="9"/>'
          + f(dot(122, 122, ORANGE)) + f(sq(182, 112, MAROON), "b") + f(tri(114, 190, GOLD), "c") + f(dot(172, 176, ROSE), "b") + f(sq(204, 190, PEACH)) + f(tri(160, 224, RUST), "c")
          + f'<rect x="246" y="82" width="124" height="186" rx="14" fill="{CREAM}"/><path d="M246 104V96Q246 82 260 82H356Q370 82 370 96V104Z" fill="url(#gFrame)"/>{cells}')

    # 2.1: a set with a subset ringed inside it
    scene("lesson-2-1", f'<circle cx="210" cy="152" r="114" fill="{CREAM}" stroke="{GOLD_L}" stroke-width="9"/><circle class="ringed" cx="184" cy="166" r="62" fill="#FBE3CE" stroke="{MAROON}" stroke-width="5" stroke-dasharray="11 9"/>'
          + f(dot(164, 142, ORANGE)) + f(sq(206, 150, MAROON), "b") + f(tri(180, 194, GOLD), "c") + f(dot(262, 92, ROSE), "c") + f(sq(278, 150, PEACH)) + f(tri(262, 206, RUST), "b") + f(dot(196, 76, GOLD_L), "b"),
          ".ringed{transform-origin:184px 166px;animation:sp 40s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}")

    # 2.2: two sets slide together and the overlap lights up
    scene("lesson-2-2", f"""<rect x="66" y="44" width="288" height="222" rx="18" fill="{CREAM}"/>
<g class="l"><circle cx="170" cy="155" r="72" fill="{ROSE}" fill-opacity=".34"/></g><g class="r"><circle cx="250" cy="155" r="72" fill="{ORANGE}" fill-opacity=".38"/></g>
<path class="lens" d="M210 95.100A72 72 0 0 1 210 214.900A72 72 0 0 1 210 95.100Z" fill="{GOLD}"/>
<g class="l"><circle cx="170" cy="155" r="72" stroke="{MAROON}" stroke-width="5"/></g><g class="r"><circle cx="250" cy="155" r="72" stroke="{RUST}" stroke-width="5"/></g>
<g class="l">{dot(132, 138, MAROON)}{sq(146, 184, MAROON)}</g><g class="r">{tri(284, 136, RUST)}{dot(280, 182, RUST)}</g><g class="lens">{sq(210, 155, CREAM)}</g>""",
          """.l{animation:sl 7s ease-in-out infinite}.r{animation:sr 7s ease-in-out infinite}.lens{animation:le 7s ease-in-out infinite}
@keyframes sl{0%,100%{transform:translateX(-24px)}35%,75%{transform:none}}@keyframes sr{0%,100%{transform:translateX(24px)}35%,75%{transform:none}}
@keyframes le{0%,34%,78%,100%{opacity:0}42%,72%{opacity:1}}""")

    # 2.3: two switches and a lamp that is on only when both are on (p AND q)
    def switch(y, cls):
        return f'<rect x="96" y="{y}" width="84" height="44" rx="22" fill="#E3CFB2"/><rect class="{cls}bg" x="96" y="{y}" width="84" height="44" rx="22" fill="{ORANGE}"/><circle class="{cls}" cx="158" cy="{y+22}" r="16" fill="#fff"/>'
    scene("lesson-2-3", f"""<rect x="70" y="72" width="136" height="196" rx="18" fill="{CREAM}"/>{switch(104, "p")}{switch(184, "q")}
<path d="M180 126H232V170M180 206H232V170H262" stroke="{PEACH}" stroke-width="6" stroke-linejoin="round"/>
<circle class="glow" cx="302" cy="130" r="82" fill="{GOLD_L}" fill-opacity=".3"/>
<path d="M302 74C268 74 248 98 250 126C252 152 276 160 278 186H326C328 160 352 152 354 126C356 98 336 74 302 74Z" fill="{PAPER}"/>
<path class="glow" d="M302 74C268 74 248 98 250 126C252 152 276 160 278 186H326C328 160 352 152 354 126C356 98 336 74 302 74Z" fill="{GOLD_L}"/>
<path d="M288 184V144L296 132L302 144L308 132L316 144V184" stroke="{RUST}" stroke-width="4" stroke-linejoin="round"/>
<path d="M278 192H326V204H278ZM282 208H322V220H282Z" fill="{RUST}"/><path d="M270 224H334L344 268H260Z" fill="{DEEP}"/>""",
          """.p,.pbg,.q,.qbg,.glow{animation-duration:8s;animation-iteration-count:infinite}
.p{animation-name:p}.pbg{animation-name:pb}.q{animation-name:q}.qbg{animation-name:qb}.glow{animation-name:gl}
@keyframes p{0%,46%{transform:none}50%,96%{transform:translateX(-40px)}100%{transform:none}}@keyframes pb{0%,46%{opacity:1}50%,96%{opacity:0}100%{opacity:1}}
@keyframes q{0%,21%{transform:none}25%,46%{transform:translateX(-40px)}50%,71%{transform:none}75%,96%{transform:translateX(-40px)}100%{transform:none}}
@keyframes qb{0%,21%{opacity:1}25%,46%{opacity:0}50%,71%{opacity:1}75%,96%{opacity:0}100%{opacity:1}}
@keyframes gl{0%,22%{opacity:1}25%,97%{opacity:0}100%{opacity:1}}""")

    # Week 3: a graph screen that draws a parabola and a line, with a sum and a root
    scene("week-03", f"""<rect x="92" y="70" width="236" height="172" rx="16" fill="url(#gFrame)"/><rect x="103" y="81" width="214" height="150" rx="8" fill="{CREAM}"/>
<path d="M131 81V231M159 81V231M187 81V231M215 81V231M243 81V231M271 81V231M299 81V231M103 109H317M103 137H317M103 165H317M103 193H317" stroke="#F3E3D0" stroke-width="1.5"/>
<path d="M131 88V224M110 204H310" stroke="{RUST}" stroke-opacity=".6" stroke-width="3" stroke-linecap="round"/>
<path class="g1" pathLength="1" d="M144 96C176 250 236 250 268 96" stroke="{MAROON}" stroke-width="5.5" stroke-linecap="round"/><path class="g2" pathLength="1" d="M112 220L306 112" stroke="{ORANGE}" stroke-width="5.5" stroke-linecap="round"/>
<path d="M188 242h44l8 26h-60Z" fill="{DEEP}"/>""" + chip(92, 74, 30, SIGMA, CREAM, MAROON) + chip(340, 92, 27, ROOT, GOLD_L, DEEP, "float b"),
          """.g1,.g2{stroke-dasharray:1;animation:g1 8s ease-in-out infinite}.g2{animation-name:g2}
@keyframes g1{0%{stroke-dashoffset:1}30%,92%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}@keyframes g2{0%,28%{stroke-dashoffset:1}52%,92%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}""")

    # 3.1: a balance scale that settles level, an unknown on one side and weights on the other
    pan = lambda x, load: (f'<g transform="translate({x} 104)"><g class="pan"><path d="M0 0L-40 78M0 0L40 78" stroke="{GOLD_L}" stroke-width="3"/>{load}'
                           f'<path d="M-52 78H52Q46 104 0 104T-52 78Z" fill="url(#gOrange)"/></g></g>')
    unknown = f'<rect x="-23" y="32" width="46" height="46" rx="8" fill="{ROSE}"/><path d="M-9 46L9 65M9 46L-9 65" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
    weights = "".join(f'<rect x="{a}" y="{b}" width="22" height="22" rx="5" fill="{c}"/>' for a, b, c in ((-36, 56, GOLD), (-11, 56, PEACH), (14, 56, GOLD), (-23, 32, PEACH), (2, 32, GOLD_L)))
    scene("lesson-3-1", f"""<path d="M202 92H218L224 246H196Z" fill="{CREAM}"/><path d="M150 268Q152 244 176 244H244Q268 244 270 268Z" fill="{CREAM}"/>
<g class="beam"><path d="M106 104Q160 84 210 92Q260 84 314 104" stroke="{CREAM}" stroke-width="11" stroke-linecap="round"/>{pan(106, unknown)}{pan(314, weights)}</g>
<circle cx="210" cy="90" r="17" fill="url(#gGold)"/><circle cx="210" cy="90" r="6" fill="{MAROON}"/>
<g stroke="{GOLD_L}" stroke-width="7" stroke-linecap="round"><path d="M196 44H224M196 58H224"/></g>""",
          """.beam{transform-origin:210px 92px;animation:be 9s ease-in-out infinite}.pan{animation:pa 9s ease-in-out infinite}
@keyframes be{0%,100%{transform:rotate(-9deg)}16%{transform:rotate(7deg)}30%{transform:rotate(-4deg)}42%{transform:rotate(2deg)}52%,84%{transform:none}}
@keyframes pa{0%,100%{transform:rotate(9deg)}16%{transform:rotate(-7deg)}30%{transform:rotate(4deg)}42%{transform:rotate(-2deg)}52%,84%{transform:none}}""")

    # 3.2: bars that double each step, gathered up by a large sigma
    bars = "".join(f'<rect class="bar" style="animation-delay:{i*.45:.2f}s;transform-origin:0 236px" x="{194+i*32}" y="{236-h}" width="24" height="{h}" rx="5" fill="{c}"/>'
                   for i, (h, c) in enumerate(((9, GOLD_L), (18, GOLD), (36, PEACH), (72, ORANGE), (144, ROSE))))
    scene("lesson-3-2", f"""<rect x="58" y="58" width="306" height="208" rx="18" fill="{CREAM}"/><path d="M182 236H354" stroke="{RUST}" stroke-opacity=".6" stroke-width="3" stroke-linecap="round"/>{bars}
<path class="sig" d="M158 124V104H88L132 160L88 216H158V196" stroke="{MAROON}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>""" + chip(206, 116, 21, "M-13 -9L-1 9M-1 -9L-13 9M6 -17H15L6 -5H15", GOLD_L, DEEP, "float b"),
          """.bar{animation:ba 7s ease-in-out infinite backwards}@keyframes ba{0%{transform:scaleY(0)}10%,88%{transform:scaleY(1)}100%{transform:scaleY(0)}}
.sig{transform-origin:122px 160px;animation:si 3.5s ease-in-out infinite alternate}@keyframes si{from{transform:scale(.96)}to{transform:scale(1.04)}}""")

    # 3.3: a function machine: a circle rolls in, a square comes out
    scene("lesson-3-3", f"""<path d="M34 218H386" stroke="{DEEP}" stroke-width="16" stroke-linecap="round"/><g fill="{PEACH}">{"".join(f'<circle cx="{x}" cy="218" r="4"/>' for x in range(46, 386, 41))}</g>
<path d="M70 226V266M350 226V266" stroke="{DEEP}" stroke-width="10" stroke-linecap="round"/>
<g class="in"><circle cx="78" cy="190" r="19" fill="{GOLD_L}"/><path d="M71 183L85 197M85 183L71 197" stroke="{DEEP}" stroke-width="4" stroke-linecap="round"/></g>
<g class="out"><rect x="324" y="172" width="37" height="37" rx="7" fill="{ORANGE}"/><path d="M334 182L342.500 192L351 182M342.500 192V201" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>
<rect x="134" y="82" width="152" height="136" rx="18" fill="url(#gFrame)"/><path d="M122 160H146V218H122ZM274 160H298V218H274Z" fill="{RUST}"/><rect x="152" y="100" width="116" height="84" rx="9" fill="{CREAM}"/>
<path d="M168 108V176M160 168H260" stroke="{RUST}" stroke-opacity=".5" stroke-width="2.5"/><path class="fn" pathLength="1" d="M170 164C214 162 236 146 246 110" stroke="{MAROON}" stroke-width="5" stroke-linecap="round"/>
<path d="M210 82V58" stroke="{GOLD_L}" stroke-width="6"/><circle class="lamp" cx="210" cy="50" r="10" fill="{GOLD_L}"/>""",
          """.in,.out,.fn,.lamp{animation:6s ease-in-out infinite}.fn{stroke-dasharray:1}
.in{animation-name:in}@keyframes in{0%{transform:translateX(-40px);opacity:0}8%{opacity:1}32%{transform:translateX(66px);opacity:1}33%,100%{transform:translateX(66px);opacity:0}}
.out{animation-name:ou}@keyframes ou{0%,58%{transform:translateX(-66px);opacity:0}59%{transform:translateX(-66px);opacity:1}86%{transform:none;opacity:1}96%,100%{transform:translateX(24px);opacity:0}}
.fn{animation-name:fn}@keyframes fn{0%,32%{stroke-dashoffset:1}58%,96%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}
.lamp{animation-name:la}@keyframes la{0%,30%,62%,100%{fill-opacity:.4}36%,56%{fill-opacity:1}}""")

    # Week 4: a grid screen where two arrows add up, with a matrix and a sigma beside it
    head = lambda x, y, r, c, k="": f'<path class="{k}" transform="translate({x} {y}) rotate({r})" d="M4 0L-15 -9V9Z" fill="{c}"/>'
    scene("week-04", f"""<rect x="92" y="70" width="236" height="172" rx="16" fill="url(#gFrame)"/><rect x="103" y="81" width="214" height="150" rx="8" fill="{CREAM}"/>
<path d="M131 81V231M159 81V231M187 81V231M215 81V231M243 81V231M271 81V231M299 81V231M103 119H317M103 147H317M103 175H317M103 203H317" stroke="#F3E3D0" stroke-width="1.5"/>
<path d="M131 88V224M110 203H310" stroke="{RUST}" stroke-opacity=".6" stroke-width="3" stroke-linecap="round"/>
<g class="a1"><path d="M131 203L235 178" stroke="{MAROON}" stroke-width="6" stroke-linecap="round"/>{head(243, 175, -14, MAROON)}</g>
<g class="a2"><path d="M243 175L267 127" stroke="{ORANGE}" stroke-width="6" stroke-linecap="round"/>{head(271, 119, -63, ORANGE)}</g>
<g class="a3"><path d="M131 203L262 125" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>{head(271, 119, -31, GOLD)}</g>
<path d="M188 242h44l8 26h-60Z" fill="{DEEP}"/>"""
          + chip(92, 74, 30, "M-10 -16H-17V16H-10M10 -16H17V16H10M-5 -6V-5.900M5 -6V-5.900M-5 6V6.100M5 6V6.100", CREAM, MAROON) + chip(340, 92, 27, "M-14 14L12 -12M-2 -13H13V2", GOLD_L, DEEP, "float b"),
          """.a1,.a2,.a3{animation:8s ease-in-out infinite}.a1{animation-name:a1}.a2{animation-name:a2}.a3{animation-name:a3}
@keyframes a1{0%{opacity:0}8%,94%{opacity:1}100%{opacity:0}}@keyframes a2{0%,18%{opacity:0;transform:translate(-112px,28px)}28%{opacity:1;transform:translate(-112px,28px)}44%,94%{opacity:1;transform:none}100%{opacity:0;transform:none}}
@keyframes a3{0%,50%{opacity:0}60%,94%{opacity:1}100%{opacity:0}}""")

    # 4.1: a map where an arrow stretches from a pin to a flag, over its two components
    scene("lesson-4-1", f"""<rect x="70" y="52" width="280" height="214" rx="18" fill="{CREAM}"/>
<path d="M110 52V266M150 52V266M190 52V266M230 52V266M270 52V266M310 52V266M70 92H350M70 132H350M70 172H350M70 212H350" stroke="#F3E3D0" stroke-width="2"/>
<path class="cx" pathLength="1" d="M110 222H290" stroke="{ORANGE}" stroke-width="8" stroke-linecap="round"/><path class="cy" pathLength="1" d="M290 222V112" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"/>
<path class="hyp" pathLength="1" d="M110 222L278 119" stroke="{MAROON}" stroke-width="8" stroke-linecap="round"/><g class="tip"><path transform="translate(290 112) rotate(-31.400)" d="M4 0L-20 -12V12Z" fill="{MAROON}"/></g>
<circle cx="110" cy="222" r="13" fill="{ROSE}"/><circle cx="110" cy="222" r="5" fill="#fff"/>
<path d="M290 112V62" stroke="{DEEP}" stroke-width="6" stroke-linecap="round"/><path class="flag" d="M293 64L334 78L293 92Z" fill="url(#gOrange)"/>""",
          """.cx,.cy,.hyp{stroke-dasharray:1;animation:8s ease-in-out infinite}.cx{animation-name:cx}.cy{animation-name:cy}.hyp{animation-name:hy}.tip{animation:tp 8s infinite}
@keyframes cx{0%{stroke-dashoffset:1}18%,94%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}@keyframes cy{0%,18%{stroke-dashoffset:1;opacity:0}19%{opacity:1}34%,94%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
@keyframes hy{0%,38%{stroke-dashoffset:1;opacity:0}39%{opacity:1}58%,94%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}@keyframes tp{0%,55%{opacity:0}59%,94%{opacity:1}100%{opacity:0}}
.flag{transform-origin:293px 78px;animation:fl 1.6s ease-in-out infinite alternate}@keyframes fl{from{transform:skewY(-5deg)}to{transform:skewY(5deg)}}""")

    # 4.2: a protractor; one arrow swings, and the wedge between the two arrows opens and closes with it
    marks = "".join(f'<path transform="rotate({-a} 210 222)" d="M336 222H{318 if a % 90 else 308}" stroke="{RUST}" stroke-width="{3 if a % 90 else 5}" stroke-linecap="round"/>' for a in range(0, 181, 15))
    arrow = lambda c: f'<path d="M210 222H288" stroke="{c}" stroke-width="9" stroke-linecap="round"/><path d="M304 222L282 209V235Z" fill="{c}"/>'
    scene("lesson-4-2", f"""<path d="M64 222A146 146 0 0 1 356 222V240Q356 250 346 250H74Q64 250 64 240Z" fill="{CREAM}"/>{marks}
<clipPath id="half"><path d="M60 60H360V222H60Z"/></clipPath><g clip-path="url(#half)"><path class="swing" d="M210 222H262A52 52 0 0 1 158 222Z" fill="{GOLD_L}"/></g>
{arrow(MAROON)}<g class="swing">{arrow(ORANGE)}</g><circle cx="210" cy="222" r="11" fill="{DEEP}"/>""",
          """.swing{transform-origin:210px 222px;transform:rotate(-60deg);animation:sw 9s ease-in-out infinite}
@keyframes sw{0%,100%{transform:rotate(-30deg)}30%,42%{transform:rotate(-90deg)}65%,78%{transform:rotate(-140deg)}}""")

    # 4.3: two grids of numbers slide together and add up, entry by entry
    tiles = lambda x, vals, fill, ink: "".join(f'<rect x="{x + c*34}" y="{124 + r*34}" width="30" height="30" rx="6" fill="{fill}"/><g fill="{ink}">'
                                              + "".join(f'<circle cx="{x + 15 + c*34 + dx}" cy="{139 + r*34 + dy}" r="3.2"/>' for dx, dy in PIPS[vals[r][c]]) + "</g>" for r in range(2) for c in range(2))
    brackets = lambda x: f'<path d="M{x-2} 114H{x-10}V202H{x-2}M{x+66} 114H{x+74}V202H{x+66}" stroke="{MAROON}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    scene("lesson-4-3", f"""<rect x="40" y="76" width="340" height="164" rx="18" fill="{CREAM}"/>
<g>{brackets(64)}{tiles(64, ((1, 2), (3, 1)), GOLD_L, DEEP)}</g><path d="M155 148V168M145 158H165" stroke="{RUST}" stroke-width="6" stroke-linecap="round"/>
<g>{brackets(182)}{tiles(182, ((2, 1), (1, 3)), PEACH, DEEP)}</g><path d="M263 152H281M263 164H281" stroke="{RUST}" stroke-width="6" stroke-linecap="round"/>
<g class="sumd">{brackets(298)}{tiles(298, ((3, 3), (4, 4)), ROSE, "#fff")}</g>
<path d="M176 240h68l10 28h-88Z" fill="{DEEP}"/>""",
          """.sumd{transform-origin:329px 158px;animation:su 6s ease-in-out infinite}@keyframes su{0%,16%{opacity:0;transform:scale(.7)}32%,92%{opacity:1;transform:none}100%{opacity:0;transform:none}}""")

    # 4.4: a matrix sends a square through to a slanted shape
    dots = "".join(f'<circle class="en" style="animation-delay:{i*.3:.1f}s" cx="{x}" cy="{y}" r="9" fill="{c}"/>' for i, (x, y, c) in enumerate(((110, 128, MAROON), (150, 128, ORANGE), (110, 178, GOLD), (150, 178, ROSE))))
    scene("lesson-4-4", f"""<rect x="58" y="72" width="306" height="194" rx="18" fill="{CREAM}"/>
<path d="M92 98H78V208H92M168 98H182V208H168" stroke="{MAROON}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>{dots}
<path d="M212 92V246M240 92V246M268 92V246M296 92V246M324 92V246M200 120H350M200 148H350M200 176H350M200 204H350" stroke="#F3E3D0" stroke-width="2"/><path d="M212 90V246M200 232H352" stroke="{RUST}" stroke-opacity=".6" stroke-width="3" stroke-linecap="round"/>
<rect x="212" y="176" width="56" height="56" stroke="{MAROON}" stroke-width="3" stroke-dasharray="6 6"/>
<g class="shear"><rect x="212" y="176" width="56" height="56" fill="{ORANGE}" fill-opacity=".45" stroke="{RUST}" stroke-width="4" stroke-linejoin="round"/></g>
<path d="M120 236H150M142 228L151 236L142 244" stroke="{ORANGE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>""",
          """.shear{transform-origin:212px 232px;transform:matrix(1.5,0,-.5,1.5,0,0);animation:sh 7s ease-in-out infinite}
@keyframes sh{0%,14%,100%{transform:matrix(1,0,0,1,0,0)}42%,82%{transform:matrix(1.5,0,-.5,1.5,0,0)}}
.en{animation:en 3.5s ease-in-out infinite alternate}@keyframes en{from{fill-opacity:.55}to{fill-opacity:1}}""")

    # Week 5: a grid screen where two lines cross at one point, with a lambda and an undo arrow beside it
    LAMBDA = "M-11 -16Q-4 -17 -1 -9L10 16M2 -2L-11 16"
    UNDO = "M-14 -6H4A10 10 0 0 1 4 14H-8M-6 -14L-14 -6L-6 2"
    scene("week-05", f"""<rect x="92" y="70" width="236" height="172" rx="16" fill="url(#gFrame)"/><rect x="103" y="81" width="214" height="150" rx="8" fill="{CREAM}"/>
<path d="M131 81V231M159 81V231M187 81V231M215 81V231M243 81V231M271 81V231M299 81V231M103 119H317M103 147H317M103 175H317M103 203H317" stroke="#F3E3D0" stroke-width="1.5"/>
<path d="M131 88V224M110 203H310" stroke="{RUST}" stroke-opacity=".6" stroke-width="3" stroke-linecap="round"/>
<path class="l1" pathLength="1" d="M117 105L229 217" stroke="{MAROON}" stroke-width="6" stroke-linecap="round" transform="translate(28 -14)"/><path class="l2" pathLength="1" d="M117 217L299 105" stroke="{ORANGE}" stroke-width="6" stroke-linecap="round"/>
<circle class="ping" cx="208.500" cy="160.500" r="20" stroke="{GOLD}" stroke-width="4"/><circle class="hit" cx="208.500" cy="160.500" r="10" fill="{GOLD}" stroke="{DEEP}" stroke-width="3"/>
<path d="M188 242h44l8 26h-60Z" fill="{DEEP}"/>""" + chip(92, 74, 30, LAMBDA, CREAM, MAROON) + chip(340, 92, 27, UNDO, GOLD_L, DEEP, "float b"),
          """.l1,.l2{stroke-dasharray:1;animation:l1 8s ease-in-out infinite}.l2{animation-name:l2}.hit,.ping{transform-origin:208.500px 160.500px;animation:hi 8s ease-in-out infinite}.ping{animation-name:pi;stroke-opacity:.6}
@keyframes l1{0%{stroke-dashoffset:1}22%,92%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}@keyframes l2{0%,18%{stroke-dashoffset:1}40%,92%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}
@keyframes hi{0%,40%{transform:scale(0)}48%{transform:scale(1.3)}54%,92%{transform:none}100%{transform:scale(0)}}@keyframes pi{0%,46%{transform:scale(.4);opacity:0}50%{opacity:1}68%,100%{transform:scale(1.8);opacity:0}}""")

    # 5.1: two lighthouses, one beam each; the beams cross on the buoy they are both looking for
    tower = lambda x, c: (f'<path d="M{x-15} 246L{x-10} 150H{x+10}L{x+15} 246Z" fill="{CREAM}"/><path d="M{x-13.500} 218L{x-12} 190H{x+12}L{x+13.500} 218Z" fill="{c}"/>'
                          f'<rect x="{x-12}" y="128" width="24" height="22" rx="4" fill="{GOLD_L}"/><path d="M{x-16} 128Q{x} 104 {x+16} 128Z" fill="{c}"/>')
    scene("lesson-5-1", f"""<g class="bm"><path d="M70 139L330 24V72Z" fill="{GOLD_L}" fill-opacity=".45"/></g><g class="bn"><path d="M350 139L90 24V72Z" fill="{PEACH}" fill-opacity=".5"/></g>
<path d="M36 246H384V258Q384 268 374 268H46Q36 268 36 258Z" fill="{DEEP}"/>{tower(70, ROSE)}{tower(350, ORANGE)}
<path class="m1" pathLength="1" d="M70 139L332 48" stroke="{GOLD_L}" stroke-width="5" stroke-linecap="round"/><path class="m2" pathLength="1" d="M350 139L88 48" stroke="{PEACH}" stroke-width="5" stroke-linecap="round"/>
<circle class="ring" cx="210" cy="90.400" r="26" stroke="#fff" stroke-width="4"/><circle cx="210" cy="90.400" r="17" fill="{CREAM}"/><path d="M202 82.400L218 98.400M218 82.400L202 98.400" stroke="{MAROON}" stroke-width="5" stroke-linecap="round"/>
<path d="M112 238Q126 228 140 238T168 238T196 238T224 238T252 238T280 238T308 238" stroke="{GOLD_L}" stroke-opacity=".6" stroke-width="4" stroke-linecap="round"/>""",
          """.bm{transform-origin:70px 139px;animation:bm 8s ease-in-out infinite}.bn{transform-origin:350px 139px;animation:bn 8s ease-in-out infinite}
@keyframes bm{0%,100%{transform:rotate(-14deg)}40%,80%{transform:rotate(3deg)}}@keyframes bn{0%,100%{transform:rotate(14deg)}40%,80%{transform:rotate(-3deg)}}
.m1,.m2{animation:mm 8s ease-in-out infinite}@keyframes mm{0%,38%{opacity:0}48%,80%{opacity:1}90%,100%{opacity:0}}
.ring{transform-origin:210px 90.400px;animation:ri 2s ease-out infinite}@keyframes ri{from{transform:scale(.7);opacity:1}to{transform:scale(1.5);opacity:0}}""", leaves=False)

    # 5.2: a square is stretched into a slanted shape, then flattened to a line, while a gauge shows the area
    scene("lesson-5-2", f"""<rect x="58" y="56" width="306" height="210" rx="18" fill="{CREAM}"/>
<path d="M90 76V248M124 76V248M158 76V248M192 76V248M226 76V248M260 76V248M74 100H276M74 134H276M74 168H276M74 202H276" stroke="#F3E3D0" stroke-width="2"/><path d="M90 74V248M74 236H276" stroke="{RUST}" stroke-opacity=".6" stroke-width="3" stroke-linecap="round"/>
<rect x="90" y="185" width="51" height="51" stroke="{MAROON}" stroke-width="3" stroke-dasharray="6 6"/>
<g class="par"><rect x="90" y="185" width="51" height="51" fill="{ORANGE}" fill-opacity=".45" stroke="{RUST}" stroke-width="2.500" stroke-linejoin="round"/></g>
<path class="flat" d="M90 236L274 190" stroke="{RUST}" stroke-width="7" stroke-linecap="round" opacity="0"/><rect x="306" y="84" width="28" height="152" rx="14" fill="#F3E3D0"/><clipPath id="tube"><rect x="306" y="84" width="28" height="152" rx="14"/></clipPath><g clip-path="url(#tube)"><rect class="lvl" x="306" y="84" width="28" height="152" fill="url(#gRose)"/></g>
<path d="M342 122H350M342 160H350M342 198H350" stroke="{RUST}" stroke-width="3" stroke-linecap="round"/>""",
          """.par{transform-origin:90px 236px;transform:matrix(2.4,-.6,-.8,2,0,0);animation:pr 9s ease-in-out infinite}.lvl{transform-origin:320px 236px;transform:scaleY(.95);animation:lv 9s ease-in-out infinite}
@keyframes pr{0%,8%,100%{transform:matrix(1,0,0,1,0,0)}30%,48%{transform:matrix(2.4,-.6,-.8,2,0,0)}66%,80%{transform:matrix(2.4,-.6,-1.2,.3,0,0)}}
.flat{animation:ft 9s ease-in-out infinite}@keyframes ft{0%,62%,84%,100%{opacity:0}66%,80%{opacity:1}}
@keyframes lv{0%,8%,100%{transform:scaleY(.18)}30%,48%{transform:scaleY(.95)}66%,80%{transform:scaleY(0)}}""")

    # 5.3: a tile takes a quarter turn, and the undo arrow turns it back
    scene("lesson-5-3", f"""<circle cx="210" cy="156" r="110" fill="{CREAM}"/><circle cx="210" cy="156" r="110" stroke="{GOLD_L}" stroke-width="9"/>
<path d="M210 58V254M112 156H308" stroke="#F3E3D0" stroke-width="3"/>
<g class="there"><path d="M264 92A84 84 0 0 0 156 92" stroke="{ORANGE}" stroke-width="8" stroke-linecap="round"/><path d="M146 101L152 78L170 94Z" fill="{ORANGE}" stroke="{ORANGE}" stroke-width="3" stroke-linejoin="round"/></g>
<g class="back"><path d="M156 220A84 84 0 0 0 264 220" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"/><path d="M274 211L268 234L250 218Z" fill="{GOLD}" stroke="{GOLD}" stroke-width="3" stroke-linejoin="round"/></g>
<g class="tile"><rect x="172" y="118" width="76" height="76" rx="14" fill="url(#gRose)"/><path d="M198 178V136H224M198 157H218" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></g>""",
          """.tile{transform-origin:210px 156px;animation:ti 8s ease-in-out infinite}@keyframes ti{0%,12%,88%,100%{transform:none}36%,62%{transform:rotate(-90deg)}}
.there,.back{animation:th 8s ease-in-out infinite}.back{animation-name:bk}@keyframes th{0%,4%{opacity:.25}14%,36%{opacity:1}48%,100%{opacity:.25}}@keyframes bk{0%,52%{opacity:.25}62%,86%{opacity:1}96%,100%{opacity:.25}}""")

    # 5.4: most arrows get turned; one keeps to its own line and only grows
    spoke = lambda a, c, k: (f'<g transform="rotate({a} 210 160)"><g class="{k}"><path d="M210 160H262" stroke="{c}" stroke-width="7" stroke-linecap="round"/><path d="M280 160L258 149V171Z" fill="{c}"/></g></g>')
    scene("lesson-5-4", f"""<circle cx="210" cy="160" r="112" fill="{CREAM}"/><circle cx="210" cy="160" r="112" stroke="url(#gFrame)" stroke-width="9"/><circle cx="210" cy="160" r="70" stroke="#EBD6BE" stroke-width="2.500" stroke-dasharray="5 7"/>
<path d="M136 234L284 86" stroke="{GOLD}" stroke-width="3" stroke-dasharray="7 7" stroke-linecap="round"/>
{spoke(0, PEACH, "tu")}{spoke(-90, PEACH, "tv")}{spoke(180, PEACH, "tu")}{spoke(90, PEACH, "tv")}{spoke(-45, MAROON, "own")}
<circle cx="210" cy="160" r="11" fill="{DEEP}"/>""" + chip(330, 74, 29, LAMBDA, GOLD_L, DEEP, "float b"),
          """.tu,.tv,.own{transform-origin:210px 160px;animation:tu 6s ease-in-out infinite}.tv{animation-name:tv}.own{transform:scale(1.3);animation-name:ow}
@keyframes tu{0%,12%,100%{transform:none}45%,75%{transform:rotate(-27deg)}}@keyframes tv{0%,12%,100%{transform:none}45%,75%{transform:rotate(27deg)}}@keyframes ow{0%,12%,100%{transform:scale(.7)}45%,75%{transform:scale(1.3)}}""")

    # Week 6: a screen with a curve; a tangent line rolls along it, with a limit arrow and a slope triangle beside it
    LIMIT = "M-15 -14V14M15 -14V14M-10 0H8M2 -6L9 0L2 6"
    SLOPE = "M-14 13H14V-13ZM14 13"
    scene("week-06", f"""<rect x="92" y="70" width="236" height="172" rx="16" fill="url(#gFrame)"/><rect x="103" y="81" width="214" height="150" rx="8" fill="{CREAM}"/>
<path d="M131 81V231M159 81V231M187 81V231M215 81V231M243 81V231M271 81V231M299 81V231M103 119H317M103 147H317M103 175H317M103 203H317" stroke="#F3E3D0" stroke-width="1.5"/>
<path d="M131 88V224M110 217H310" stroke="{RUST}" stroke-opacity=".6" stroke-width="3" stroke-linecap="round"/>
<path d="M124 106Q208 306 292 106" stroke="{MAROON}" stroke-width="6" stroke-linecap="round"/>
<g class="go"><g class="tl"><path d="M-46 0H46" stroke="{ORANGE}" stroke-width="5.500" stroke-linecap="round"/></g><circle r="10" fill="{GOLD}" stroke="{DEEP}" stroke-width="3"/></g>
<path d="M188 242h44l8 26h-60Z" fill="{DEEP}"/>""" + chip(92, 74, 30, LIMIT, CREAM, MAROON) + chip(340, 92, 27, SLOPE, GOLD_L, DEEP, "float b"),
          CURVE_CSS)

    # 6.1: two walkers step toward the same gap in a bridge, from both sides, and never quite reach it
    post = lambda x: f'<path d="M{x} 186V262" stroke="{DEEP}" stroke-width="12"/>'
    scene("lesson-6-1", f"""<path d="M34 262H386" stroke="{GOLD_L}" stroke-opacity=".55" stroke-width="5" stroke-linecap="round" stroke-dasharray="26 14"/>
{post(66)}{post(140)}{post(280)}{post(354)}
<rect x="36" y="170" width="150" height="20" rx="6" fill="url(#gFrame)"/><rect x="234" y="170" width="150" height="20" rx="6" fill="url(#gFrame)"/>
<circle class="gap" cx="210" cy="180" r="19" fill="{CREAM}" fill-opacity=".2" stroke="{CREAM}" stroke-width="5" stroke-dasharray="9 7"/>
<path d="M210 146V96" stroke="{GOLD_L}" stroke-width="5" stroke-linecap="round"/><path d="M210 96H254L243 110L254 124H210Z" fill="{ROSE}"/>
<g class="wl"><circle cx="58" cy="146" r="23" fill="{ORANGE}"/><path d="M48 146H66M60 139L68 146L60 153" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>
<g class="wr"><circle cx="362" cy="146" r="23" fill="{GOLD}"/><path d="M372 146H354M360 139L352 146L360 153" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>""",
          """.wl{transform:translateX(104px);animation:wl 8s ease-out infinite}.wr{transform:translateX(-104px);animation:wr 8s ease-out infinite}
@keyframes wl{0%,6%{transform:none}22%,28%{transform:translateX(52px)}42%,48%{transform:translateX(78px)}60%,66%{transform:translateX(92px)}76%,92%{transform:translateX(104px)}100%{transform:none}}
@keyframes wr{0%,6%{transform:none}22%,28%{transform:translateX(-52px)}42%,48%{transform:translateX(-78px)}60%,66%{transform:translateX(-92px)}76%,92%{transform:translateX(-104px)}100%{transform:none}}
.gap{transform-origin:210px 180px;animation:gp 2s ease-in-out infinite alternate}@keyframes gp{from{transform:scale(.94)}to{transform:scale(1.08)}}""", leaves=False)

    # 6.2: a speedometer shows the speed of a ball rolling down a hill
    ticks = "".join(f'<path transform="rotate({a} 296 106)" d="M296 40V52" stroke="{RUST}" stroke-width="4" stroke-linecap="round"/>' for a in range(-120, 121, 40))
    scene("lesson-6-2", f"""<path d="M34 262V128Q92 130 136 184T300 246H386V262Z" fill="url(#gGold)"/><path d="M34 128Q92 130 136 184T300 246H386" stroke="{CREAM}" stroke-width="6" stroke-linecap="round"/>
<g class="roll"><circle r="19" fill="{ROSE}"/><path class="spin" d="M-11 0H11M0 -11V11" stroke="#fff" stroke-width="4" stroke-linecap="round"/></g>
<circle cx="296" cy="106" r="82" fill="{CREAM}"/><circle cx="296" cy="106" r="82" stroke="url(#gFrame)" stroke-width="10"/>{ticks}
<path class="hand" d="M296 106V80" stroke="{MAROON}" stroke-width="8" stroke-linecap="round"/><circle cx="296" cy="106" r="11" fill="{DEEP}"/>""",
          """.roll{transform:translate(143px,162px);animation:rl 7s ease-in infinite}@keyframes rl{0%,10%{transform:translate(50px,109px)}24%{transform:translate(92px,121px)}40%{transform:translate(143px,162px)}54%{transform:translate(205px,207px)}66%,88%{transform:translate(262px,224px)}100%{transform:translate(262px,224px)}}
.spin{animation:sp 7s ease-in infinite}@keyframes sp{0%,10%{transform:rotate(0)}66%,100%{transform:rotate(720deg)}}
.hand{transform-origin:296px 106px;transform:rotate(60deg);animation:hd 7s ease-in-out infinite}@keyframes hd{0%,10%,100%{transform:rotate(-120deg)}40%{transform:rotate(60deg)}54%{transform:rotate(95deg)}66%{transform:rotate(20deg)}80%,92%{transform:rotate(-120deg)}}""", leaves=False)

    # 6.3: a machine takes in a power of x and gives back its derivative
    card = lambda x, y, w, inner, c: f'<g transform="translate({x} {y})"><rect width="{w}" height="58" rx="11" fill="{CREAM}" stroke="{c}" stroke-width="4"/>{inner}</g>'
    XX = "M0 0L18 20M18 0L0 20"
    THREE, TWO = "M0 0H10L4 6Q11 6 11 11T0 14", "M0 3Q1 -1 6 0Q11 1 9 6L0 14H11"
    ink = lambda d, x, y, s=1, c=MAROON: f'<path transform="translate({x} {y}) scale({s})" d="{d}" stroke="{c}" stroke-width="{4.5/s**.5:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    cog = lambda x, y, r, c, k: (f'<g transform="translate({x} {y})"><g class="{k}">' + "".join(f'<rect x="-6" y="{-r-8}" width="12" height="16" rx="3" fill="{c}" transform="rotate({a})"/>' for a in range(0, 360, 45))
                                 + f'<circle r="{r}" fill="{c}"/><circle r="{r*.42:.0f}" fill="{CREAM}"/></g></g>')
    scene("lesson-6-3", f"""<path d="M24 236H396V252H24Z" fill="{DEEP}"/><g fill="{GOLD_L}"><circle cx="48" cy="244" r="5"/><circle cx="102" cy="244" r="5"/><circle cx="318" cy="244" r="5"/><circle cx="372" cy="244" r="5"/></g>
<g class="in">{card(34, 174, 70, ink(XX, 15, 25) + ink(THREE, 42, 10), ORANGE)}</g><g class="out">{card(300, 174, 88, ink(THREE, 12, 22, 1.5) + ink(XX, 36, 25) + ink(TWO, 62, 10), GOLD)}</g>
<rect x="128" y="92" width="164" height="146" rx="20" fill="url(#gFrame)"/><rect x="144" y="108" width="132" height="92" rx="12" fill="{CREAM}"/>
{cog(186, 160, 23, ROSE, "cw")}{cog(236, 141, 17, RUST, "ccw")}
<path d="M176 92V70M244 92V76" stroke="{DEEP}" stroke-width="10" stroke-linecap="round"/><circle class="lamp" cx="176" cy="62" r="13" fill="{GOLD_L}"/><circle cx="244" cy="68" r="10" fill="{ORANGE}"/>
<path d="M160 218H260" stroke="{DEEP}" stroke-opacity=".5" stroke-width="7" stroke-linecap="round"/>""",
          """.cw{animation:cw 6s linear infinite}.ccw{animation:cw 4.500s linear infinite reverse}@keyframes cw{to{transform:rotate(360deg)}}
.lamp{animation:lp 6s ease-in-out infinite}@keyframes lp{0%,30%,70%,100%{fill-opacity:.35}40%,60%{fill-opacity:1}}
.in{animation:in 6s ease-in-out infinite}@keyframes in{0%{transform:translateX(-40px);opacity:0}10%,20%{transform:none;opacity:1}38%{transform:translateX(100px);opacity:1}39%,100%{transform:translateX(100px);opacity:0}}
.out{animation:ot 6s ease-in-out infinite}@keyframes ot{0%,54%{transform:translateX(-100px);opacity:0}55%{transform:translateX(-100px);opacity:1}72%,92%{transform:none;opacity:1}100%{transform:translateX(30px);opacity:0}}""", leaves=False)

    # 6.4: three gears in a row; each one drives the next, so the turning rates multiply
    def gear(x, y, r, n, c, k, mark):
        teeth = "".join(f'<rect x="-8" y="{-r-11}" width="16" height="20" rx="4" fill="{c}" transform="rotate({360/n*i:.1f})"/>' for i in range(n))
        return (f'<g transform="translate({x} {y})"><g class="{k}">{teeth}<circle r="{r}" fill="{c}"/><circle r="{r-12}" fill="{CREAM}"/><path d="M0 0V{-r+18}" stroke="{c}" stroke-width="7" stroke-linecap="round"/></g>'
                f'<circle r="{mark}" fill="{DEEP}"/></g>')
    scene("lesson-6-4", f"""<path d="M60 262H372" stroke="{DEEP}" stroke-width="12" stroke-linecap="round"/><path d="M122 164V262M242 120V262M328 176V262" stroke="{DEEP}" stroke-width="13"/>
{gear(122, 164, 66, 16, ROSE, "g1", 13)}{gear(242, 120, 42, 10, GOLD, "g2", 10)}{gear(328, 176, 42, 10, ORANGE, "g3", 10)}""",
          """.g1{animation:gr 16s linear infinite}.g2{animation:gr 10s linear infinite reverse}.g3{animation:gr 10s linear infinite}@keyframes gr{to{transform:rotate(360deg)}}""", leaves=False)

    # Week 7: a contour map of two hills; a compass-like arrow turns toward the top, with a peak and a gradient sign beside it
    NABLA = "M-15 -13H15L0 15Z"
    PEAK = "M-17 13L-5 -9L3 4L8 -3L17 13ZM-5 -9V-18L4 -15L-5 -12"
    rings = lambda x, y, q: "".join(f'<path d="M{x-a} {y}C{x-a} {y-b*1.25:.0f} {x+a*.7:.0f} {y-b*1.35:.0f} {x+a} {y-b*.1:.0f}C{x+a*1.1:.0f} {y+b*1.1:.0f} {x-a*.8:.0f} {y+b*1.3:.0f} {x-a} {y}Z" fill="{c}" stroke="{RUST}" stroke-opacity=".7" stroke-width="2.5"/>' for a, b, c in q)
    scene("week-07", f"""<path d="M70 96L160 74L260 96L350 74V232L260 254L160 232L70 254Z" fill="{CREAM}"/><path d="M160 74V232L70 254V96ZM260 96L350 74V232L260 254Z" fill="{PAPER}"/>
{rings(166, 164, ((74, 50, "#F9DDBF"), (52, 35, "#F3BE8E"), (31, 21, "#E99557"), (12, 8, ROSE)))}{rings(292, 150, ((40, 34, "#F9DDBF"), (22, 19, "#F3BE8E")))}
<path d="M160 74V232M260 96V254" stroke="{RUST}" stroke-opacity=".25" stroke-width="2"/>
<path class="walk" pathLength="1" d="M254 226Q232 214 214 196T168 164" stroke="{MAROON}" stroke-width="5" stroke-linecap="round"/>
<path d="M168 164V126" stroke="{DEEP}" stroke-width="4.5" stroke-linecap="round"/><path class="flag" d="M168 126L194 135L168 144Z" fill="{MAROON}"/>
<circle cx="254" cy="226" r="9" fill="{GOLD}" stroke="{DEEP}" stroke-width="3"/>""" + chip(84, 74, 30, NABLA, CREAM, MAROON) + chip(346, 78, 27, PEAK, GOLD_L, DEEP, "float b"),
          """.walk{stroke-dasharray:1;animation:wk 6s ease-in-out infinite}@keyframes wk{0%{stroke-dashoffset:1}55%,100%{stroke-dashoffset:0}}
.flag{transform-origin:168px 135px;animation:fl 2.4s ease-in-out infinite alternate}@keyframes fl{from{transform:scaleX(.82) skewY(-4deg)}to{transform:scaleX(1.06) skewY(5deg)}}""")

    # 7.1: a mixing desk with three sliders; one moves while a padlock holds the others, and the needle answers
    lock = lambda x: f'<path d="M{x-7} 226v-7a7 7 0 0 1 14 0v7" stroke="{DEEP}" stroke-width="4"/><rect x="{x-11}" y="225" width="22" height="17" rx="4" fill="{DEEP}"/>'
    slot = lambda x: f'<path d="M{x} 128V204" stroke="{RUST}" stroke-opacity=".45" stroke-width="8" stroke-linecap="round"/>'
    knob = lambda x, y, c, k="": f'<g class="{k}"><rect x="{x-19}" y="{y-10}" width="38" height="20" rx="8" fill="{c}"/><path d="M{x-10} {y}H{x+10}" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/></g>'
    dial = "".join(f'<path transform="rotate({a} 304 178)" d="M304 124V134" stroke="{RUST}" stroke-width="4" stroke-linecap="round"/>' for a in range(-75, 76, 25))
    scene("lesson-7-1", f"""<rect x="40" y="86" width="340" height="180" rx="20" fill="url(#gFrame)"/><rect x="56" y="102" width="164" height="148" rx="12" fill="{CREAM}"/><rect x="234" y="102" width="130" height="148" rx="12" fill="{CREAM}"/>
{slot(88)}{slot(138)}{slot(188)}{knob(88, 166, ROSE, "mv")}{knob(138, 184, GOLD)}{knob(188, 148, GOLD)}{lock(138)}{lock(188)}
<path d="M88 238v-14M81 230l7 -7l7 7" stroke="{ROSE}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M250 178A54 54 0 0 1 358 178" stroke="{PEACH}" stroke-width="9" stroke-linecap="round"/>{dial}
<path class="nd" d="M304 178V138" stroke="{MAROON}" stroke-width="7" stroke-linecap="round"/><circle cx="304" cy="178" r="10" fill="{DEEP}"/>
<path d="M262 214H346M278 230H330" stroke="{RUST}" stroke-opacity=".35" stroke-width="7" stroke-linecap="round"/>
<path d="M96 86V60M324 86V60" stroke="{DEEP}" stroke-width="9" stroke-linecap="round"/><circle class="float" cx="96" cy="50" r="12" fill="{GOLD_L}"/><circle class="float b" cx="324" cy="50" r="12" fill="{ORANGE}"/>""",
          """.mv{animation:mv 5s ease-in-out infinite}@keyframes mv{0%,8%,100%{transform:translateY(30px)}48%,60%{transform:translateY(-30px)}}
.nd{transform-origin:304px 178px;transform:rotate(12deg);animation:nd 5s ease-in-out infinite}@keyframes nd{0%,8%,100%{transform:rotate(-62deg)}48%,60%{transform:rotate(62deg)}}""", leaves=False)

    # 7.2: a compass on a hillside; its needle settles uphill, at a right angle to the level lines
    lines = "".join(f'<path d="M{342-92*(y-84)/182+4:.0f} {y}Q{338-(y-84)*.05:.0f} {y+16} {342+62*(y-84)/182-4:.0f} {y-3}" stroke="{CREAM}" stroke-opacity=".65" stroke-width="4" stroke-linecap="round"/>' for y in (160, 192, 224))
    marks = "".join(f'<path transform="rotate({a} 186 156)" d="M186 84V{96 if a % 90 else 102}" stroke="{RUST}" stroke-width="{4 if a % 90 else 6}" stroke-linecap="round"/>' for a in range(0, 360, 30))
    scene("lesson-7-2", f"""<path d="M250 266L342 84L404 266Z" fill="url(#gOrange)"/><path d="M342 84L318 132L334 124L346 138L360 126L359 134Z" fill="{CREAM}"/>{lines}
<path d="M342 84V48" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/><path class="flag" d="M342 48L372 58L342 68Z" fill="{ROSE}"/>
<circle cx="186" cy="156" r="92" fill="{DEEP}"/><circle cx="186" cy="156" r="86" fill="url(#gFrame)"/><circle cx="186" cy="156" r="76" fill="{CREAM}"/>{marks}
<g class="ndl"><path d="M186 96L199 156H173Z" fill="{MAROON}"/><path d="M186 216L199 156H173Z" fill="{PEACH}"/></g><circle cx="186" cy="156" r="10" fill="{DEEP}"/>
<rect x="172" y="46" width="28" height="20" rx="6" fill="{GOLD}"/>""",
          """.ndl{transform-origin:186px 156px;transform:rotate(62deg);animation:nl 7s ease-in-out infinite}@keyframes nl{0%{transform:rotate(-150deg)}22%{transform:rotate(96deg)}36%{transform:rotate(42deg)}48%{transform:rotate(72deg)}58%,88%{transform:rotate(62deg)}100%{transform:rotate(210deg)}}
.flag{transform-origin:342px 58px;animation:fl 2.4s ease-in-out infinite alternate}@keyframes fl{from{transform:scaleX(.82)}to{transform:scaleX(1.08)}}""", leaves=False)

    # 7.3: a ball rolls over a peak and through a valley; a level bar appears at the top and at the bottom
    scene("lesson-7-3", f"""<path d="M24 266V214C70 214 92 92 140 92S216 226 270 226S340 130 396 118V266Z" fill="url(#gGold)"/><path d="M24 214C70 214 92 92 140 92S216 226 270 226S340 130 396 118" stroke="{CREAM}" stroke-width="7" stroke-linecap="round"/>
<path d="M58 266V240M100 266V206M180 266V200M330 266V222M364 266V206" stroke="{RUST}" stroke-opacity=".35" stroke-width="7" stroke-linecap="round"/>
<path class="top" d="M94 92H186" stroke="{ORANGE}" stroke-width="7" stroke-linecap="round"/><path class="bot" d="M224 226H316" stroke="{ORANGE}" stroke-width="7" stroke-linecap="round"/>
<path d="M140 80V34" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/><path d="M140 34H176L167 45L176 56H140Z" fill="{ROSE}"/>
<g class="ball"><circle r="16" fill="{ROSE}" stroke="{CREAM}" stroke-width="4"/></g>""",
          """.ball{transform:translate(140px,74px);animation:bl 9s linear infinite}
@keyframes bl{0%{transform:translate(28px,196px)}6%{transform:translate(58px,180px)}13%{transform:translate(84px,130px)}20%{transform:translate(110px,86px)}27%,38%{transform:translate(140px,74px)}44%{transform:translate(172px,96px)}51%{transform:translate(206px,152px)}58%{transform:translate(238px,196px)}66%,77%{transform:translate(270px,208px)}84%{transform:translate(306px,186px)}92%{transform:translate(344px,134px)}100%{transform:translate(388px,102px)}}
.top{animation:tp 9s ease-in-out infinite}.bot{animation:bt 9s ease-in-out infinite}
@keyframes tp{0%,22%,46%,100%{opacity:.15}27%,38%{opacity:1}}@keyframes bt{0%,60%,86%,100%{opacity:.15}66%,77%{opacity:1}}""", leaves=False)

    # 7.4: marbles settle in a bowl, balance on a dome and rock on a saddle
    stand = lambda x, c: f'<path d="M{x} 226V262M{x-34} 262H{x+34}" stroke="{DEEP}" stroke-width="10" stroke-linecap="round"/><circle cx="{x}" cy="226" r="7" fill="{c}"/>'
    scene("lesson-7-4", f"""{stand(86, GOLD_L)}{stand(210, GOLD_L)}{stand(334, GOLD_L)}
<path d="M30 152H142C142 200 116 224 86 224S30 200 30 152Z" fill="url(#gFrame)"/><ellipse cx="86" cy="152" rx="56" ry="17" fill="{RUST}"/><path d="M40 156Q86 214 132 156" fill="{ORANGE}" fill-opacity=".45"/>
<g class="roll"><circle cx="86" cy="164" r="14" fill="{CREAM}"/><circle cx="81" cy="159" r="4" fill="#fff"/></g>
<path d="M154 224C154 170 180 146 210 146S266 170 266 224Z" fill="url(#gRose)"/><path d="M172 210C174 180 188 164 206 160" stroke="#fff" stroke-opacity=".35" stroke-width="6" stroke-linecap="round"/>
<g class="bal"><circle cx="210" cy="131" r="14" fill="{GOLD_L}"/><circle cx="205" cy="126" r="4" fill="#fff"/></g>
<path d="M278 142Q334 212 390 142L382 212Q334 238 286 212Z" fill="url(#gGold)"/><path d="M278 142Q334 212 390 142" stroke="{CREAM}" stroke-width="6" stroke-linecap="round"/><path d="M334 177Q322 196 318 224M334 177Q346 196 350 224" stroke="{RUST}" stroke-opacity=".55" stroke-width="4" stroke-linecap="round"/>
<g class="sad"><circle cx="334" cy="160" r="14" fill="{ROSE}"/><circle cx="329" cy="155" r="4" fill="#fff"/></g>
<path d="M76 92l10 10l10 -10M86 100V68M200 78l10 -10l10 10M210 70V102M314 84h40M322 76l-9 8l9 8M346 76l9 8l-9 8" stroke="{GOLD_L}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>""",
          """.roll{animation:ro 5s ease-out infinite}@keyframes ro{0%{transform:translate(-34px,-10px)}16%{transform:translate(24px,-5px)}32%{transform:translate(-14px,-2px)}46%{transform:translate(7px,0)}58%,92%{transform:none}100%{transform:translate(-34px,-10px)}}
.bal{animation:ba 2.2s ease-in-out infinite alternate}@keyframes ba{from{transform:translate(-3px,.3px)}to{transform:translate(3px,.3px)}}
.sad{animation:sd 3s ease-in-out infinite alternate}@keyframes sd{from{transform:translate(-20px,-7px)}50%{transform:none}to{transform:translate(20px,-7px)}}""", leaves=False)

    # Week 8: a framed graph; a scanner sweeps from left to right and fills the area under the curve, with an integral and a sum sign
    wave = "M78 176C112 104 146 104 180 146S252 196 286 134S330 100 342 104"
    scene("week-08", f"""<rect x="56" y="62" width="308" height="204" rx="20" fill="url(#gFrame)"/><rect x="72" y="78" width="276" height="172" rx="12" fill="{CREAM}"/>
<path d="M78 226H342M110 226v8M160 226v8M210 226v8M260 226v8M310 226v8" stroke="{RUST}" stroke-opacity=".55" stroke-width="4" stroke-linecap="round"/>
<clipPath id="under"><path d="{wave}V224H78Z"/></clipPath><g clip-path="url(#under)"><rect class="fill" x="78" y="90" width="264" height="136" fill="{PEACH}"/><path d="M111 90V226M144 90V226M177 90V226M210 90V226M243 90V226M276 90V226M309 90V226" stroke="{CREAM}" stroke-opacity=".7" stroke-width="3"/></g>
<path d="{wave}" stroke="{MAROON}" stroke-width="6.5" stroke-linecap="round"/><g class="scan"><path d="M342 90V226" stroke="{ROSE}" stroke-width="4" stroke-linecap="round"/><circle cx="342" cy="226" r="8" fill="{ROSE}"/></g>""" + chip(84, 62, 32, INTEGRAL, CREAM, MAROON) + chip(344, 58, 27, SIGMA, GOLD_L, DEEP, "float b"),
          """.fill{transform-origin:78px 0;animation:fi 7s ease-in-out infinite}@keyframes fi{0%{transform:scaleX(0)}60%,92%{transform:scaleX(1)}100%{transform:scaleX(0)}}
.scan{animation:sc 7s ease-in-out infinite}@keyframes sc{0%{transform:translateX(-264px)}60%,92%{transform:none}100%{transform:translateX(-264px)}}""")

    # Week 9: an exam sheet with four parts; a pencil ticks them one by one, and a flag marks the halfway point
    rows = "".join(f'<rect x="146" y="{98+i*38}" width="{w}" height="12" rx="6" fill="{c}"/><rect x="104" y="{91+i*38}" width="26" height="26" rx="7" fill="{PAPER}" stroke="{GOLD}" stroke-width="3"/><path class="ok" style="animation-delay:{i*1.3:.1f}s" pathLength="1" d="M110 {104+i*38}l6 6l10 -13" stroke="{MAROON}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' for i, (w, c) in enumerate(((104, PEACH), (84, GOLD_L), (98, PEACH), (70, GOLD_L))))
    scene("week-09", f"""<rect x="74" y="50" width="206" height="218" rx="16" fill="url(#gFrame)"/><rect x="86" y="66" width="182" height="192" rx="8" fill="{CREAM}"/>{rows}
<path d="M330 266V74" stroke="{CREAM}" stroke-width="8" stroke-linecap="round"/><path class="wave" d="M334 78C352 66 366 90 388 78V128C366 140 352 116 334 128Z" fill="{ROSE}"/><circle cx="330" cy="70" r="8" fill="{GOLD_L}"/>
<g class="float b"><g transform="translate(268 196) rotate(35)"><rect x="-9" y="-62" width="18" height="70" fill="{ORANGE}"/><rect x="-9" y="-74" width="18" height="14" rx="4" fill="{ROSE}"/><path d="M-9 8H9L0 30Z" fill="{PEACH}"/><path d="M-3.500 21.500H3.500L0 30Z" fill="{INK}"/></g></g>""",
          """.ok{stroke-dasharray:1;animation:ok 9s ease-out infinite backwards}@keyframes ok{0%{stroke-dashoffset:1;opacity:0}1%{opacity:1}7%,82%{stroke-dashoffset:0;opacity:1}88%,100%{stroke-dashoffset:0;opacity:0}}
.wave{transform-origin:334px 100px;animation:wv 2.6s ease-in-out infinite alternate}@keyframes wv{from{transform:skewY(-4deg)}to{transform:skewY(5deg)}}""")

    # 8.1: wooden columns rise one after another to fill the space under a bridge
    tops = [196, 158, 130, 112, 106, 112, 130, 158, 196]
    cols = "".join(f'<g class="col" style="animation-delay:{i*.18:.2f}s"><rect x="{58+i*34}" y="{y+8}" width="30" height="{258-y}" rx="4" fill="url(#{"gGold" if i % 2 else "gOrange"})"/><path d="M{66+i*34} {y+22}V250" stroke="#fff" stroke-opacity=".35" stroke-width="4" stroke-linecap="round"/></g>' for i, y in enumerate(tops))
    scene("lesson-8-1", f"""{cols}<path d="M44 212C84 128 146 98 209 98S334 128 374 212" stroke="{CREAM}" stroke-width="11" stroke-linecap="round"/><path d="M44 212C84 128 146 98 209 98S334 128 374 212" stroke="{ROSE}" stroke-width="4" stroke-linecap="round"/>
<path d="M209 98V54" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/><path class="flag" d="M209 54L243 65L209 76Z" fill="{ROSE}"/>""",
          """.col{transform-origin:0 266px;animation:co 6s ease-in-out infinite backwards}@keyframes co{0%{transform:scaleY(.12)}22%,80%{transform:none}100%{transform:scaleY(.12)}}
.flag{transform-origin:209px 65px;animation:fl 2.4s ease-in-out infinite alternate}@keyframes fl{from{transform:scaleX(.82)}to{transform:scaleX(1.08)}}""", leaves=False)

    # 8.2: a hill above the water line counts as plus, the basin below it as minus
    scene("lesson-8-2", f"""<rect x="40" y="70" width="340" height="196" rx="20" fill="{CREAM}"/><clipPath id="card"><rect x="40" y="70" width="340" height="196" rx="20"/></clipPath><clipPath id="pool"><path d="M214 172C250 172 252 244 292 244S338 172 380 172Z"/></clipPath>
<g clip-path="url(#card)"><path d="M40 172H380V266H40Z" fill="{RUST}"/><path d="M48 172C84 172 92 96 132 96S180 172 214 172Z" fill="url(#gGold)"/>
<path d="M214 172C250 172 252 244 292 244S338 172 380 172Z" fill="{PEACH}"/><g clip-path="url(#pool)"><path class="wv" d="M180 178Q195 170 210 178T240 178T270 178T300 178T330 178T360 178T390 178T420 178" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/></g></g>
<path d="M40 172H380" stroke="{DEEP}" stroke-width="5"/><path d="M48 172C84 172 92 96 132 96S180 172 214 172S252 244 292 244S338 172 380 172" stroke="{MAROON}" stroke-width="6" stroke-linecap="round"/>
<g class="pl"><circle cx="132" cy="140" r="19" fill="{CREAM}"/><path d="M122 140H142M132 130V150" stroke="{MAROON}" stroke-width="5.5" stroke-linecap="round"/></g>
<g class="mi"><circle cx="292" cy="208" r="19" fill="{CREAM}"/><path d="M282 208H302" stroke="{MAROON}" stroke-width="5.5" stroke-linecap="round"/></g>""" + chip(330, 96, 32, INTEGRAL, GOLD_L, DEEP, "float b"),
          """.pl{transform-origin:132px 140px;animation:pu 4s ease-in-out infinite}.mi{transform-origin:292px 208px;animation:pu 4s ease-in-out -2s infinite}@keyframes pu{0%,45%,100%{transform:none}22%{transform:scale(1.24)}}
.wv{animation:wv 3.2s ease-in-out infinite alternate}@keyframes wv{from{transform:translateX(0)}to{transform:translateX(-26px)}}""", leaves=False)

    # 8.3: a tap fills a tank; the level climbs while a dial shows the rate
    scale = "".join(f'<path d="M236 {236-i*26}h{20 if i % 2 else 13}" stroke="{RUST}" stroke-width="4" stroke-linecap="round"/>' for i in range(5))
    scene("lesson-8-3", f"""<path d="M60 74H150Q184 74 184 104V112H152V106H60Z" fill="url(#gGold)"/><rect x="50" y="64" width="18" height="52" rx="6" fill="{DEEP}"/><path d="M112 74V54M92 50H132" stroke="{ROSE}" stroke-width="10" stroke-linecap="round"/>
<path class="jet" d="M168 114V236" stroke="{PEACH}" stroke-width="13" stroke-linecap="round" stroke-dasharray="16 12"/>
<clipPath id="tank"><path d="M94 134H258V250Q258 262 246 262H106Q94 262 94 250Z"/></clipPath><path d="M94 134H258V250Q258 262 246 262H106Q94 262 94 250Z" fill="{CREAM}" fill-opacity=".9"/>
<path d="M168 134V236" stroke="{PEACH}" stroke-width="11"/><g clip-path="url(#tank)"><g class="lvl"><rect x="80" y="172" width="192" height="180" fill="{ORANGE}"/><path d="M80 173Q104 163 128 173T176 173T224 173T272 173V184H80Z" fill="{RUST}" fill-opacity=".55"/></g></g>{scale}
<path d="M90 130V250Q90 266 106 266H246Q262 266 262 250V130" stroke="{DEEP}" stroke-width="8" stroke-linecap="round"/>
<circle cx="330" cy="150" r="50" fill="{DEEP}"/><circle cx="330" cy="150" r="42" fill="{CREAM}"/><path d="M302 162A30 30 0 1 1 358 162" stroke="{PEACH}" stroke-width="8" stroke-linecap="round"/><path class="nd" d="M330 152V124" stroke="{MAROON}" stroke-width="6" stroke-linecap="round"/><circle cx="330" cy="152" r="7" fill="{DEEP}"/>
<path d="M330 200V262M304 262H356" stroke="{DEEP}" stroke-width="9" stroke-linecap="round"/>""",
          """.jet{animation:jt .7s linear infinite}@keyframes jt{to{stroke-dashoffset:-28}}
.lvl{animation:lv 8s ease-in-out infinite}@keyframes lv{0%{transform:translateY(72px)}70%,88%{transform:translateY(-14px)}100%{transform:translateY(72px)}}
.nd{transform-origin:330px 152px;transform:rotate(30deg);animation:nd 8s ease-in-out infinite}@keyframes nd{0%,100%{transform:rotate(-70deg)}30%{transform:rotate(62deg)}70%,88%{transform:rotate(-40deg)}}""", leaves=False)

    # 8.4: connected glass tubes; their uneven levels settle at the average
    levels = [58, -34, 26, -62, 12]
    tubes = "".join(f'<clipPath id="tb{i}"><rect x="{66+i*62}" y="78" width="40" height="164" rx="8"/></clipPath><rect x="{66+i*62}" y="78" width="40" height="164" rx="8" fill="{CREAM}"/>'
                    f'<g clip-path="url(#tb{i})"><rect class="t{i}" x="{66+i*62}" y="160" width="40" height="200" fill="url(#{"gRose" if i % 2 else "gOrange"})"/></g><path d="M{76+i*62} 92V222" stroke="#fff" stroke-opacity=".5" stroke-width="5" stroke-linecap="round"/>' for i in range(5))
    scene("lesson-8-4", f"""<rect x="46" y="234" width="328" height="32" rx="12" fill="url(#gGold)"/>{tubes}<path d="M56 78H116M118 78H178M180 78H240M242 78H302M304 78H364" stroke="{DEEP}" stroke-width="8" stroke-linecap="round"/>
<path class="av" d="M44 160H376" stroke="{GOLD_L}" stroke-width="6" stroke-linecap="round" stroke-dasharray="14 12"/><path d="M394 160L380 151V169Z" fill="{GOLD_L}"/>""",
          "".join(f".t{i}{{animation:t{i} 7s ease-in-out infinite}}@keyframes t{i}{{0%,14%,100%{{transform:translateY({v}px)}}38%{{transform:translateY({-v*.25:.0f}px)}}50%,84%{{transform:none}}}}" for i, v in enumerate(levels))
          + ".av{animation:av 7s ease-in-out infinite}@keyframes av{0%,30%,100%{opacity:.25}52%,84%{opacity:1}}", leaves=False)

    # Week 10: two dice tumble in front of a branching tree of chances
    def die(x, y, r, pips, fill, dot, cls):
        q = {5: ((-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)), 3: ((-1, -1), (0, 0), (1, 1)), 6: ((-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1))}[pips]
        return (f'<g transform="translate({x} {y})"><g class="{cls}"><rect x="{-r}" y="{-r}" width="{2*r}" height="{2*r}" rx="{r*.3:.0f}" fill="{fill}"/>'
                + "".join(f'<circle cx="{a*r*.5:.0f}" cy="{b*r*.5:.0f}" r="{r*.15:.1f}" fill="{dot}"/>' for a, b in q) + "</g></g>")
    twig = "M66 160L150 104M66 160L150 216M150 104L246 72M150 104L246 130M150 216L246 190M150 216L246 246"
    ends = "".join(f'<circle class="end" style="animation-delay:{i*.5:.1f}s" cx="246" cy="{y}" r="11" fill="{c}"/>' for i, (y, c) in enumerate(((72, ROSE), (130, GOLD), (190, ORANGE), (246, RUST))))
    scene("week-10", f"""<rect x="36" y="44" width="244" height="224" rx="20" fill="url(#gFrame)"/><rect x="50" y="58" width="216" height="196" rx="12" fill="{CREAM}"/>
<path d="{twig}" stroke="{MAROON}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="66" cy="160" r="9" fill="{DEEP}"/><circle cx="150" cy="104" r="9" fill="{MAROON}"/><circle cx="150" cy="216" r="9" fill="{MAROON}"/>{ends}
{die(330, 216, 46, 5, "url(#gOrange)", CREAM, "d1")}{die(322, 100, 34, 3, CREAM, MAROON, "d2")}""",
          """.d1{animation:da 6s ease-in-out infinite}@keyframes da{0%,8%,100%{transform:rotate(-8deg)}16%{transform:translateY(-34px) rotate(100deg)}26%,92%{transform:rotate(172deg)}}
.d2{animation:db 6s ease-in-out infinite}@keyframes db{0%,14%,100%{transform:rotate(12deg)}24%{transform:translateY(-26px) rotate(-90deg)}36%,92%{transform:rotate(-168deg)}}
.end{animation:en 2s ease-in-out infinite alternate}@keyframes en{from{opacity:.55}to{opacity:1}}""", leaves=False)

    # 10.1: a combination lock; its three dials run through the digits
    dials = "".join(f'<clipPath id="dl{i}"><rect x="{128+i*58}" y="158" width="48" height="72" rx="8"/></clipPath><rect x="{128+i*58}" y="158" width="48" height="72" rx="8" fill="{CREAM}"/><g clip-path="url(#dl{i})"><g class="dial" style="animation-duration:{t}s">'
                    + "".join(f'<text x="{152+i*58}" y="{208+k*56}" text-anchor="middle" font-family="Georgia,serif" font-size="42" font-weight="700" fill="{MAROON}">{(k*3+i*4+1) % 10}</text>' for k in (0, 1, 2, 3, 4)) + f'<text x="{152+i*58}" y="{208+5*56}" text-anchor="middle" font-family="Georgia,serif" font-size="42" font-weight="700" fill="{MAROON}">{(i*4+1) % 10}</text></g></g>'
                    f'<path d="M{128+i*58} 172H{176+i*58}M{128+i*58} 217H{176+i*58}" stroke="{RUST}" stroke-opacity=".25" stroke-width="3"/>' for i, t in enumerate((20, 10, 5)))
    scene("lesson-10-1", f"""<path d="M150 132V96A60 60 0 0 1 270 96V132" stroke="{DEEP}" stroke-width="22" stroke-linecap="round"/><path d="M150 128V96A60 60 0 0 1 270 96V128" stroke="{PEACH}" stroke-width="8" stroke-linecap="round"/>
<rect x="96" y="122" width="228" height="146" rx="24" fill="url(#gFrame)"/><rect x="112" y="142" width="196" height="104" rx="14" fill="{RUST}"/>{dials}<path d="M106 194L120 186V202ZM314 194L300 186V202Z" fill="{CREAM}"/>""",
          ".dial{animation:dl 10s infinite}@keyframes dl{0%,14%{transform:none}20%,34%{transform:translateY(-56px)}40%,54%{transform:translateY(-112px)}60%,74%{transform:translateY(-168px)}80%,94%{transform:translateY(-224px)}100%{transform:translateY(-280px)}}")

    # 10.2: a spinner with a half, a smaller and a small sector; it turns and stops
    def wedge(a, b, r, fill):
        u, v = math.radians(a), math.radians(b)
        return f'<path d="M0 0L{r*math.sin(u):.1f} {-r*math.cos(u):.1f}A{r} {r} 0 {int(b-a > 180)} 1 {r*math.sin(v):.1f} {-r*math.cos(v):.1f}Z" fill="{fill}"/>'
    scene("lesson-10-2", f"""<path d="M210 232L170 266H250Z" fill="{DEEP}"/><circle cx="210" cy="152" r="112" fill="url(#gFrame)"/><g transform="translate(210 152)"><g class="wheel">{wedge(0, 180, 98, ROSE)}{wedge(180, 288, 98, PEACH)}{wedge(288, 360, 98, GOLD_L)}
<path d="M0 0V-98M0 0V98M0 0L-93.200 -30.300" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/><circle cx="52" cy="4" r="9" fill="{CREAM}"/><circle cx="-46" cy="38" r="9" fill="{CREAM}"/><circle cx="-34" cy="-52" r="9" fill="{CREAM}"/></g><circle r="17" fill="{DEEP}"/><circle r="7" fill="{GOLD_L}"/></g>
<path d="M210 66L194 30H226Z" fill="{DEEP}"/>""",
          ".wheel{animation:wh 8s cubic-bezier(.15,.6,.2,1) infinite}@keyframes wh{0%,6%{transform:rotate(-60deg)}70%,100%{transform:rotate(1020deg)}}")

    # 10.3: a spotlight moves over a crowd of balls; only what it lights up counts
    crowd = [(78 + (i % 7) * 44, 98 + (i // 7) * 44, (0, 0, 1, 0, 2, 1, 0, 1, 0, 0, 2, 0, 0, 1, 0, 1, 0, 0, 1, 2, 0, 2, 0, 1, 0, 0, 1, 0)[i]) for i in range(28)]
    balls = lambda cols: "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="{cols[k]}"/>' for x, y, k in crowd)
    scene("lesson-10-3", f"""<rect x="36" y="58" width="348" height="210" rx="20" fill="{DEEP}"/><g opacity=".3">{balls((PEACH, ROSE, GOLD))}</g>
<clipPath id="spot"><circle class="beam" cx="188" cy="164" r="70"/></clipPath><clipPath id="box"><rect x="36" y="58" width="348" height="210" rx="20"/></clipPath>
<g clip-path="url(#box)"><g clip-path="url(#spot)"><rect x="36" y="58" width="348" height="210" fill="{CREAM}"/>{balls((ORANGE, MAROON, GOLD))}</g><circle class="beam" cx="188" cy="164" r="70" stroke="{GOLD_L}" stroke-width="8"/></g>""",
          ".beam{animation:bm 10s ease-in-out infinite}@keyframes bm{0%,14%,100%{transform:none}30%,44%{transform:translate(104px,-14px)}62%,76%{transform:translate(-62px,20px)}}", leaves=False)

    # 10.4: a balance; pieces of evidence land on one side, and the belief tips over
    scene("lesson-10-4", f"""<path d="M210 78V250" stroke="{DEEP}" stroke-width="13" stroke-linecap="round"/><path d="M150 266Q154 242 210 242T270 266Z" fill="{DEEP}"/>
<g class="beam"><path d="M96 88H324" stroke="url(#gGold)" stroke-width="13"/><path d="M96 88H324" stroke="{GOLD_L}" stroke-width="12" stroke-linecap="round"/></g>
<g class="pl"><path d="M96 88L60 178M96 88L132 178" stroke="{CREAM}" stroke-width="4"/><path d="M46 178H146Q140 212 96 212T46 178Z" fill="url(#gRose)"/><rect x="74" y="146" width="44" height="32" rx="6" fill="{PEACH}"/></g>
<g class="pr"><path d="M324 88L288 178M324 88L360 178" stroke="{CREAM}" stroke-width="4"/><path d="M274 178H374Q368 212 324 212T274 178Z" fill="url(#gOrange)"/>
<g class="e1"><circle cx="306" cy="162" r="16" fill="{GOLD_L}"/><path d="M299 162H313M306 155V169" stroke="{DEEP}" stroke-width="4" stroke-linecap="round"/></g><g class="e2"><circle cx="342" cy="162" r="16" fill="{GOLD_L}"/><path d="M335 162H349M342 155V169" stroke="{DEEP}" stroke-width="4" stroke-linecap="round"/></g></g>
<circle cx="210" cy="78" r="17" fill="{ROSE}"/><circle cx="210" cy="78" r="7" fill="{CREAM}"/>""",
          """.beam{transform-origin:210px 88px;transform:rotate(7deg);animation:bt 9s ease-in-out infinite}.pl{transform:translateY(-14px);animation:lt 9s ease-in-out infinite}.pr{transform:translateY(14px);animation:rt 9s ease-in-out infinite}
@keyframes bt{0%,20%,100%{transform:rotate(-9deg)}32%,46%{transform:rotate(0)}58%,90%{transform:rotate(9deg)}}@keyframes lt{0%,20%,100%{transform:translateY(18px)}32%,46%{transform:none}58%,90%{transform:translateY(-18px)}}@keyframes rt{0%,20%,100%{transform:translateY(-18px)}32%,46%{transform:none}58%,90%{transform:translateY(18px)}}
.e1{animation:e1 9s ease-in infinite}@keyframes e1{0%,10%{transform:translateY(-90px);opacity:0}14%{opacity:1}22%,92%{transform:none;opacity:1}98%,100%{opacity:0}}
.e2{animation:e2 9s ease-in infinite}@keyframes e2{0%,38%{transform:translateY(-90px);opacity:0}42%{opacity:1}50%,92%{transform:none;opacity:1}98%,100%{opacity:0}}""", leaves=False)

    # Week 11: balls drop into columns, and the columns form a bell
    hill = (34, 74, 124, 150, 124, 74, 34)
    cols = "".join(f'<rect class="col" style="animation-delay:{abs(i-3)*.25:.2f}s" x="{76+i*39}" y="{238-h}" width="33" height="{h}" rx="5" fill="{c}"/>' for i, (h, c) in enumerate(zip(hill, (GOLD, ORANGE, ROSE, MAROON, ROSE, ORANGE, GOLD))))
    drops = "".join(f'<circle class="drop" style="animation-delay:{t}s" cx="{92+i*39}" cy="{222-hill[i]}" r="10" fill="{c}"/>' for i, t, c in ((1, .6, GOLD_L), (4, 1.6, PEACH), (3, 2.6, GOLD_L)))
    curve = "M66 232C120 228 138 72 209.500 72S299 228 354 232"
    scene("week-11", f"""<rect x="42" y="38" width="336" height="232" rx="22" fill="url(#gFrame)"/><rect x="58" y="54" width="304" height="200" rx="13" fill="{CREAM}"/>
<path d="M70 240H350" stroke="{DEEP}" stroke-width="5" stroke-linecap="round"/>{cols}{drops}<path class="crv" pathLength="1" d="{curve}" stroke="{DEEP}" stroke-width="6" stroke-linecap="round"/>""",
          """.col{transform-origin:0 238px;animation:cg 7s ease-in-out infinite}@keyframes cg{0%{transform:scaleY(.12)}40%,90%{transform:none}100%{transform:scaleY(.12)}}
.drop{opacity:0;animation:dp 3.5s ease-in infinite}@keyframes dp{0%{transform:translateY(-90px);opacity:0}12%{opacity:1}45%{transform:none;opacity:1}60%,100%{transform:none;opacity:0}}
.crv{stroke-dasharray:1;animation:cv 7s ease-in-out infinite}@keyframes cv{0%,34%{stroke-dashoffset:1}58%,92%{stroke-dashoffset:0}100%{stroke-dashoffset:1}}""", leaves=False)

    # 11.1: three coins flip above a display that shows a number
    def coin(x, y, r, mark, cls):
        face = f'<path d="M-10 -14V14M10 -14V14M-10 0H10" stroke="{RUST}" stroke-width="6" stroke-linecap="round"/>' if mark == "H" else f'<path d="M-12 -13H12M0 -13V14" stroke="{RUST}" stroke-width="6" stroke-linecap="round"/>'
        return f'<g transform="translate({x} {y})"><g class="coin {cls}"><circle r="{r}" fill="{GOLD}"/><circle r="{r-7}" fill="{GOLD_L}"/>{face}</g></g>'
    scene("lesson-11-1", f"""{coin(112, 96, 40, "H", "c1")}{coin(210, 80, 40, "T", "c2")}{coin(308, 96, 40, "H", "c3")}
<path d="M112 150Q116 176 164 188M210 134V176M308 150Q304 176 256 188" stroke="{CREAM}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 12"/>
<rect x="146" y="184" width="128" height="86" rx="18" fill="url(#gFrame)"/><rect x="158" y="195" width="104" height="64" rx="11" fill="{DEEP}"/><path class="two" d="M192 217Q194 205 210 205Q227 205 227 219Q227 229 192 249H229" stroke="{GOLD_L}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>""",
          """.coin{animation:cf 5s ease-in-out infinite}.c2{animation-delay:.25s}.c3{animation-delay:.5s}@keyframes cf{0%,8%{transform:none}14%{transform:translateY(-16px) scaleX(.08)}20%{transform:translateY(-26px)}26%{transform:translateY(-26px) scaleX(.08)}32%{transform:translateY(-16px)}38%{transform:translateY(-6px) scaleX(.08)}46%,100%{transform:none}}
.two{animation:tw 5s ease-in-out infinite}@keyframes tw{0%,8%{opacity:1}14%,54%{opacity:.12}64%,100%{opacity:1}}""", leaves=False)

    # 11.2: a beam with weights; the support slides until the beam is level
    load = "".join(f'<rect x="{x}" y="{170-h}" width="40" height="{h}" rx="6" fill="{c}"/>' for x, h, c in ((62, 34, GOLD_L), (118, 58, PEACH), (246, 88, "url(#gRose)"), (302, 50, "url(#gOrange)")))
    scene("lesson-11-2", f"""<g class="bm">{load}<rect x="42" y="170" width="320" height="15" rx="7.500" fill="{CREAM}"/></g>
<g class="sup"><path d="M218 187L188 252H248Z" fill="url(#gGold)" stroke="{GOLD_L}" stroke-width="4" stroke-linejoin="round"/><circle cx="218" cy="228" r="8" fill="{DEEP}"/></g><rect x="60" y="254" width="290" height="11" rx="5.500" fill="{DEEP}"/>""",
          """.bm{transform-origin:218px 185px;animation:bb 8s ease-in-out infinite}@keyframes bb{0%,10%,100%{transform:rotate(9deg)}30%{transform:rotate(-7deg)}46%{transform:rotate(3deg)}56%,88%{transform:none}}
.sup{animation:sp 8s ease-in-out infinite}@keyframes sp{0%,10%,100%{transform:translateX(-46px)}30%{transform:translateX(38px)}46%{transform:translateX(-12px)}56%,88%{transform:none}}""", leaves=False)

    # 11.3: a ball flies into a hoop; five tries, hit or miss, on the board below
    marks = "".join(f'<g class="mk" style="animation-delay:{i*.5:.1f}s"><circle cx="{74+i*46}" cy="238" r="16" fill="{CREAM if ok else ROSE}"/><path d="{f"M{66+i*46} 238l6 7l11 -13" if ok else f"M{68+i*46} 232l12 12m0 -12l-12 12"}" stroke="{MAROON if ok else CREAM}" stroke-width="4.500" stroke-linecap="round" stroke-linejoin="round"/></g>' for i, ok in enumerate((1, 0, 1, 1, 0)))
    scene("lesson-11-3", f"""<rect x="330" y="66" width="14" height="204" rx="6" fill="{DEEP}"/><rect x="272" y="36" width="104" height="82" rx="10" fill="{CREAM}"/><rect x="298" y="62" width="48" height="36" rx="4" stroke="{ORANGE}" stroke-width="5"/>
<path d="M238 122L250 164H286L298 122M252 122L272 164M284 122L264 164M244 142H292" stroke="{CREAM}" stroke-width="3.500"/><g class="ball"><circle cx="84" cy="176" r="25" fill="url(#gOrange)"/><path d="M59 176H109M84 151V201M66 159Q80 176 66 193M102 159Q88 176 102 193" stroke="{DEEP}" stroke-width="3"/></g>
<path d="M232 122H304" stroke="{ORANGE}" stroke-width="9" stroke-linecap="round"/><rect x="46" y="212" width="240" height="52" rx="14" fill="{DEEP}"/>{marks}""",
          """.ball{animation:bl 5s infinite}@keyframes bl{0%,12%{transform:none;opacity:1;animation-timing-function:ease-out}26%{transform:translate(96px,-116px);animation-timing-function:ease-in}40%{transform:translate(184px,-62px)}50%{transform:translate(184px,6px);opacity:1}56%{transform:translate(184px,24px);opacity:0}57%{transform:none;opacity:0}66%,100%{transform:none;opacity:1}}
.mk{animation:mk 5s ease-in-out infinite}@keyframes mk{0%,100%{opacity:.35}25%,85%{opacity:1}}""", leaves=False)

    # 11.4: a bell with a slider that sweeps over it; the part it has passed fills up
    hump = "M52 236C126 232 150 74 210 74S294 232 368 236Z"
    scene("lesson-11-4", f"""<rect x="28" y="40" width="364" height="230" rx="22" fill="url(#gFrame)"/><rect x="42" y="54" width="336" height="202" rx="13" fill="{CREAM}"/>
<path d="{hump}" fill="{PEACH}" fill-opacity=".45"/><clipPath id="fill"><rect class="sw" x="-190" y="54" width="460" height="190"/></clipPath><path clip-path="url(#fill)" d="{hump}" fill="url(#gRose)"/>
<path d="M52 236C126 232 150 74 210 74S294 232 368 236" stroke="{MAROON}" stroke-width="6" stroke-linecap="round"/><path d="M52 240H368" stroke="{DEEP}" stroke-width="5" stroke-linecap="round"/>
<g class="sw"><path d="M270 70V240" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/><circle cx="270" cy="240" r="11" fill="{GOLD_L}" stroke="{DEEP}" stroke-width="4"/></g>""",
          ".sw{animation:sw 8s ease-in-out infinite}@keyframes sw{0%,100%{transform:translateX(-190px)}50%,60%{transform:translateX(80px)}80%{transform:none}}", leaves=False)

    # Week 12: a crowd, and a magnifying glass that looks at a small part of it
    def head(x, y, c):
        return f'<path d="M{x-15} {y+30}Q{x-15} {y+11} {x} {y+11}T{x+15} {y+30}Z" fill="{c}"/><circle cx="{x}" cy="{y}" r="9" fill="{c}"/>'
    crowd = "".join(head(62 + 42 * i + 21 * (j % 2), 66 + 48 * j, (GOLD_L, PEACH, CREAM, ORANGE)[(i * 3 + j * 2) % 4]) for j in range(4) for i in range(8 - j % 2))
    scene("week-12", f"""<g opacity=".85">{crowd}</g><g class="glass"><path d="M238 186L296 244" stroke="{DEEP}" stroke-width="24" stroke-linecap="round"/><path d="M244 192L294 242" stroke="url(#gGold)" stroke-width="13" stroke-linecap="round"/>
<circle cx="194" cy="142" r="62" fill="{CREAM}" stroke="{DEEP}" stroke-width="17"/><circle cx="194" cy="142" r="62" stroke="{GOLD}" stroke-width="9"/><g transform="translate(194 136) scale(1.400)">{head(-17, -2, ORANGE)}{head(17, -2, GOLD)}{head(0, 6, MAROON)}</g><path d="M150 118Q157 102 172 95" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>""",
          ".glass{animation:gl 9s ease-in-out infinite}@keyframes gl{0%,12%,100%{transform:none}30%,42%{transform:translate(-62px,-24px)}62%,76%{transform:translate(70px,14px)}}", leaves=False)

    # 12.1: a pot of soup; a spoon stirs and takes a sample
    bits = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.5:.1f}" fill="{c}"/>' for x, y, r, c in ((130, 146, 11, GOLD_L), (170, 158, 9, ROSE), (206, 141, 10, CREAM), (244, 157, 11, GOLD_L), (276, 145, 9, ROSE), (150, 138, 7, CREAM)))
    steam = "".join(f'<path class="st" style="animation-delay:{i*.9:.1f}s" d="M{x} 112Q{x-14} 94 {x} 78T{x} 44" stroke="{CREAM}" stroke-width="7" stroke-linecap="round"/>' for i, x in enumerate((130, 172, 214)))
    scene("lesson-12-1", f"""{steam}<path d="M82 176H52Q42 176 42 186V196Q42 206 52 206H84M326 176H356Q366 176 366 186V196Q366 206 356 206H324" stroke="{DEEP}" stroke-width="13" stroke-linecap="round"/>
<path d="M80 148V224Q80 268 126 268H282Q328 268 328 224V148Z" fill="url(#gRose)"/><ellipse cx="204" cy="148" rx="124" ry="27" fill="{DEEP}"/><ellipse cx="204" cy="150" rx="110" ry="20" fill="{ORANGE}"/>{bits}
<g class="spoon"><path d="M262 140L330 34" stroke="{DEEP}" stroke-width="16" stroke-linecap="round"/><path d="M262 140L330 34" stroke="{GOLD_L}" stroke-width="9" stroke-linecap="round"/><ellipse cx="252" cy="146" rx="28" ry="15" fill="{GOLD_L}" stroke="{DEEP}" stroke-width="4"/><ellipse cx="252" cy="144" rx="19" ry="8" fill="{ORANGE}"/><circle cx="246" cy="143" r="4" fill="{CREAM}"/><circle cx="259" cy="145" r="4" fill="{ROSE}"/></g>
<path d="M112 196V218Q112 240 134 242" stroke="#fff" stroke-opacity=".35" stroke-width="8" stroke-linecap="round"/>""",
          """.spoon{animation:so 8s ease-in-out infinite}@keyframes so{0%,100%{transform:none}10%{transform:translate(-44px,8px)}20%{transform:translate(-92px,0)}30%{transform:translate(-44px,-8px)}40%{transform:none}50%{transform:translate(-44px,8px)}60%{transform:translate(-20px,2px)}74%,88%{transform:translate(4px,-52px)}}
.st{animation:st 4s ease-in-out infinite}@keyframes st{0%,100%{opacity:.15;transform:translateY(8px)}50%{opacity:.6;transform:translateY(-6px)}}""", leaves=False)

    # 12.2: a target; every hit is one sample, scattered around the center
    hits = "".join(f'<g class="hit" style="animation-delay:{i*.45:.2f}s"><circle cx="{x}" cy="{y}" r="10" fill="{GOLD_L}" stroke="{DEEP}" stroke-width="4"/></g>' for i, (x, y) in enumerate(((186, 128), (236, 166), (206, 104), (178, 168), (228, 126), (212, 188), (254, 140), (198, 148))))
    scene("lesson-12-2", f"""<path d="M150 226L122 270M270 226L298 270" stroke="{DEEP}" stroke-width="13" stroke-linecap="round"/><circle cx="210" cy="146" r="112" fill="{DEEP}"/><circle cx="210" cy="146" r="104" fill="{CREAM}"/><circle cx="210" cy="146" r="80" fill="{PEACH}"/><circle cx="210" cy="146" r="55" fill="{CREAM}"/><circle cx="210" cy="146" r="31" fill="url(#gRose)"/>{hits}""",
          ".hit{transform-box:fill-box;transform-origin:center;animation:hi 7s ease-out infinite}@keyframes hi{0%,4%{opacity:0;transform:scale(3)}10%,88%{opacity:1;transform:none}96%,100%{opacity:0;transform:none}}", leaves=False)

    # 12.3: a running average jumps and then settles on the dashed line
    settle = "M66 226L78 84L92 206L106 104L122 184L138 124L156 168L174 134L194 158L216 142L240 153L266 146L294 151L324 148L354 149"
    scene("lesson-12-3", f"""<rect x="28" y="36" width="364" height="232" rx="22" fill="url(#gFrame)"/><rect x="43" y="51" width="334" height="202" rx="13" fill="{CREAM}"/>
<path d="M60 70Q104 128 210 137T360 142V156Q250 155 190 164T60 236Z" fill="{GOLD_L}" fill-opacity=".38"/><path d="M60 149H362" stroke="{ORANGE}" stroke-width="4" stroke-dasharray="10 9"/><path d="M60 66V240H362" stroke="{DEEP}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<path class="ln" pathLength="1" d="{settle}" stroke="{MAROON}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><circle class="end" cx="354" cy="149" r="10" fill="{GOLD}" stroke="{DEEP}" stroke-width="4"/>""",
          """.ln{stroke-dasharray:1;animation:ln 8s linear infinite}@keyframes ln{0%{stroke-dashoffset:1}62%,94%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
.end{animation:en 8s ease-out infinite}@keyframes en{0%,60%{opacity:0}66%,94%{opacity:1}100%{opacity:0}}""", leaves=False)

    # 12.4: balls fall through rows of pegs and pile up as a bell
    pegs = "".join(f'<circle cx="{210+(k-r/2)*34:g}" cy="{74+r*22}" r="4.500" fill="{DEEP}"/>' for r in range(5) for k in range(r + 1))
    pile = "".join(f'<circle cx="{125+34*c}" cy="{240-15*j}" r="7" fill="{(GOLD, ORANGE, ROSE, ROSE, ORANGE, GOLD)[c]}"/>' for c, n in enumerate((1, 3, 5, 5, 3, 1)) for j in range(n))
    walls = "".join(f'<path d="M{108+34*i} 172V248" stroke="{RUST}" stroke-opacity=".45" stroke-width="3" stroke-linecap="round"/>' for i in range(7))
    falls = "".join(f'<circle class="fb b{i}" cx="210" cy="56" r="7" fill="{c}"/>' for i, c in enumerate((MAROON, ORANGE, GOLD)))
    steps = ((-1, 1, -1, 1, 1), (1, 1, -1, 1, -1), (-1, -1, 1, -1, 1))
    drop = ""
    for i, turns in enumerate(steps):
        x, frames = 0, ["0%{transform:none;opacity:1}"]
        for r, d in enumerate(turns):
            x += 17 * d
            frames.append(f"{12*(r+1)}%{{transform:translate({x}px,{22*(r+1)-2}px)}}")
        frames.append(f"74%{{transform:translate({x}px,{184-15*[1, 3, 5, 5, 3, 1][sum(t > 0 for t in turns)]}px);opacity:1}}84%,100%{{transform:translate({x}px,{184-15*[1, 3, 5, 5, 3, 1][sum(t > 0 for t in turns)]}px);opacity:0}}")
        drop += f".b{i}{{animation:b{i} 3.6s ease-in {i*1.2:.1f}s infinite both}}@keyframes b{i}{{{''.join(frames)}}}\n"
    scene("lesson-12-4", f"""<rect x="76" y="26" width="268" height="244" rx="22" fill="url(#gFrame)"/><rect x="90" y="40" width="240" height="216" rx="13" fill="{CREAM}"/><path d="M186 40L200 56M234 40L220 56" stroke="{DEEP}" stroke-width="6" stroke-linecap="round"/>{pegs}{walls}{pile}<path d="M104 249H316" stroke="{DEEP}" stroke-width="5" stroke-linecap="round"/>{falls}
<path d="M100 238C146 232 164 150 210 150S274 232 320 238" stroke="{MAROON}" stroke-width="4.500" stroke-linecap="round" stroke-dasharray="1 9"/>""",
          drop, leaves=False)

    # Week 13: a pair of scales weighs the evidence against the null hypothesis
    def pan(x, load):
        return (f'<path d="M{x} 0L{x-44} 84M{x} 0L{x+44} 84" stroke="{GOLD_L}" stroke-width="4" stroke-linecap="round"/>{load}'
                f'<path d="M{x-54} 84H{x+54}Q{x+46} 112 {x} 112T{x-54} 84Z" fill="url(#gGold)" stroke="{DEEP}" stroke-width="5" stroke-linejoin="round"/>')
    blocks = "".join(f'<rect x="{x}" y="{y}" width="25" height="19" rx="4" fill="{c}" stroke="{DEEP}" stroke-width="3"/>' for x, y, c in ((-40, 63, ORANGE), (-13, 63, ROSE), (14, 63, PEACH), (-27, 42, ROSE), (0, 42, ORANGE)))
    curve = f'<path d="M-42 80C-20 80 -16 34 0 34S20 80 42 80Z" fill="{PEACH}" stroke="{DEEP}" stroke-width="4" stroke-linejoin="round"/>'
    scene("week-13", f"""<rect x="201" y="74" width="18" height="170" fill="url(#gFrame)" stroke="{DEEP}" stroke-width="5"/><path d="M142 262Q144 236 176 236H244Q276 236 278 262Z" fill="url(#gRose)" stroke="{DEEP}" stroke-width="5" stroke-linejoin="round"/>
<g class="beam"><path d="M92 72H328" stroke="{DEEP}" stroke-width="19" stroke-linecap="round"/><path d="M92 72H328" stroke="{GOLD_L}" stroke-width="10" stroke-linecap="round"/><g transform="translate(92 74)"><g class="hang">{pan(0, curve)}</g></g><g transform="translate(328 74)"><g class="hang">{pan(0, blocks)}</g></g></g>
<circle cx="210" cy="72" r="19" fill="{GOLD}" stroke="{DEEP}" stroke-width="6"/><circle cx="210" cy="72" r="6" fill="{CREAM}"/>""",
          """.beam{transform-origin:210px 72px;transform:rotate(7deg);animation:be 8s ease-in-out infinite}.hang{transform:rotate(-7deg);animation:ha 8s ease-in-out infinite}
@keyframes be{0%,100%{transform:rotate(-7deg)}22%{transform:rotate(4deg)}38%{transform:rotate(-2deg)}58%,86%{transform:rotate(7deg)}}@keyframes ha{0%,100%{transform:rotate(7deg)}22%{transform:rotate(-4deg)}38%{transform:rotate(2deg)}58%,86%{transform:rotate(-7deg)}}""", leaves=False)

    # 13.1: ring toss. The peg stands still, and the rings are the intervals: most of them catch it
    def ring(cls, x, y, c, half):
        d = f"M{x-62} {y}A62 17 0 0 {1 if half == 'back' else 0} {x+62} {y}"
        return f'<g class="{cls}"><path d="{d}" stroke="{DEEP}" stroke-width="17" stroke-linecap="round"/><path d="{d}" stroke="{c}" stroke-width="9" stroke-linecap="round"/></g>'
    rings = [("r0", 204, 232, GOLD_L), ("r1", 226, 210, ORANGE), ("r2", 198, 188, PEACH)]
    scene("lesson-13-1", f"""<ellipse cx="210" cy="244" rx="150" ry="28" fill="{DEEP}"/><ellipse cx="210" cy="238" rx="142" ry="24" fill="url(#gRose)"/><ellipse cx="352" cy="256" rx="46" ry="12" stroke="{DEEP}" stroke-width="15"/><ellipse cx="352" cy="256" rx="46" ry="12" stroke="{ROSE}" stroke-width="8"/>
{"".join(ring(c, x, y, f, "back") for c, x, y, f in rings)}<rect x="198" y="84" width="24" height="158" rx="11" fill="url(#gFrame)" stroke="{DEEP}" stroke-width="6"/><circle cx="210" cy="74" r="20" fill="{GOLD_L}" stroke="{DEEP}" stroke-width="6"/>{"".join(ring(c, x, y, f, "front") for c, x, y, f in rings)}""",
          "".join(f".r{i}{{animation:r{i} 9s ease-in infinite}}@keyframes r{i}{{0%,{4+i*20}%{{opacity:0;transform:translate({(-60, 60, -40)[i]}px,-190px)}}{8+i*20}%{{opacity:1;transform:translate({(-20, 20, -12)[i]}px,-150px)}}{18+i*20}%,94%{{opacity:1;transform:none}}100%{{opacity:0;transform:none}}}}\n" for i in range(3)), leaves=False)

    # 13.2: scores of three models with their intervals, which shrink when there is more data
    cols = "".join(f'<rect x="{x}" y="{y}" width="52" height="{236-y}" rx="7" fill="{c}"/>' for x, y, c in ((92, 138, "url(#gOrange)"), (184, 112, "url(#gRose)"), (276, 124, "url(#gGold)")))
    whisk = "".join(f'<g class="wh" style="animation-delay:{i*.35:.2f}s"><path d="M{x} {y-34}V{y+34}M{x-15} {y-34}H{x+15}M{x-15} {y+34}H{x+15}" stroke="{DEEP}" stroke-width="6" stroke-linecap="round"/></g><circle cx="{x}" cy="{y}" r="7" fill="{CREAM}" stroke="{DEEP}" stroke-width="4"/>' for i, (x, y) in enumerate(((118, 138), (210, 112), (302, 124))))
    scene("lesson-13-2", f"""<rect x="28" y="36" width="364" height="232" rx="22" fill="url(#gFrame)"/><rect x="43" y="51" width="334" height="202" rx="13" fill="{CREAM}"/><path d="M64 96H356M64 142H356M64 188H356" stroke="{PAPER}" stroke-width="4" stroke-linecap="round"/>{cols}<path d="M64 66V238H358" stroke="{DEEP}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>{whisk}""",
          ".wh{transform-box:fill-box;transform-origin:center;animation:wh 7s ease-in-out infinite}@keyframes wh{0%,12%,100%{transform:none}50%,72%{transform:scaleY(.34)}}", leaves=False)

    # 13.3: the judge's gavel
    scene("lesson-13-3", f"""<g class="hit"><path d="M118 222L92 206M302 222L328 206M126 196L108 172M294 196L312 172" stroke="{GOLD_L}" stroke-width="7" stroke-linecap="round"/></g>
<path d="M116 262Q116 240 138 240H282Q304 240 304 262Z" fill="url(#gRose)" stroke="{DEEP}" stroke-width="6" stroke-linejoin="round"/><rect x="148" y="222" width="124" height="20" rx="8" fill="{GOLD_L}" stroke="{DEEP}" stroke-width="5"/>
<g class="gavel"><path d="M224 176L376 176" stroke="{DEEP}" stroke-width="25" stroke-linecap="round"/><path d="M224 176L376 176" stroke="{ORANGE}" stroke-width="14" stroke-linecap="round"/><path d="M352 176H376" stroke="{GOLD_L}" stroke-width="14" stroke-linecap="round"/>
<rect x="172" y="132" width="76" height="88" rx="10" fill="url(#gOrange)" stroke="{DEEP}" stroke-width="6"/><rect x="162" y="128" width="96" height="21" rx="9" fill="url(#gGold)" stroke="{DEEP}" stroke-width="5"/><rect x="162" y="201" width="96" height="21" rx="9" fill="url(#gGold)" stroke="{DEEP}" stroke-width="5"/></g>""",
          """.gavel{transform-origin:376px 176px;animation:ga 5s ease-in infinite}@keyframes ga{0%,100%{transform:none}26%,40%{transform:rotate(34deg)}50%{transform:none}55%{transform:rotate(6deg)}60%{transform:none}}
.hit{animation:hq 5s ease-out infinite}@keyframes hq{0%,49%{opacity:0}51%,66%{opacity:1}80%,100%{opacity:0}}""", leaves=False)

    # 13.4: a smoke alarm between burnt toast (a false alarm) and a real fire
    waves = "".join(f'<path class="wv" style="animation-delay:{i*.25:.2f}s" d="M{210-s*(66+20*i)} {66-6*i}Q{210-s*(80+22*i)} {84} {210-s*(66+20*i)} {102+6*i}" stroke="{GOLD_L}" stroke-width="6" stroke-linecap="round"/>' for s in (1, -1) for i in range(2))
    scene("lesson-13-4", f"""{waves}<path d="M156 58H264V84Q264 112 236 112H184Q156 112 156 84Z" fill="{CREAM}" stroke="{DEEP}" stroke-width="6" stroke-linejoin="round"/><rect x="144" y="44" width="132" height="20" rx="8" fill="{GOLD_L}" stroke="{DEEP}" stroke-width="5"/><path d="M182 80H214M182 93H206" stroke="{RUST}" stroke-width="5" stroke-linecap="round"/><circle class="led" cx="238" cy="87" r="9" fill="{ROSE}" stroke="{DEEP}" stroke-width="4"/>
<path class="sm" d="M88 168Q76 152 88 138T88 108" stroke="{CREAM}" stroke-opacity=".7" stroke-width="7" stroke-linecap="round"/><path class="sm" style="animation-delay:1.4s" d="M122 168Q110 152 122 138T122 116" stroke="{CREAM}" stroke-opacity=".7" stroke-width="7" stroke-linecap="round"/>
<path d="M74 214V190Q66 176 84 174H126Q144 176 136 190V214Z" fill="{RUST}" stroke="{DEEP}" stroke-width="5" stroke-linejoin="round"/><rect x="50" y="204" width="110" height="58" rx="14" fill="url(#gGold)" stroke="{DEEP}" stroke-width="6"/><path d="M66 222H112" stroke="#fff" stroke-opacity=".5" stroke-width="6" stroke-linecap="round"/><circle cx="138" cy="238" r="8" fill="{MAROON}"/>
<g class="fl"><path d="M312 262C268 262 256 226 276 200C282 212 290 214 294 210C286 184 304 160 326 144C324 166 344 176 352 198C358 192 358 186 356 178C382 206 374 262 312 262Z" fill="url(#gOrange)" stroke="{DEEP}" stroke-width="6" stroke-linejoin="round"/><path d="M314 254C292 254 288 234 300 220C306 228 312 224 314 206C332 218 342 254 314 254Z" fill="{GOLD_L}"/></g>""",
          """.wv,.led{animation:wv 1.6s ease-in-out infinite}@keyframes wv{0%,100%{opacity:.25}50%{opacity:1}}
.sm{animation:sm 4s ease-in-out infinite}@keyframes sm{0%,100%{opacity:.2;transform:translateY(8px)}50%{opacity:1;transform:translateY(-6px)}}
.fl{transform-box:fill-box;transform-origin:50% 100%;animation:fl 1.8s ease-in-out infinite alternate}@keyframes fl{from{transform:scale(1,1) skewX(-2deg)}to{transform:scale(.96,1.07) skewX(3deg)}}""", leaves=False)

    # Week 14: a magnifying glass finds the place where a curve crosses the axis
    scene("week-14", f"""<rect x="28" y="36" width="364" height="232" rx="22" fill="url(#gFrame)"/><rect x="43" y="51" width="334" height="202" rx="13" fill="{CREAM}"/><path d="M64 102H356M64 210H356M118 66V238M172 66V238M280 66V238M334 66V238" stroke="{PAPER}" stroke-width="4" stroke-linecap="round"/>
<path d="M62 160H358" stroke="{DEEP}" stroke-width="5" stroke-linecap="round"/><path d="M66 226C128 226 170 206 210 160S290 82 354 76" stroke="{ROSE}" stroke-width="8" stroke-linecap="round"/>
<circle cx="210" cy="160" r="10" fill="{GOLD_L}" stroke="{DEEP}" stroke-width="5"/>
<g class="glass"><path d="M248 198L292 242" stroke="{DEEP}" stroke-width="28" stroke-linecap="round"/><path d="M250 200L291 241" stroke="{ORANGE}" stroke-width="16" stroke-linecap="round"/><circle cx="210" cy="160" r="54" fill="{PEACH}" fill-opacity=".28" stroke="{DEEP}" stroke-width="18"/><circle cx="210" cy="160" r="54" stroke="{GOLD_L}" stroke-width="9"/><path d="M176 142Q184 124 202 120" stroke="#fff" stroke-opacity=".8" stroke-width="7" stroke-linecap="round"/></g>""",
          ".glass{animation:gl 9s ease-in-out infinite}@keyframes gl{0%,100%{transform:translate(-92px,34px)}30%{transform:translate(76px,-42px)}52%{transform:translate(-28px,14px)}66%,88%{transform:none}}", leaves=False)

    # 14.1: a small computer that shows a number as zeros and ones
    lamps = ""
    for i in range(12):
        x, y, on = 94 + (i % 6) * 40, 84 + (i // 6) * 58, i in (3, 4, 7, 8, 11)
        glyph = "M-5 -8L1 -13V13M-6 13H8" if on else "M0 -13C-11 -13 -11 13 0 13S11 -13 0 -13Z"
        lamps += (f'<g class="bit" style="animation-delay:{i*.3:.1f}s"><rect x="{x-1}" y="{y}" width="34" height="46" rx="8" fill="{"url(#gGold)" if on else "#5C1620"}"/>'
                  f'<path transform="translate({x+16} {y+23})" d="{glyph}" stroke="{DEEP if on else PEACH}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>')
    scene("lesson-14-1", f"""<path d="M176 226H244L256 262H164Z" fill="{GOLD}" stroke="{DEEP}" stroke-width="6" stroke-linejoin="round"/><rect x="132" y="254" width="156" height="17" rx="8" fill="{GOLD_L}" stroke="{DEEP}" stroke-width="5"/>
<rect x="58" y="42" width="304" height="188" rx="22" fill="url(#gFrame)" stroke="{DEEP}" stroke-width="6"/><rect x="76" y="60" width="268" height="152" rx="12" fill="{DEEP}"/>{lamps}""",
          ".bit{animation:bit 6s ease-in-out infinite}@keyframes bit{0%,8%{opacity:.25}16%,86%{opacity:1}100%{opacity:.25}}", leaves=False)

    # 14.2: a clock whose hand drifts away from the right time
    ticks = "".join(f'<path d="M210 58V{76 if i % 3 == 0 else 69}" transform="rotate({i*30} 210 152)" stroke="{RUST}" stroke-width="{6 if i % 3 == 0 else 4}" stroke-linecap="round"/>' for i in range(12))
    scene("lesson-14-2", f"""<path d="M142 236L122 268M278 236L298 268" stroke="{DEEP}" stroke-width="17" stroke-linecap="round"/><path d="M142 236L122 268M278 236L298 268" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/>
<circle cx="210" cy="152" r="117" fill="{DEEP}"/><circle cx="210" cy="152" r="111" fill="url(#gFrame)"/><circle cx="210" cy="152" r="96" fill="{CREAM}"/>
<path class="gap" d="M210 152L210 74A78 78 0 0 1 263 95Z" fill="{PEACH}" fill-opacity=".75"/>{ticks}
<path d="M210 152L210 84" stroke="{GOLD}" stroke-width="8" stroke-linecap="round" stroke-dasharray="2 13"/><path d="M210 152L166 178" stroke="{DEEP}" stroke-width="10" stroke-linecap="round"/><g class="late"><path d="M210 152L210 78" stroke="{ROSE}" stroke-width="9" stroke-linecap="round"/></g><circle cx="210" cy="152" r="12" fill="{MAROON}"/><circle cx="210" cy="152" r="4" fill="{GOLD_L}"/>""",
          ".late{transform-origin:210px 152px;transform:rotate(43deg);animation:lt 9s steps(9,end) infinite}.gap{animation:gp 9s linear infinite}@keyframes lt{0%{transform:rotate(0)}80%,100%{transform:rotate(43deg)}}@keyframes gp{0%,55%{opacity:0}80%,96%{opacity:1}100%{opacity:0}}", leaves=False)

    # 14.3: an interval that becomes half as long in every row and always keeps the root
    root, a, b, rows = 251, 62, 358, ""
    for i in range(5):
        y = 62 + i * 41
        rows += (f'<rect x="58" y="{y}" width="304" height="27" rx="9" fill="#5C1620"/><g class="row" style="animation-delay:{i*.9:.1f}s"><rect x="{a:.1f}" y="{y}" width="{b-a:.1f}" height="27" rx="{min(9, (b-a)/2):.1f}" fill="url(#{("gOrange", "gGold")[i % 2]})" stroke="{DEEP}" stroke-width="4"/>'
                 f'<path d="M{(a+b)/2:.1f} {y-3}V{y+30}" stroke="{CREAM}" stroke-width="4" stroke-dasharray="6 5"/></g>')
        m = (a + b) / 2
        a, b = (a, m) if root < m else (m, b)
    scene("lesson-14-3", f"""<rect x="36" y="36" width="348" height="240" rx="24" fill="{DEEP}"/>{rows}<path d="M{root} 26V286" stroke="{GOLD_L}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 11"/><circle class="float" cx="{root}" cy="26" r="13" fill="{ROSE}" stroke="{CREAM}" stroke-width="5"/>""",
          ".row{animation:rw 8s ease-out infinite both}@keyframes rw{0%{opacity:0;transform:translateY(-22px)}7%,92%{opacity:1;transform:none}100%{opacity:0}}", leaves=False)

    # 14.4: a ball follows two tangent lines down to the flag at the root
    scene("lesson-14-4", f"""<path d="M36 246H384" stroke="{DEEP}" stroke-width="9" stroke-linecap="round"/><path d="M36 246H384" stroke="{GOLD_L}" stroke-width="3" stroke-linecap="round"/>
<path d="M44 262C140 262 214 214 262 158S336 76 354 40" stroke="{DEEP}" stroke-width="19" stroke-linecap="round"/><path d="M44 262C140 262 214 214 262 158S336 76 354 40" stroke="{ORANGE}" stroke-width="10" stroke-linecap="round"/>
<path d="M332 82V246M212 205V246" stroke="{CREAM}" stroke-opacity=".7" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/><path d="M332 82L212 246M212 205L146 246" stroke="{GOLD_L}" stroke-width="6" stroke-linecap="round"/>
<path d="M124 246V150" stroke="{DEEP}" stroke-width="12" stroke-linecap="round"/><path d="M124 246V150" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/><path class="wave" d="M121 150L62 170L121 192Z" fill="{ROSE}" stroke="{DEEP}" stroke-width="5" stroke-linejoin="round"/>
<circle class="ball" cx="0" cy="0" r="14" fill="{GOLD_L}" stroke="{DEEP}" stroke-width="5"/>""",
          """.ball{transform:translate(146px,240px);animation:bl 8s ease-in-out infinite}@keyframes bl{0%{transform:translate(332px,240px)}16%,20%{transform:translate(332px,82px)}42%,46%{transform:translate(212px,240px)}56%,60%{transform:translate(212px,205px)}76%,96%{transform:translate(146px,240px)}100%{transform:translate(146px,240px)}}
.wave{transform-origin:121px 170px;animation:wv 3s ease-in-out infinite alternate}@keyframes wv{from{transform:skewY(-4deg)}to{transform:skewY(5deg)}}""", leaves=False)

    # Week 15: a hill filled with strips, one after the other, and rain that falls on it
    def hill(x):
        return 226 - 128 * math.exp(-((x - 176) / 66) ** 2) - 62 * math.exp(-((x - 300) / 46) ** 2)
    bars = "".join(f'<path class="bar" style="animation-delay:{i*.35:.2f}s" d="M{74+28*i} 228V{hill(74+28*i):.1f}L{102+28*i} {hill(102+28*i):.1f}V228Z" fill="url(#{("gOrange", "gGold")[i % 2]})" stroke="{CREAM}" stroke-width="3" stroke-linejoin="round"/>' for i in range(10))
    curve = "L".join(f"{x} {hill(x):.1f}" for x in range(74, 355, 7))
    scene("week-15", f"""<rect x="28" y="36" width="364" height="232" rx="22" fill="url(#gFrame)"/><rect x="43" y="51" width="334" height="202" rx="13" fill="{CREAM}"/><path d="M60 96H360M60 140H360M60 184H360" stroke="{PAPER}" stroke-width="4" stroke-linecap="round"/>
{bars}<path d="M{curve}" stroke="{MAROON}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 230H362" stroke="{DEEP}" stroke-width="6" stroke-linecap="round"/>
<g class="slope"><path d="M84 222L160 98" stroke="{DEEP}" stroke-width="13" stroke-linecap="round"/><path d="M84 222L160 98" stroke="{GOLD_L}" stroke-width="6" stroke-linecap="round"/></g><circle cx="122" cy="{hill(122):.1f}" r="10" fill="{ROSE}" stroke="{DEEP}" stroke-width="5"/>""",
          ".bar{transform-box:fill-box;transform-origin:bottom;animation:ba 9s ease-out infinite both}@keyframes ba{0%{transform:scaleY(0)}9%,90%{transform:none}100%{transform:scaleY(0)}}", leaves=False)

    # 15.1: a bike rides up a slope; two posts mark the points of the difference
    scene("lesson-15-1", f"""<path d="M30 262L390 142V262Z" fill="url(#gOrange)" stroke="{DEEP}" stroke-width="7" stroke-linejoin="round"/><path d="M30 262L390 142" stroke="{GOLD_L}" stroke-width="7" stroke-linecap="round"/>
<path d="M108 236V120M312 168V52" stroke="{DEEP}" stroke-width="12" stroke-linecap="round"/><path d="M108 236V120M312 168V52" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/><path d="M108 120L148 134L108 150ZM312 52L352 66L312 82Z" fill="{ROSE}" stroke="{DEEP}" stroke-width="5" stroke-linejoin="round"/>
<path d="M118 252H306M306 252V182" stroke="{CREAM}" stroke-width="5" stroke-dasharray="3 11" stroke-linecap="round"/>
<g class="bike"><g transform="translate(210 174) rotate(-18.400)"><g stroke="{DEEP}" stroke-width="8"><circle cx="-34" cy="0" r="23" fill="{CREAM}"/><circle cx="36" cy="0" r="23" fill="{CREAM}"/></g><path d="M-34 0L-14 -36H22L4 0ZM-14 -36L4 0M22 -36L36 0M-20 -48H-6M-14 -36L-17 -48M22 -36L18 -54H32" stroke="{GOLD_L}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><circle cx="4" cy="0" r="6" fill="{ROSE}"/><circle cx="-34" cy="0" r="4" fill="{DEEP}"/><circle cx="36" cy="0" r="4" fill="{DEEP}"/></g></g>""",
          ".bike{animation:bk 8s ease-in-out infinite}@keyframes bk{0%,100%{transform:translate(-84px,28px)}45%,60%{transform:translate(84px,-28px)}}", leaves=False)

    # 15.2: planks of different lengths, joined by straight lines
    tops = (118, 84, 70, 92, 80, 116, 150)
    planks = "".join(f'<path class="pl" style="animation-delay:{i*.5:.1f}s" d="M{56+51*i} 246V{tops[i]}L{107+51*i} {tops[i+1]}V246Z" fill="url(#{("gGold", "gOrange")[i % 2]})" stroke="{DEEP}" stroke-width="5" stroke-linejoin="round"/>' for i in range(6))
    pins = "".join(f'<circle cx="{56+51*i}" cy="{y}" r="10" fill="{ROSE}" stroke="{CREAM}" stroke-width="4"/>' for i, y in enumerate(tops))
    scene("lesson-15-2", f"""<path d="M36 252H384" stroke="{DEEP}" stroke-width="13" stroke-linecap="round"/>{planks}<path d="M{"L".join(f"{56+51*i} {y}" for i, y in enumerate(tops))}" stroke="{CREAM}" stroke-width="6" stroke-linejoin="round"/>{pins}<path d="M36 252H384" stroke="{GOLD_L}" stroke-width="5" stroke-linecap="round"/>""",
          ".pl{transform-box:fill-box;transform-origin:bottom;animation:pl 9s ease-out infinite both}@keyframes pl{0%{opacity:0;transform:translateY(-46px)}8%,90%{opacity:1;transform:none}100%{opacity:0}}", leaves=False)

    # 15.3: a bridge whose arches are parabolas
    arch = "".join(f'<path d="M{x} 236Q{x+75} {40} {x+150} 236" stroke="{DEEP}" stroke-width="22" stroke-linecap="round"/><path class="ar" pathLength="1" style="animation-delay:{i*.9:.1f}s" d="M{x} 236Q{x+75} 40 {x+150} 236" stroke="{(ORANGE, GOLD)[i]}" stroke-width="12" stroke-linecap="round"/>' for i, x in enumerate((60, 210)))
    knots = "".join(f'<circle class="float{c}" cx="{x}" cy="{y}" r="13" fill="{GOLD_L}" stroke="{DEEP}" stroke-width="5"/>' for x, y, c in ((60, 236, ""), (135, 138, " b"), (210, 236, " c"), (285, 138, ""), (360, 236, " b")))
    hang = "".join(f'<path d="M{x} 118V{y}" stroke="{CREAM}" stroke-opacity=".75" stroke-width="5" stroke-linecap="round"/>' for x, y in ((84, 176), (108, 146), (162, 146), (186, 176), (234, 176), (258, 146), (312, 146), (336, 176)))
    scene("lesson-15-3", f"""{hang}<path d="M34 110H386" stroke="{DEEP}" stroke-width="24" stroke-linecap="round"/><path d="M34 110H386" stroke="url(#gRose)" stroke-width="13" stroke-linecap="round"/><path d="M34 109H386" stroke="{ROSE}" stroke-width="13" stroke-linecap="round"/>{arch}{knots}<path d="M30 264Q60 252 90 264T150 264T210 264T270 264T330 264T390 264" stroke="{PEACH}" stroke-width="7" stroke-linecap="round"/>""",
          ".ar{stroke-dasharray:1;animation:ar 8s ease-in-out infinite both}@keyframes ar{0%{stroke-dashoffset:1}22%,92%{stroke-dashoffset:0}100%{stroke-dashoffset:1}}", leaves=False)

    # 15.4: rain falls on a square with a quarter circle, next to a die
    wet = ((78, 222), (112, 178), (150, 214), (96, 130), (138, 142), (178, 176), (206, 216), (226, 110), (122, 88), (176, 116), (204, 80), (74, 84), (162, 246), (230, 158), (108, 240))
    rain = "".join(f'<circle class="dr" style="animation-delay:{(i*7 % 15)*.3:.1f}s" cx="{x}" cy="{y}" r="9" fill="{MAROON if (x-50)**2+(260-y)**2 < 200**2 else GOLD}" stroke="{CREAM}" stroke-width="3"/>' for i, (x, y) in enumerate(wet))
    scene("lesson-15-4", f"""<rect x="38" y="48" width="224" height="224" rx="16" fill="{DEEP}"/><rect x="50" y="60" width="200" height="200" fill="{CREAM}"/><path d="M50 60A200 200 0 0 1 250 260H50Z" fill="{PEACH}"/><path d="M50 60A200 200 0 0 1 250 260" stroke="{ORANGE}" stroke-width="6"/>{rain}
<g class="die"><rect x="286" y="150" width="96" height="96" rx="20" fill="{DEEP}"/><rect x="293" y="157" width="82" height="82" rx="14" fill="url(#gRose)"/><g fill="{CREAM}"><circle cx="315" cy="179" r="8"/><circle cx="353" cy="179" r="8"/><circle cx="334" cy="198" r="8"/><circle cx="315" cy="217" r="8"/><circle cx="353" cy="217" r="8"/></g></g>""",
          """.dr{animation:dr 7s ease-in infinite both}@keyframes dr{0%{opacity:0;transform:translateY(-90px)}7%,92%{opacity:1;transform:none}100%{opacity:0}}
.die{transform-origin:334px 198px;transform:rotate(9deg);animation:di 6s ease-in-out infinite}@keyframes di{0%,100%{transform:rotate(9deg)}18%{transform:translateY(-52px) rotate(130deg)}34%,60%{transform:rotate(189deg)}78%{transform:translateY(-30px) rotate(280deg)}92%{transform:rotate(369deg)}}""", leaves=False)

    # Week 16: a real city block on a table and its simple map; a marker walks around the cycle between them
    houses = "".join(f'<path d="M{x} 152V{y}L{x+20} {y-20}L{x+40} {y}V152Z" fill="url(#{g})" stroke="{DEEP}" stroke-width="5" stroke-linejoin="round"/><rect x="{x+13}" y="{y+12}" width="14" height="16" rx="3" fill="{CREAM}"/>' for x, y, g in ((52, 112, "gOrange"), (98, 88, "gRose"), (144, 116, "gGold")))
    scene("week-16", f"""<rect x="34" y="42" width="166" height="122" rx="18" fill="{CREAM}"/>{houses}<path d="M44 154H190" stroke="{DEEP}" stroke-width="7" stroke-linecap="round"/>
<rect x="222" y="138" width="166" height="122" rx="18" fill="{CREAM}"/><path d="M238 238V156M238 238H372" stroke="{DEEP}" stroke-width="6" stroke-linecap="round"/><path class="ln" pathLength="1" d="M246 228L364 166" stroke="{MAROON}" stroke-width="8" stroke-linecap="round"/><g fill="{ORANGE}" stroke="{CREAM}" stroke-width="3"><circle cx="266" cy="211" r="9"/><circle cx="302" cy="205" r="9"/><circle cx="336" cy="174" r="9"/></g>
<path d="M222 76Q300 66 306 116" stroke="{GOLD_L}" stroke-width="10" stroke-linecap="round"/><path d="M288 108L307 134L324 106Z" fill="{GOLD_L}"/><path d="M200 230Q120 238 116 186" stroke="{PEACH}" stroke-width="10" stroke-linecap="round"/><path d="M98 194L115 168L134 194Z" fill="{PEACH}"/>
<circle class="go" r="11" fill="{ROSE}" stroke="{CREAM}" stroke-width="4"/>""",
          """.ln{stroke-dasharray:1;animation:ln 8s ease-in-out infinite both}@keyframes ln{0%,30%{stroke-dashoffset:1}50%,94%{stroke-dashoffset:0}100%{stroke-dashoffset:1}}
.go{transform:translate(222px,76px);animation:go 8s ease-in-out infinite}@keyframes go{0%,8%{transform:translate(222px,76px)}20%{transform:translate(286px,84px)}30%{transform:translate(306px,118px);opacity:1}34%,52%{transform:translate(306px,118px);opacity:0}56%,62%{transform:translate(200px,230px);opacity:1}76%{transform:translate(136px,220px)}86%,94%{transform:translate(116px,184px);opacity:1}100%{transform:translate(222px,76px);opacity:0}}""", leaves=False)

    # 16.1: four stations on a ring, and a hand that visits one after the other
    stops = "".join(f'<circle cx="{x}" cy="{y}" r="37" fill="{DEEP}"/><circle class="st" style="animation-delay:{i*2}s" cx="{x}" cy="{y}" r="30" fill="{CREAM}"/>' for i, (x, y) in enumerate(((210, 56), (308, 154), (210, 252), (112, 154))))
    scene("lesson-16-1", f"""<circle cx="210" cy="154" r="98" stroke="{DEEP}" stroke-width="26"/><circle cx="210" cy="154" r="98" stroke="url(#gGold)" stroke-width="14"/>{stops}
<g stroke="{MAROON}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M198 68L202 56L218 40L226 48L210 64Z"/><path d="M294 144H322M294 164H322"/><path d="M197 252L207 263L225 241"/><path d="M98 146Q98 138 106 138H120Q128 138 128 146V156Q128 164 120 164H112L103 173V164Q98 164 98 156Z"/></g>
<g class="hand"><path d="M210 154V104" stroke="{ROSE}" stroke-width="10" stroke-linecap="round"/><path d="M196 110L210 90L224 110Z" fill="{ROSE}"/></g><circle cx="210" cy="154" r="15" fill="{ROSE}" stroke="{CREAM}" stroke-width="5"/>""",
          """.hand{transform-origin:210px 154px;animation:hd 8s ease-in-out infinite}@keyframes hd{0%,16%{transform:none}25%,41%{transform:rotate(90deg)}50%,66%{transform:rotate(180deg)}75%,91%{transform:rotate(270deg)}100%{transform:rotate(360deg)}}
.st{animation:st 8s ease-in-out infinite}@keyframes st{0%,16%{fill:#F3D27A}25%,100%{fill:#FFFDF8}}""", leaves=False)

    # 16.2: a baking tray with cookies and brownies, and the oven clock that limits them
    cookies = "".join(f'<g class="ck" style="animation-delay:{i*.5:.1f}s"><circle cx="{84+54*(i % 3)}" cy="{122+56*(i // 3)}" r="22" fill="url(#gGold)" stroke="{DEEP}" stroke-width="4"/><g fill="{DEEP}"><circle cx="{77+54*(i % 3)}" cy="{116+56*(i // 3)}" r="3.6"/><circle cx="{91+54*(i % 3)}" cy="{119+56*(i // 3)}" r="3.6"/><circle cx="{83+54*(i % 3)}" cy="{131+56*(i // 3)}" r="3.6"/></g></g>' for i in range(3))
    brownies = "".join(f'<g class="ck" style="animation-delay:{1.5+i*.5:.1f}s"><rect x="{64+54*i}" y="164" width="40" height="40" rx="7" fill="{RUST}" stroke="{DEEP}" stroke-width="4"/><path d="M{72+54*i} 176Q{84+54*i} 168 {96+54*i} 176" stroke="{PEACH}" stroke-width="5" stroke-linecap="round"/></g>' for i in range(3))
    scene("lesson-16-2", f"""<rect x="34" y="82" width="208" height="144" rx="20" fill="{DEEP}"/><rect x="44" y="92" width="188" height="124" rx="13" fill="{CREAM}"/>{cookies}{brownies}<path d="M20 154H34M242 154H256" stroke="{DEEP}" stroke-width="16" stroke-linecap="round"/>
<circle cx="326" cy="150" r="62" fill="{DEEP}"/><circle cx="326" cy="150" r="52" fill="{CREAM}"/><path d="M326 150V98A52 52 0 1 1 281 176Z" fill="{PEACH}"/><path d="M326 104V113M372 150H363M326 196V187M280 150H289" stroke="{MAROON}" stroke-width="5" stroke-linecap="round"/><path class="tick" d="M326 150V110" stroke="{MAROON}" stroke-width="8" stroke-linecap="round"/><circle cx="326" cy="150" r="8" fill="{DEEP}"/>""",
          """.ck{animation:ck 8s ease-out infinite both}@keyframes ck{0%{opacity:0;transform:translateY(-30px)}7%,90%{opacity:1;transform:none}100%{opacity:0}}
.tick{transform-origin:326px 150px;transform:rotate(240deg);animation:tc 8s linear infinite}@keyframes tc{0%{transform:none}70%,94%{transform:rotate(240deg)}100%{transform:rotate(360deg)}}""", leaves=False)

    # 16.3: a mug of cocoa cools; the bars next to it shrink by the same factor
    cool = "".join(f'<rect class="b" style="animation-delay:{i*.5:.1f}s" x="{226+27*i}" y="{250-150*.76**i:.0f}" width="20" height="{150*.76**i:.0f}" rx="5" fill="url(#{("gOrange", "gGold")[i % 2]})"/>' for i in range(6))
    scene("lesson-16-3", f"""<g stroke="{CREAM}" stroke-width="9" stroke-linecap="round"><path class="sm" d="M84 108Q72 90 84 74T84 44"/><path class="sm s2" d="M118 108Q106 90 118 74T118 44"/><path class="sm s3" d="M152 108Q140 90 152 74T152 44"/></g>
<path d="M176 156H188Q212 156 212 182T188 208H172" stroke="{DEEP}" stroke-width="16"/><path d="M52 126H184V214Q184 254 144 254H92Q52 254 52 214Z" fill="url(#gRose)" stroke="{DEEP}" stroke-width="7" stroke-linejoin="round"/><ellipse cx="118" cy="128" rx="64" ry="14" fill="{RUST}" stroke="{DEEP}" stroke-width="6"/><circle cx="104" cy="126" r="8" fill="{CREAM}"/><circle cx="128" cy="130" r="8" fill="{CREAM}"/><path d="M74 160V206Q74 226 88 232" stroke="{CREAM}" stroke-opacity=".6" stroke-width="8" stroke-linecap="round"/>
<rect x="214" y="82" width="182" height="180" rx="16" fill="{CREAM}"/>{cool}<path d="M224 252H388" stroke="{DEEP}" stroke-width="6" stroke-linecap="round"/>""",
          """.sm{animation:sm 4s ease-in-out infinite alternate}.s2{animation-delay:-1.3s}.s3{animation-delay:-2.6s}@keyframes sm{from{opacity:.25;transform:translateY(8px)}to{opacity:.9;transform:translateY(-4px)}}
.b{transform-box:fill-box;transform-origin:bottom;animation:bb 8s ease-out infinite both}@keyframes bb{0%{transform:scaleY(0)}8%,90%{transform:none}100%{transform:scaleY(0)}}""", leaves=False)

    # 16.4: a frog jumps between three lily pads
    pads = "".join(f'<ellipse cx="{x}" cy="{y+7}" rx="52" ry="22" fill="{DEEP}"/><path d="M{x} {y}L{x+44} {y-9}A50 20 0 1 1 {x+26} {y-17}Z" fill="{c}"/>' for x, y, c in ((92, 218, GOLD), (328, 218, ORANGE), (210, 134, ROSE)))
    scene("lesson-16-4", f"""<rect x="26" y="70" width="368" height="196" rx="26" fill="{PEACH}"/><path d="M52 160H92M326 132H368M180 244H238M66 104H110M300 98H330" stroke="{CREAM}" stroke-width="6" stroke-linecap="round"/>{pads}
<g stroke="{MAROON}" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 11"><path d="M104 188Q124 96 190 110"/><path d="M232 110Q300 96 318 188"/><path d="M286 206Q210 150 136 206"/></g>
<g class="frog"><g transform="translate(92 204)"><ellipse cx="-17" cy="-2" rx="13" ry="8" fill="{DEEP}"/><ellipse cx="17" cy="-2" rx="13" ry="8" fill="{DEEP}"/><path d="M-22 -4Q-22 -34 0 -34T22 -4Q10 4 0 4T-22 -4Z" fill="{MAROON}"/><circle cx="-11" cy="-34" r="8" fill="{MAROON}"/><circle cx="11" cy="-34" r="8" fill="{MAROON}"/><path d="M-11 -9Q0 -1 11 -9" stroke="{GOLD_L}" stroke-width="4" stroke-linecap="round"/></g></g>""",
          """.frog{animation:fr 9s ease-in-out infinite}@keyframes fr{0%,14%,100%{transform:none}20%{transform:translate(52px,-108px)}26%,42%{transform:translate(118px,-84px)}48%{transform:translate(190px,-108px)}54%,76%{transform:translate(236px,0)}84%{transform:translate(118px,-62px)}92%{transform:none}}""", leaves=False)

    # Week 17: a model as a machine; three knobs turn, and the needle of the gauge follows
    knobs = "".join(f'<circle cx="{x}" cy="214" r="27" fill="{DEEP}"/><circle cx="{x}" cy="214" r="20" fill="url(#{g})"/><path class="k k{i}" style="transform-origin:{x}px 214px" d="M{x} 212V198" stroke="{CREAM}" stroke-width="7" stroke-linecap="round"/>' for i, (x, g) in enumerate(((128, "gGold"), (210, "gOrange"), (292, "gRose"))))
    scene("week-17", f"""<rect x="62" y="34" width="296" height="222" rx="30" fill="{DEEP}"/><rect x="74" y="46" width="272" height="198" rx="21" fill="{PEACH}"/><path d="M96 256V272M324 256V272" stroke="{DEEP}" stroke-width="18" stroke-linecap="round"/>
<path d="M112 164A98 98 0 0 1 308 164Z" fill="{CREAM}" stroke="{DEEP}" stroke-width="8" stroke-linejoin="round"/><path d="M130 156A80 80 0 0 1 170 95" stroke="{GOLD}" stroke-width="13"/><path d="M178 90A80 80 0 0 1 242 90" stroke="{ORANGE}" stroke-width="13"/><path d="M250 95A80 80 0 0 1 290 156" stroke="{ROSE}" stroke-width="13"/>
<path class="nd" d="M210 160V94" stroke="{MAROON}" stroke-width="9" stroke-linecap="round"/><circle cx="210" cy="160" r="13" fill="{MAROON}"/>{knobs}""",
          """.nd{transform-origin:210px 160px;transform:rotate(38deg);animation:nd 9s ease-in-out infinite}@keyframes nd{0%,100%{transform:rotate(-30deg)}10%,24%{transform:rotate(-20deg)}36%,54%{transform:rotate(56deg)}68%,86%{transform:rotate(38deg)}}
.k0{transform:rotate(50deg);animation:k0 9s ease-in-out infinite}@keyframes k0{0%,100%{transform:rotate(-40deg)}10%,90%{transform:rotate(50deg)}}
.k1{transform:rotate(60deg);animation:k1 9s ease-in-out infinite}@keyframes k1{0%,24%,100%{transform:rotate(-50deg)}36%,90%{transform:rotate(60deg)}}
.k2{transform:rotate(30deg);animation:k2 9s ease-in-out infinite}@keyframes k2{0%,54%,100%{transform:rotate(-60deg)}68%,90%{transform:rotate(30deg)}}""", leaves=False)

    # 17.1: a jug and a glass of lemonade next to a tornado chart whose bars grow one after the other
    bars = "".join(f'<g class="tb" style="animation-delay:{i*.5:.1f}s"><rect x="{304-a}" y="{72+44*i}" width="{a}" height="28" rx="5" fill="url(#gOrange)"/><rect x="304" y="{72+44*i}" width="{b}" height="28" rx="5" fill="url(#gRose)"/></g>' for i, (a, b) in enumerate(((78, 78), (50, 50), (40, 24), (18, 18))))
    scene("lesson-17-1", f"""<rect x="208" y="44" width="192" height="214" rx="18" fill="{CREAM}"/>{bars}<path d="M304 58V244" stroke="{DEEP}" stroke-width="6" stroke-linecap="round"/>
<path d="M44 116L58 244Q60 256 72 256H146Q158 256 160 244L174 116Z" fill="{CREAM}" stroke="{DEEP}" stroke-width="7" stroke-linejoin="round"/><path class="lq" d="M50 156H168L159 240Q158 249 148 249H70Q60 249 59 240Z" fill="url(#gGold)"/>
<g class="float"><circle cx="86" cy="182" r="15" fill="{GOLD_L}" stroke="{CREAM}" stroke-width="5"/><circle cx="128" cy="206" r="12" fill="{GOLD_L}" stroke="{CREAM}" stroke-width="5"/></g>
<path d="M124 150L146 62L170 52" stroke="{ROSE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/><circle cx="52" cy="112" r="29" fill="{GOLD_L}" stroke="{DEEP}" stroke-width="6"/><path d="M52 92V132M32 112H72M38 98L66 126M66 98L38 126" stroke="{CREAM}" stroke-width="4" stroke-linecap="round"/>""",
          """.tb{transform-origin:304px 0;animation:tb 8s ease-out infinite both}@keyframes tb{0%{transform:scaleX(0)}10%,92%{transform:none}100%{transform:scaleX(0)}}""", leaves=False)

    # 17.2: a tangent board rocks on a hill: steep at the side, flat at the top
    scene("lesson-17-2", f"""<rect x="28" y="44" width="364" height="216" rx="24" fill="{CREAM}"/><path d="M52 236C120 236 140 118 210 118S300 236 368 236Z" fill="url(#gOrange)" stroke="{DEEP}" stroke-width="7" stroke-linejoin="round"/><path d="M46 240H374" stroke="{DEEP}" stroke-width="7" stroke-linecap="round"/>
<path d="M210 98V66" stroke="{GOLD}" stroke-width="6" stroke-linecap="round" stroke-dasharray="1 11"/>
<g class="tg"><path d="M-62 0H62" stroke="{MAROON}" stroke-width="11" stroke-linecap="round"/><circle r="14" fill="{GOLD_L}" stroke="{DEEP}" stroke-width="5"/></g>""",
          """.tg{transform:translate(210px,112px);animation:tg 9s ease-in-out infinite}@keyframes tg{0%,8%,100%{transform:translate(122px,190px) rotate(-54deg)}20%{transform:translate(158px,138px) rotate(-43deg)}36%,58%{transform:translate(210px,112px) rotate(0)}74%{transform:translate(262px,138px) rotate(43deg)}84%,90%{transform:translate(298px,190px) rotate(54deg)}}""", leaves=False)

    # 17.3: five glasses, each one filled a little differently every time
    glasses = "".join(f'<path d="M{x} 104L{x+7} 226Q{x+8} 234 {x+16} 234H{x+42}Q{x+50} 234 {x+51} 226L{x+58} 104Z" fill="{CREAM}"/><clipPath id="g{i}"><path d="M{x} 104L{x+7} 226Q{x+8} 234 {x+16} 234H{x+42}Q{x+50} 234 {x+51} 226L{x+58} 104Z"/></clipPath><g clip-path="url(#g{i})"><rect class="fl" style="animation-delay:{-1.7*i:.1f}s;animation-duration:{5+i*.7:.1f}s" x="{x}" y="{y}" width="58" height="140" fill="url(#{g})"/></g><path d="M{x} 104L{x+7} 226Q{x+8} 234 {x+16} 234H{x+42}Q{x+50} 234 {x+51} 226L{x+58} 104" stroke="{DEEP}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' for i, (x, y, g) in enumerate(((35, 170, "gGold"), (108, 142, "gOrange"), (181, 156, "gRose"), (254, 128, "gGold"), (327, 178, "gOrange"))))
    scene("lesson-17-3", f"""{glasses}<rect x="18" y="238" width="384" height="22" rx="11" fill="{DEEP}"/><path d="M26 158H394" stroke="{DEEP}" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 13"/>
<g class="float"><rect x="124" y="36" width="46" height="46" rx="11" fill="{CREAM}" stroke="{DEEP}" stroke-width="5" transform="rotate(-12 147 59)"/><g fill="{MAROON}"><circle cx="136" cy="51" r="5"/><circle cx="147" cy="59" r="5"/><circle cx="158" cy="67" r="5"/></g></g>
<g class="float b"><rect x="246" y="32" width="46" height="46" rx="11" fill="{CREAM}" stroke="{DEEP}" stroke-width="5" transform="rotate(14 269 55)"/><g fill="{MAROON}"><circle cx="260" cy="44" r="5"/><circle cx="278" cy="66" r="5"/><circle cx="279" cy="47" r="5"/><circle cx="259" cy="63" r="5"/></g></g>""",
          """.fl{animation:fl 6s ease-in-out infinite}@keyframes fl{0%,100%{transform:none}25%{transform:translateY(-22px)}60%{transform:translateY(24px)}80%{transform:translateY(-8px)}}""", leaves=False)

    # 17.4: a screen with a graph, a speaker with a pointer and the heads of the audience
    crowd = "".join(f'<g class="float {c}"><circle cx="{x}" cy="{y}" r="19" fill="{SKIN if i % 2 else SKIN_D}"/><path d="M{x-19} {y}A19 19 0 0 1 {x+19} {y}Q{x} {y-10} {x-19} {y}Z" fill="{DEEP}"/><path d="M{x-34} 276Q{x-34} {y+24} {x} {y+24}T{x+34} 276Z" fill="url(#{g})"/></g>' for i, (x, y, g, c) in enumerate(((66, 222, "gGold", ""), (146, 228, "gRose", "b"), (226, 222, "gOrange", "c"))))
    scene("lesson-17-4", f"""<rect x="34" y="34" width="244" height="156" rx="14" fill="{DEEP}"/><rect x="44" y="44" width="224" height="136" rx="8" fill="{CREAM}"/><path d="M66 62V160H250" stroke="{DEEP}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path class="gl" pathLength="1" d="M72 152L240 72" stroke="{MAROON}" stroke-width="7" stroke-linecap="round"/><g fill="{ORANGE}"><circle cx="100" cy="142" r="7"/><circle cx="142" cy="114" r="7"/><circle cx="184" cy="102" r="7"/><circle cx="222" cy="78" r="7"/></g>
<path d="M336 240V170" stroke="{MAROON}" stroke-width="58" stroke-linecap="round"/><path d="M336 152V132" stroke="{SKIN_D}" stroke-width="20" stroke-linecap="round"/><circle cx="336" cy="108" r="27" fill="{SKIN}"/><path d="M308 110Q304 74 338 76Q370 78 364 114Q356 92 336 94Q318 94 308 110Z" fill="{DEEP}"/>
<g class="arm"><path d="M320 172L280 158" stroke="{ROSE}" stroke-width="19" stroke-linecap="round"/><circle cx="276" cy="156" r="10" fill="{SKIN}"/><path d="M274 154L236 126" stroke="{GOLD_L}" stroke-width="6" stroke-linecap="round"/></g>{crowd}""",
          """.gl{stroke-dasharray:1;animation:gl 8s ease-in-out infinite both}@keyframes gl{0%,6%{stroke-dashoffset:1}40%,94%{stroke-dashoffset:0}100%{stroke-dashoffset:1}}
.arm{transform-origin:320px 172px;animation:am 4s ease-in-out infinite alternate}@keyframes am{from{transform:rotate(-7deg)}to{transform:rotate(12deg)}}""", leaves=False)

    # Practice quiz: a clipboard ticking off, and an alarm clock
    items = "".join(f'<rect x="122" y="{100+i*40}" width="24" height="24" rx="6" fill="#F6E3CF" stroke="{RUST}" stroke-width="2.5"/><rect x="158" y="{104+i*40}" width="{w}" height="7" rx="3.5" fill="#EBD6BE"/><rect x="158" y="{116+i*40}" width="{w-24}" height="7" rx="3.5" fill="#F3E3D0"/>'
                    f'<path class="tk" style="animation-delay:{i*.8:.1f}s" pathLength="1" d="M{127} {112+i*40}l6 7l12 -16" stroke="{MAROON}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>' for i, w in enumerate((84, 70, 88, 62)))
    scene("quiz", f"""<rect x="96" y="58" width="180" height="210" rx="16" fill="url(#gFrame)"/><rect x="108" y="76" width="156" height="182" rx="8" fill="{CREAM}"/>
<rect x="150" y="46" width="72" height="30" rx="9" fill="{DEEP}"/>{items}
<g transform="translate(312 212)"><g class="bell"><path d="M-34 -36Q-52 -30 -48 -12M34 -36Q52 -30 48 -12" stroke="{GOLD_L}" stroke-width="13" stroke-linecap="round"/></g><path d="M-26 38L-36 54M26 38L36 54" stroke="{DEEP}" stroke-width="9" stroke-linecap="round"/>
<circle r="46" fill="{ORANGE}"/><circle r="35" fill="{CREAM}"/><path d="M0 -28v6M0 22v6M-28 0h6M22 0h6" stroke="{RUST}" stroke-width="3.5"/><path d="M0 0L-12 -8" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path class="hand" d="M0 0V-22" stroke="{MAROON}" stroke-width="4" stroke-linecap="round"/><circle r="4.5" fill="{INK}"/></g>""",
          """.tk{stroke-dasharray:1;animation:tk 8s ease-out infinite backwards}@keyframes tk{0%{stroke-dashoffset:1;opacity:0}1%{opacity:1}6%,92%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
.hand{animation:hd 12s linear infinite}@keyframes hd{to{transform:rotate(360deg)}}
.bell{animation:be 6s infinite}@keyframes be{0%,88%,100%{transform:none}90%,94%,98%{transform:rotate(5deg)}92%,96%{transform:rotate(-5deg)}}""")


def cloud():
    for name, fill in (("cloud", "#FFFFFF"),):
        with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 150 22" width="150" height="22"><path fill="{fill}" fill-opacity=".22" d="M0 22C4 8 14 2 30 3C42 4 48 9 54 13C64 1 84 -4 102 4C110 7 114 12 117 16C126 13 142 14 150 22Z"/></svg>\n')


# ---------- line icons (24 grid) ----------
ICONS = {
    "books": "M4 4h4v16H4zM8 4h4v16H8zM13.300 5.200l3.900-1l4 15.400l-3.900 1zM4 8h8M4 16h8M14.300 9l3.900-1",
    "video": "M3 5h18v14H3zM10 9v6l5-3z",
    "check": "M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18M8 12.300l3 3l5.500-6",
    "code": "M3 4h18v16H3zM3 8h18M9.500 11.500L7 14l2.500 2.500M14.500 11.500L17 14l-2.500 2.500",
    "quiz": "M6 5H5v16h14V5h-1M9 3h6v4H9zM8.500 12l1.300 1.300L12 11M14 12.200h2.500M8.500 17l1.300 1.300L12 16M14 17.200h2.500",
    "ai": "M12 6V3M6 6h12v10H6zM9.500 10v2M14.500 10v2M3 10v3M21 10v3M9 20l3-4l3 4",
    "slides": "M3 4h18M4.500 4v11h15V4M12 15v3M8.500 21l3.500-3l3.500 3M8 11.500l2.700-3l2.300 2l3-3.500",
    "clock": "M12 5a8 8 0 1 0 0 16a8 8 0 0 0 0-16M12 9v4l2.700 1.700M4 6.500L7 3.700M20 6.500l-3-2.800",
    "open": "M12 6.500C9.500 4.700 6.500 4.300 3 4.500v14c3.500-.2 6.500.2 9 2c2.500-1.800 5.500-2.200 9-2v-14c-3.500-.2-6.500.2-9 2zM12 6.500v14",
    "compass": "M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18M15.700 8.300l-2.200 5.200l-5.200 2.200l2.200-5.200z",
    "sets": "M9 6a6 6 0 1 0 0 12a6 6 0 0 0 0-12M15 6a6 6 0 1 0 0 12a6 6 0 0 0 0-12",
    "vector": "M4 3v17h17M4 20L17 8M12.500 7.500L17.500 7.500L17.500 12.500",
    "calculus": "M4 3v17h17M5 18C9 18 10 7 13 7s3.500 5 6.500 8M7.500 7h11",
    "dice": "M4 4h16v16H4zM7.8 8.5a.7 .7 0 1 0 1.4 0a.7 .7 0 1 0-1.4 0M14.8 8.5a.7 .7 0 1 0 1.4 0a.7 .7 0 1 0-1.4 0M11.3 12a.7 .7 0 1 0 1.4 0a.7 .7 0 1 0-1.4 0M7.8 15.5a.7 .7 0 1 0 1.4 0a.7 .7 0 1 0-1.4 0M14.8 15.5a.7 .7 0 1 0 1.4 0a.7 .7 0 1 0-1.4 0",
    "bell": "M3 19h18M3.500 18C8 18 9 5 12 5s4 13 8.500 13M12 9v10",
    "numeric": "M3 12h18M7 9v6M17 9v6M12 5v2M12 17v2M12 10.500a1.500 1.500 0 1 0 0 3a1.500 1.500 0 0 0 0-3",
    "cycle": "M19.500 9A8 8 0 0 0 5.500 7.500M4.500 15a8 8 0 0 0 14 1.500M5 3.500v4.300h4.300M19 20.500v-4.300h-4.300",
    "balance": "M12 4v16M8 20h8M5 7l7-1.500l7 1.500M5 7l-3 7h6zM19 7l-3 7h6zM2 14a3 2.500 0 0 0 6 0M16 14a3 2.500 0 0 0 6 0",
    "sigma": "M17.500 8V4.500H6.500L13 12l-6.500 7.500h11V16",
    "function": "M4 3v17h17M5 17.500C12 17 16 13 18 4",
    "angle": "M4 19L18 5M12.500 5H18V10.500M4 19H21M17.500 15.500L21 19l-3.500 3.500M11 19a7 7 0 0 0-2-5",
    "matrix": "M7 4H4v16h3M17 4h3v16h-3M9 9v.01M15 9v.01M9 15v.01M15 15v.01M12 12v.01",
    "transform": "M3 14h7v7H3zM12 21l3-9h7l-3 9zM8 9.500C8 5 11 3.500 15 4.500M12.700 2.500L15.300 4.600L13 7",
    "area": "M3 20h12l6-13H9zM7 11.500l-4 8.500M9 20l6-13M6 13.500h12",
    "undo": "M4 9h10a5.500 5.500 0 0 1 0 11H8M8 4.500L3.500 9L8 13.500",
    "eigen": "M4 20L19 5M13 5h6v6M4 20l6-2.500M4 20l2.500-6M9.500 8.500l-1-1M15.500 14.500l1 1",
    "limit": "M3 12h6M6.500 9L9.500 12L6.500 15M21 12h-6M17.500 9L14.500 12L17.500 15M12 4v3M12 17v3M12 11.990v.02",
    "tangent": "M4 5Q9 27 20 7M6 20.500L21 12M12.500 16.800v.02",
    "rules": "M5 3h14v18H5zM8.500 8h3M10 6.500v3M14 8h2M8.500 13.500l2.500 2.500M11 13.500L8.500 16M14 13.500h2M14 16h2",
    "chain": "M10 14a4 4 0 0 1 0-5.700l2.500-2.500a4 4 0 0 1 5.700 5.700L16.500 13M14 10a4 4 0 0 1 0 5.700l-2.500 2.500a4 4 0 0 1-5.700-5.700L7.500 11",
    "partial": "M7 4v16M12 4v16M17 4v16M4.500 14h5M9.500 9h5M14.500 9h5",
    "gradient": "M3 19C9 19 15 14 16 4M8 21C14 20.500 20 16 21 9M7 12L4 5M4 5l-.5 4M4 5l3.800 1.500",
    "peak": "M3 18C7 18 6 6 10 6S13 17 17 17S20 12 21 9M7 3.500h6M14 20h6",
    "saddle": "M3 6Q12 19 21 6M3 6v9Q12 23 21 15V6M12 10.500a1.800 1.800 0 1 0 0-3.600a1.800 1.800 0 0 0 0 3.600",
    "bars": "M3 20.500h18M4.500 20.500v-5h4v5M8.500 20.500v-9h4v9M12.500 20.500V7.500h4v13M16.500 20.500V4.500h3.500v16",
    "integral": "M15.500 4.500C13 2.500 11.500 4 11.500 8v8c0 4-1.500 5.500-4 3.500M16 9.500h4M18 7.500v4M3.500 14.500h4",
    "accumulate": "M4 10v8a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3v-8M4 15.500q2-1.500 4 0t4 0t4 0t4 0M12 3v8M9 8.500l3 3l3-3",
    "between": "M3 18C8 18 9 11 21 12M3 13C7 5 13 4 21 5M7 16.500V8M12 13V5M17 11.800V4.800",
    "lock": "M6 11h12v9.500H6zM8.500 11V7.500a3.500 3.500 0 0 1 7 0V11M12 14.500v2.500",
    "tree": "M4 12L11 6.500M4 12L11 17.500M11 6.500L19 4M11 6.500L19 9M11 17.500L19 15M11 17.500L19 20M4 12v.01M19 4v.01M19 9v.01M19 15v.01M19 20v.01",
    "given": "M3 4.500h18l-7 8.500v6.500l-4 1.500v-8zM7.500 8.500h9",
    "bayes": "M4 8h13M13.500 4.500L17 8l-3.500 3.500M20 16H7M10.500 12.500L7 16l3.500 3.500",
    "tonumber": "M6 8.500a3.500 3.500 0 1 0 .01 0M11.500 12h4M13.500 9.500l2.500 2.500l-2.500 2.500M18 9q.3-2 2-2q1.800 0 1.800 1.900q0 1.600-3.800 7.600h4",
    "tries": "M5 5a2.500 2.500 0 1 0 .01 0M12 5a2.500 2.500 0 1 0 .01 0M19 5a2.500 2.500 0 1 0 .01 0M4 20h16M7 20v-4M12 20v-7M17 20v-3",
    "sample": "M10 4a6 6 0 1 0 .01 0M14.500 14.500L20 20M8 9v.01M12 8.500v.01M10 12v.01",
    "settle": "M3 12h18M3 19L5.500 5L8 17L10.500 8.500L13 14L15.500 11L18 12.500L21 12",
    "interval": "M4 12h16M4 7.500v9M20 7.500v9M12 9.500a2.500 2.500 0 1 0 .01 0",
    "whisker": "M4 4v16h16M9 8v8M7.500 8h3M7.500 16h3M16 5.500v7M14.500 5.500h3M14.500 12.500h3M9 12v.01M16 9v.01",
    "scales": "M12 4v16M8 20h8M5 7l14-1.500M5 7L2.500 14h5zM19 5.500L16.500 12.500h5zM2.500 14q2.500 2.500 5 0M16.500 12.500q2.500 2.500 5 0",
    "alarm": "M6 17V11a6 6 0 0 1 12 0v6zM4 17h16M10 20.500h4M12 5V3M4.500 4.500L3 6.500M19.500 4.500L21 6.500",
    "binary": "M4 5h5v6H4zM15 5l2-1v7M4 14l2-1v7M12 14h5v6h-5z",
    "cutoff": "M12 4a8 8 0 1 0 8 8M12 7.500V12l3 2M15.500 3.500l5 5M20.500 3.500l-5 5",
    "halve": "M3 6h18M3 4v4M21 4v4M3 12h9M3 10v4M12 10v4M7.500 18H12M7.500 16v4M12 16v4",
    "newton": "M3 19h18M4 18C12 17 17 12 20 4M18.500 8L10 19M18.500 8v11",
    "stepsize": "M3 20L21 6M7.500 16.500v4M16.500 9.500v11M7.500 20.500h9M7.500 14.700v.02M16.500 7.700v.02",
    "trapezoid": "M3 20.500h18M4.500 20.500V13L10 7.500V20.500M10 7.500L15 9.500V20.500M15 9.500L19.500 5V20.500",
    "parabola": "M3 20.500h18M4 20.500V12Q12 -1 20 12V20.500M12 5.500v15",
    "raindrops": "M4 4h16v16H4zM4 4A16 16 0 0 1 20 20M8 9.500v.02M8 15.500v.02M12 13v.02M14 17v.02M16.500 7.500v.02",
    "sheet": "M6 3.500h9l4 4v13H6zM15 3.500v4h4M9.500 12h6M9.500 16h6",
    "steps": "M3 20.500h18M4.500 18v.02M8 13.500v.02M11.500 10.500v.02M15 8.700v.02M18.500 7.700v.02M3 6h18",
    "markov": "M7 8.500a3.500 3.500 0 1 0 .01 0M17 8.500a3.500 3.500 0 1 0 .01 0M8 6Q12 2.500 16 6M16 18Q12 21.500 8 18M14 5.900l2 .1l.2-2M10 18.100l-2-.1l-.2 2",
    "tornado": "M3 5h18M5.500 9.500h13M8 14h7M10.500 18.500h3M12 2.500v19",
    "flag": "M6 21V4M6 5c4-2.500 7 2 12 0v8c-5 2-8-2.500-12 0",
}


def icons():
    for name, d in ICONS.items():
        with open(os.path.join(OUT, "icons", name + ".svg"), "w", encoding="utf-8") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="{MAROON}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="{d}"/></svg>\n')


if __name__ == "__main__":
    for folder in ("icons", "still"):
        os.makedirs(os.path.join(OUT, folder), exist_ok=True)
    hero(); robot(); explorer(); scenes(); cloud(); icons()
    print("Wrote", len(ICONS), "icons and", len([f for f in os.listdir(OUT) if f.endswith(".svg")]), "illustrations to assets/img")
