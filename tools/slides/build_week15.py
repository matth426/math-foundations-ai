"""Build the four Week 15 lesson decks (Topic 7, part 2: derivatives, integrals and Monte Carlo).

    python tools/slides/build_week15.py

Writes weeks/week-15/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 13-16 minutes.
"""
import math
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pptx.dml.color import RGBColor  # noqa: E402

from beamer_theme import GOLD, INK, MAROON, MUTED, ORANGE_INK, Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-15" / "slides"
TOPIC = "Week 15 · Numerical Methods"
GOLD_FILL = RGBColor(0xEB, 0xDD, 0xB0)
ORANGE_FILL = RGBColor(0xF3, 0xCF, 0xB2)
PLAIN_FILL = RGBColor(0xF8, 0xF2, 0xE7)
RULE = RGBColor(0xE7, 0xDE, 0xD0)


def trapezoids(f, a, b, n):
    """Alternately shaded trapezoids under f."""
    d = (b - a) / n
    return [([(a + i * d, 0), (a + i * d, f(a + i * d)), (a + i * d + d, f(a + i * d + d)), (a + i * d + d, 0)],
             GOLD_FILL if i % 2 else ORANGE_FILL) for i in range(n)]


def parabola(x, y):
    """The parabola through three points with equal distances."""
    d = x[1] - x[0]
    return lambda t: y[1] + (t - x[1]) / d * (y[2] - y[0]) / 2 + ((t - x[1]) / d) ** 2 * (y[2] - 2 * y[1] + y[0]) / 2


# ------------------------------------------------------------------ Lesson 15.1
def lesson_15_1():
    d = Deck(COURSE, "Numerical differentiation", "Week 15 · Lesson 15.1")
    secs = ["Three differences", "How large is the error?", "The best step", "Data and code"]

    d.title_slide("Numerical differentiation", TOPIC, notes="""
[0:00–0:40] Welcome to Week 15. Last week, you solved equations without a formula. This week, we do the same for slopes and areas, and at the end, we let chance do the work. We start with slopes. What do you do if you need a derivative, but you have no formula? You need only two numbers.""")

    d.outline(secs, notes="""
[0:40–0:55] Four parts: three simple formulas, their errors, the best step, and what this is good for with data and with code.""")

    d.frame("A slope without a formula", [
        ("bullets", [
            "The rules from Lesson 6.3 need a formula.",
            "A **table**: the position of a bike, measured every second.",
            "A **program**: it computes f(x) in a thousand lines of code.",
            "In both cases, you can ask for **values** of f, and nothing more.",
        ], 24),
    ], notes="""
[0:55–1:50] In Week 6, you learned the rules: power rule, product rule, chain rule. But they all need a formula.
Often you don't have one. Maybe you have a table, like the position of a bike every second. Or you have a big program that computes something in a thousand lines. You can ask for values, but you can't use the power rule on a table. So we go back to the beginning: what is a derivative?""")

    def cube(x):
        return x ** 3 / 4 + 0.5

    slope = 3 * 1.6 ** 2 / 4
    left, right = cube(0.9), cube(2.3)
    sec = (right - left) / 1.4
    d.frame("Back to the secant line", [
        ("cols", [
            ("eq", r"f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}", "f′(x) = lim (f(x+h) − f(x))/h", 24),
            ("bullets", [
                "A computer cannot take a limit.",
                "So choose a small **step** h, and take the slope of the secant line.",
                "The error is a **truncation error**.",
            ], 22),
        ], [
            ("plot", 4.4, dict(x=(-0.2, 3.1), y=(-1, 6.6), axes=False, curves=[(cube, 0, 2.88, MAROON)],
                               paths=[([(0, 0), (3, 0)], MUTED, 1.5), ([(0.7, cube(1.6) - 0.9 * slope), (2.9, cube(1.6) + 1.3 * slope)], INK, 2), ([(0.5, left - 0.4 * sec), (2.75, right + 0.45 * sec)], ORANGE_INK, 3)],
                               dashes=[((0.9, 0), (0.9, left)), ((2.3, 0), (2.3, right)), ((1.6, 0), (1.6, cube(1.6)))], points=[(0.9, left, "", "above"), (1.6, cube(1.6), "", "above"), (2.3, right, "", "above")],
                               labels=[(0.9, -0.45, "x − h", INK), (1.6, -0.45, "x", INK), (2.3, -0.45, "x + h", INK)], aspect=1.25)),
        ]),
    ], section=secs[0], notes="""
[1:50–3:00] The derivative is a limit of slopes of secant lines. The computer can't take the limit, because that would need infinitely many steps. So we stop early. We choose a small step h, and we take the slope of the secant line.
Do you remember the name of this error? You stop an infinite process, so it's a truncation error.
Look at the picture. The black line is the true tangent. The orange line goes through a point on the left and a point on the right. They're almost parallel.""")

    d.frame("Three difference formulas", [
        ("table", ["Name", "Looks", "Uses"], [
            ["forward", "to the right", "x and x + h"],
            ["backward", "to the left", "x − h and x"],
            ["central", "to both sides", "x − h and x + h"],
        ], [3, 4, 5]),
        ("eq", r"\text{forward: } \frac{f(x + h) - f(x)}{h} \qquad \text{backward: } \frac{f(x) - f(x - h)}{h}", "forward: (f(x+h) − f(x))/h, backward: (f(x) − f(x−h))/h", 25),
        ("eq", r"\text{central: } \frac{f(x + h) - f(x - h)}{2h}", "central: (f(x+h) − f(x−h))/(2h)", 27),
    ], section=secs[0], notes="""
[3:00–4:00] There are three versions. The forward difference uses your point and the neighbor on the right. The backward difference uses the neighbor on the left. And the central difference uses both neighbors, and not even the point itself.
Be careful with the last one: the two neighbors are 2h apart, so you divide by 2h. That's the most common mistake.""")

    d.frame("Worked example: three answers for one slope", [
        ("text", "f(x) = x³ at x = 2 with h = 0.1. The exact slope is 3 · 2² = **12**.", 22),
        ("table", ["Difference", "Computation", "Result", "Error"], [
            ["forward", "(9.261 − 8) / 0.1", "12.61", "0.61"],
            ["backward", "(8 − 6.859) / 0.1", "11.41", "0.59"],
            ["central", "(9.261 − 6.859) / 0.2", "12.01", "0.01"],
        ], [3, 4.6, 2.2, 2.2]),
        ("text", "The central difference also needs only two values, but its error is about **60 times** smaller.", 22),
    ], section=secs[0], notes="""
[4:00–5:20] Take x cubed at 2. The exact slope is 12. With h equal to 0.1, we need three values: 1.9 cubed is 6.859, 2 cubed is 8, and 2.1 cubed is 9.261.
Forward: 9.261 minus 8, divided by 0.1. That's 12.61. Backward: 11.41. And central: 9.261 minus 6.859, divided by 0.2. That's 12.01.
Look at the errors! The central difference uses only two values, like the others. But it's 60 times better. Why?""")

    d.frame("Why the central difference wins", [
        ("text", "Multiply out (x + h)³ and (x − h)³:", 22),
        ("eq", r"\text{forward: } 3x^2 + 3xh + h^2 \qquad \text{central: } 3x^2 + h^2", "forward: 3x² + 3xh + h², central: 3x² + h²", 27),
        ("block", "block", "For a smooth function and a small h", [
            ("eq", r"\text{forward error} \approx \frac{h}{2} \cdot f''(x) \qquad \text{central error} \approx \frac{h^2}{6} \cdot f^{\prime\prime\prime}(x)", "forward ≈ (h/2)·f″(x), central ≈ (h²/6)·f‴(x)", 24),
        ], 21),
        ("text", "Half the step: **half** the forward error, but **a quarter** of the central error.", 22),
    ], section=secs[1], notes="""
[5:20–6:50] The forward difference was too large, and the backward difference was too small. The central one is the average of both, so most of the error cancels.
You can see it with algebra. For x cubed, the forward difference gives 3 x squared, which is right, plus 3xh, plus h squared. In the central difference, the part with h is gone. Only h squared is left. And the square of a small number is very small.
That's true for almost every smooth function. If you make the step half as large, the forward error becomes half as large. The central error becomes four times smaller.""")

    d.frame("Smaller is not always better", [
        ("text", "The slope of eˣ at x = 1. The exact value is e = 2.71828…", 22),
        ("table", ["h", "Error, forward", "Error, central"], [
            ["10⁻¹", "0.14", "0.0045"],
            ["10⁻⁵", "0.000014", "0.00000000006"],
            ["10⁻⁸", "0.000000007", "0.000000007"],
            ["10⁻¹²", "0.0004", "0.0002"],
            ["10⁻¹⁵", "0.39", "0.17"],
        ], [2.4, 4.6, 4.8]),
        ("text", "With h = 10⁻¹⁵, the computer says that the slope is about **3.1**.", 22),
    ], section=secs[2], notes="""
[6:50–8:00] So let's take a tiny step, and everything is perfect, right? Let's try. The function is e to the x, and the exact slope at 1 is e.
With smaller steps, the errors fall. Great. But look at the last rows. With 10 to the minus 12, it's bad again. And with 10 to the minus 15, the computer says 3.1. That's worse than with the big step at the beginning! What happened?""")

    e = math.e
    fwd = [(-k / 2, math.log10(abs((math.exp(1 + 10 ** (-k / 2)) - e) / 10 ** (-k / 2) - e))) for k in range(2, 31)]
    cen = [(-k / 2, math.log10(abs((math.exp(1 + 10 ** (-k / 2)) - math.exp(1 - 10 ** (-k / 2))) / (2 * 10 ** (-k / 2)) - e))) for k in range(2, 31)]
    d.frame("A valley with two walls", [
        ("cols", [
            ("bullets", [
                "**Right wall:** the step is too large. Truncation.",
                "**Left wall:** f(x + h) and f(x) are almost equal. Their digits **cancel** (Lesson 14.2).",
                "Good steps: **10⁻⁸** for forward, **10⁻⁵** for central.",
            ], 22),
        ], [
            ("plot", 4.4, dict(x=(-17.6, 0), y=(-14.2, 1), axes=False, paths=[([(-15.6, k), (-0.4, k)], RULE, 1) for k in (0, -4, -8, -12)] + [(fwd, GOLD, 3), (cen, MAROON, 3)],
                               labels=[(-16.6, 0, "1", INK), (-16.6, -4, "10⁻⁴", INK), (-16.6, -8, "10⁻⁸", INK), (-16.6, -12, "10⁻¹²", INK), (-15, -13.4, "10⁻¹⁵", INK), (-10, -13.4, "10⁻¹⁰", INK), (-5, -13.4, "10⁻⁵", INK), (-1.2, -13.4, "10⁻¹", INK), (-5.6, -2.7, "forward", ORANGE_INK), (-2, -8.4, "central", MAROON)], aspect=1.3)),
        ]),
    ], section=secs[2], notes="""
[8:00–9:20] Here's the full picture. The step is at the bottom, and the error goes up. It's a valley. On the right side, the step is too large. That's truncation. On the left side, the step is too small. The two function values are almost equal, so their first digits cancel, and only rounded digits are left. Then you divide by a tiny number, and the small error becomes huge. That's round-off.
So the best step is in the middle. For the forward difference, take 10 to the minus 8. For the central difference, 10 to the minus 5. On the lesson page, you can walk through this valley yourself.""")

    d.frame("Slopes from a table", [
        ("table", ["Time (s)", "0", "1", "2", "3", "4"], [["Position (m)", "0", "3", "8", "15", "22"], ["Speed (m/s)", "3", "4", "6", "7", "7"]], [3.6, 1.6, 1.6, 1.6, 1.6, 1.6]),
        ("bullets", [
            "In the middle: **central**. At 2 seconds: (15 − 3) / 2 = 6 m/s.",
            "At the start: **forward**, (3 − 0) / 1 = 3. At the end: **backward**, (22 − 15) / 1 = 7.",
            "In NumPy: np.gradient(position, time).",
            "Noisy data? Take a **wider** step. A small step makes the noise larger.",
        ], 22),
    ], section=secs[3], notes="""
[9:20–10:50] With a table, you can't choose the step. You take the neighbors you have. How fast is the bike at 2 seconds? One second before, it was at 3 meters. One second later, at 15 meters. That's 12 meters in 2 seconds, so 6 meters per second.
At the start, there's nothing on the left, so use the forward difference. At the end, use the backward difference. NumPy does exactly this with one command, np.gradient.
One warning: real data are noisy. If you divide a noisy difference by a small step, the noise becomes larger. So don't use steps that are too small here, either.""")

    d.frame("AI connection: test the code before you trust it", [
        ("text", "A program claims: for f(x, y) = x²y, the gradient at (2, 3) is (4, 4).", 22),
        ("eq", r"\frac{f(2.01, 3) - f(1.99, 3)}{0.02} = 12 \qquad \frac{f(2, 3.01) - f(2, 2.99)}{0.02} = 4", "x: 12, y: 4", 26),
        ("bullets", [
            "The first part is **wrong**. The code has 2x, but the right formula is 2xy.",
            "This test is called a **gradient check**.",
            "A model with a million weights needs two million values for one gradient. So we use the differences only to **test** the formulas.",
        ], 22),
    ], section=secs[3], notes="""
[10:50–12:30] Now, where do AI programmers use this? AI programs compute partial derivatives with formulas. If there's a mistake in such a formula, the program still runs. It just learns badly, and nobody knows why.
So you test it. Here, a program says the gradient is 4, 4. We check with central differences, one input at a time. For x, we get 12. For y, we get 4. So the first formula is wrong! Somebody wrote 2x and forgot the y.
Why don't we always use differences? Because you need two function values for every weight. With a million weights, that's far too slow. So the formulas do the work, and the differences test them.""")

    d.frame("Numerical derivatives in Python", [
        ("code", "def f(x):\n    return x**3\n\nx, h = 2, 1e-5\nprint(round((f(x + h) - f(x)) / h, 8))\nprint(round((f(x + h) - f(x - h)) / (2 * h), 8))", "12.00006\n12.0"),
        ("text", "The same small step, but the central difference gives many more correct digits.", 22),
    ], section=secs[3], notes="""
[12:30–13:20] In Python, it's one line. The first line that we print is the forward difference: 12.00006. The second is the central difference, and with 8 decimals, we see exactly 12. Don't forget the brackets around 2 times h.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: the slope of sin x at 1.",
        ], 20),
        ("bullets", [
            "Two function values give you a slope. The central difference is the best choice.",
            "A large step gives truncation. A tiny step gives round-off.",
            "Good step for the central difference: 10⁻⁵.",
        ], 20),
    ], notes="""
[13:20–14:00] Your turn. Do the check questions, run the tutorial, and find the bug in the gradient.
Slopes are done. In the next lesson, we compute areas without an antiderivative.""")
    return d


# ------------------------------------------------------------------ Lesson 15.2
def lesson_15_2():
    d = Deck(COURSE, "The trapezoidal rule", "Week 15 · Lesson 15.2")
    secs = ["From rectangles to trapezoids", "How large is the error?", "Areas from a table"]

    d.title_slide("The trapezoidal rule", TOPIC, notes="""
[0:00–0:35] In Week 8, you computed areas with an antiderivative. That's beautiful when it works. But most of the time, it doesn't. In this lesson, you get a method that always gives you a good number.""")

    d.outline(secs, notes="""
[0:35–0:50] Three parts: the idea, the error, and the best use of this rule: areas from a table of measured values.""")

    d.frame("When the fundamental theorem does not help", [
        ("eq", r"\int_a^b f(x)\,dx = F(b) - F(a)", "∫ f(x) dx = F(b) − F(a)", 28),
        ("bullets", [
            "**No simple formula for F.** The famous example is the bell shape:",
        ], 23),
        ("eq", r"\int_0^1 e^{-x^2}\,dx = \text{?}", "∫₀¹ e^(−x²) dx = ?", 28),
        ("bullets", [
            "**No formula for f.** You have only measured values.",
        ], 23),
    ], notes="""
[0:50–2:00] The fundamental theorem says: find an antiderivative, put in the two ends, and subtract. There are two problems.
First, some functions have no simple antiderivative. The most famous one is e to the minus x squared. It looks harmless, and it's the bell shape behind the Normal distribution. But nobody can write its antiderivative with the functions you know. Not because it's difficult. There is no such formula.
Second, maybe you have only measured values, and no formula at all.""")

    d.frame("Join the ends with a straight line", [
        ("cols", [
            ("bullets", [
                "A rectangle has a flat top. It does not follow the curve.",
                "So join the two ends of each strip: a **trapezoid**.",
                "Its area is the width times the **average** of the two heights.",
            ], 23),
            ("eq", r"\Delta x \cdot \frac{f(x_0) + f(x_1)}{2}", "Δx · (f(x₀) + f(x₁))/2", 27),
        ], [
            ("plot", 4.3, dict(x=(-0.2, 2.3), y=(-0.6, 4.4), axes=False, polys=trapezoids(lambda x: x * x, 0, 2, 4), curves=[(lambda x: x * x, 0, 2.08, MAROON)], paths=[([(-0.1, 0), (2.2, 0)], MUTED, 1.5), ([(i / 2, i * i / 4) for i in range(5)], ORANGE_INK, 2.5)],
                               points=[(i / 2, i * i / 4, "", "above") for i in range(5)], labels=[(i / 2, -0.32, t, INK) for i, t in enumerate(("0", "0.5", "1", "1.5", "2"))], aspect=1.2)),
        ]),
    ], section=secs[0], notes="""
[2:00–3:10] In Week 8, we used rectangles. A rectangle has a flat top, so it either misses a piece or takes too much.
Here's a better idea. Take the two points of the curve at the ends of the strip, and join them with a straight line. Now each strip is a trapezoid. Its area is the width times the average of the two heights. You can see it in the picture: the orange lines are very close to the curve, and we have only 4 strips.""")

    d.frame("The trapezoidal rule", [
        ("block", "block", "n strips with the width Δx = (b − a)/n", [
            ("eq", r"T_n = \Delta x \left( \frac{f(x_0)}{2} + f(x_1) + f(x_2) + \ldots + f(x_{n-1}) + \frac{f(x_n)}{2} \right)", "Tₙ = Δx (f(x₀)/2 + f(x₁) + … + f(xₙ₋₁) + f(xₙ)/2)", 25),
        ], 22),
        ("bullets", [
            "A height in the middle belongs to **two** strips. It counts fully.",
            "The first and the last height belong to **one** strip. They count half.",
            "It is also the average of the left sum and the right sum.",
        ], 23),
    ], section=secs[0], notes="""
[3:10–4:20] Now add all the trapezoids. Every height in the middle is the right end of one strip and the left end of the next one. So it appears twice, each time with one half. Together, it counts fully. Only the first and the last height belong to one strip, so they count half.
That's the whole rule: add all heights, but take only half of the first and the last one. Then multiply by the width.""")

    d.frame("Worked example: four strips", [
        ("table", ["x", "0", "0.5", "1", "1.5", "2"], [["x²", "0", "0.25", "1", "2.25", "4"]], [2, 2, 2, 2, 2, 2]),
        ("eq", r"T_4 = 0.5 \left( \frac{0}{2} + 0.25 + 1 + 2.25 + \frac{4}{2} \right) = 0.5 \cdot 5.5 = 2.75", "T₄ = 0.5 · 5.5 = 2.75", 26),
        ("bullets", [
            "Exact value: 8/3 ≈ 2.667. The error is about 3%.",
            "The left sum gives 1.75, and the right sum gives 3.75.",
        ], 23),
    ], section=secs[0], notes="""
[4:20–5:30] Let's do it: x squared from 0 to 2, with 4 strips. The width is 0.5. The heights are 0, 0.25, 1, 2.25 and 4.
Half of 0 is 0. Then 0.25, plus 1, plus 2.25, plus half of 4, which is 2. That's 5.5. Times 0.5 is 2.75.
The exact value is 2.667. So we're wrong by 3 percent. With the left rectangles, you'd get 1.75. That's much worse, and it's the same amount of work.""")

    d.frame("How large is the error?", [
        ("block", "block", "Theorem: the error is at most", [
            ("eq", r"\frac{(b - a)^3}{12 n^2} \cdot K \qquad K = \text{largest value of } \lvert f''(x) \rvert", "(b − a)³/(12n²) · K, K = largest |f″(x)|", 25),
        ], 22),
        ("bullets", [
            "f″ says how strongly the curve **bends**. For a straight line, the rule is exact.",
            "Bends upward: the result is too large. Bends downward: too small.",
            "**Twice as many strips: a quarter of the error.**",
        ], 23),
    ], section=secs[1], notes="""
[5:30–6:50] How large can the error be? There's a theorem. The most important part is the second derivative. It tells you how strongly the curve bends. A straight line doesn't bend, so the rule is exact. A curve that bends upward, like x squared, lies below the orange lines, so your result is too large. If it bends downward, the result is too small.
And look at n squared. If you take twice as many strips, the error becomes four times smaller.""")

    d.frame("Worked example: how many strips?", [
        ("text", "You want the area under the bell shape from 0 to 1 with an error below 0.0001. Here K = 2.", 22),
        ("eq", r"\frac{1^3}{12 n^2} \cdot 2 < 0.0001 \qquad n^2 > 1666.7 \qquad n > 40.8", "2/(12n²) < 0.0001, n > 40.8", 26),
        ("text", "So **41 strips** are enough. You know this before you start.", 23),
        ("code", "import numpy as np\nx = np.linspace(0, 1, 42)      # 41 strips, 42 ends\ny = np.exp(-x**2)\nprint(round((y.sum() - (y[0] + y[-1]) / 2) / 41, 5))", "0.74679"),
    ], section=secs[1], notes="""
[6:50–8:10] Back to the bell shape. You want an error below 0.0001. For this function, the second derivative is at most 2. Put everything into the formula and solve for n: you need more than 40.8 strips. So take 41.
In Python, that's three lines. Remember: 41 strips have 42 ends. The answer is 0.74679. The true value is 0.74682. So the theorem kept its promise.""")

    d.frame("Midpoints: a good friend", [
        ("table", ["n", "Error of trapezoids", "Error of midpoints"], [
            ["2", "+0.3333", "−0.1667"],
            ["4", "+0.0833", "−0.0417"],
            ["8", "+0.0208", "−0.0104"],
        ], [2, 5, 5]),
        ("bullets", [
            "The midpoint error is about **half** as large.",
            "It has the **opposite sign**.",
            "In the next lesson, we mix both, and the errors cancel.",
        ], 23),
    ], section=secs[1], notes="""
[8:10–9:00] Do you remember the midpoint sum from Week 8? Let's compare. Look at the numbers for a moment. What do you notice?
The midpoint error is half as large. And it has the other sign. One rule is too large, the other one is too small. That's a wonderful gift. We'll use it in the next lesson.""")

    speed = [0, 4, 6, 5, 0]
    bars = [([(10 * i, 0), (10 * i, speed[i]), (10 * i + 10, speed[i + 1]), (10 * i + 10, 0)], GOLD_FILL if i % 2 else ORANGE_FILL) for i in range(4)]
    d.frame("How far did you ride?", [
        ("cols", [
            ("table", ["Time (s)", "Speed (m/s)"], [["0", "0"], ["10", "4"], ["20", "6"], ["30", "5"], ["40", "0"]], [3, 3]),
        ], [
            ("plot", 3.3, dict(x=(-4, 44), y=(-1.2, 7), axes=False, polys=bars, paths=[([(0, 0), (42, 0)], MUTED, 1.5), ([(10 * i, v) for i, v in enumerate(speed)], MAROON, 3)], points=[(10 * i, v, "", "above") for i, v in enumerate(speed)],
                               labels=[(10 * i, -0.65, str(10 * i), INK) for i in range(5)], aspect=1.6)),
        ]),
        ("eq", r"T_4 = 10 \left( \frac{0}{2} + 4 + 6 + 5 + \frac{0}{2} \right) = 150 \text{ meters}", "T₄ = 10 · 15 = 150 meters", 26),
    ], section=secs[2], notes="""
[9:00–10:20] Now the best part: tables. A bike computer shows the speed every 10 seconds: 0, 4, 6, 5, 0. How far did you ride? The distance is the area under the speed.
Add the heights: 4 plus 6 plus 5 is 15. The two ends are zero. Times 10 seconds is 150 meters. No formula, no antiderivative. Just measured numbers.
You can't use the midpoint rule here, because nobody measured the speed in the middle. And if the times aren't evenly spaced, compute each trapezoid with its own width.""")

    d.frame("What the rule cannot see", [
        ("block", "alert", "It knows only the values that you give it", [
            "A short jump of the speed between two measurements does not change the result.",
        ], 23),
        ("bullets", [
            "Measured data: measure **often enough**.",
            "A formula: **double n**, and see if the result stays the same.",
        ], 24),
    ], section=secs[2], notes="""
[10:20–11:00] One warning. The rule sees only the points you give it. If you ride very fast for two seconds between two measurements, the rule doesn't know. So measure often enough. And if you have a formula, do this simple test: double the number of strips. If the result hardly changes, you can trust it.""")

    roc = [(0, 0), (0.1, 0.6), (0.3, 0.9), (1, 1)]
    d.frame("AI connection: one number for a whole filter", [
        ("cols", [
            ("bullets", [
                "Try many limits for a spam filter.",
                "**False alarm rate:** good mails that are stopped.",
                "**Hit rate:** spam mails that are stopped.",
                "The curve is the **ROC curve**. The area under it is the **AUC**.",
            ], 21),
        ], [
            ("plot", 3.4, dict(x=(-0.12, 1.08), y=(-0.14, 1.1), axes=False, polys=[([(a, 0), (a, b), (c, e), (c, 0)], GOLD_FILL if i % 2 else ORANGE_FILL) for i, ((a, b), (c, e)) in enumerate(zip(roc, roc[1:]))],
                               paths=[([(0, 1.05), (0, 0), (1.05, 0)], MUTED, 1.5), (roc, MAROON, 3)], dashes=[((0, 0), (1, 1))], points=[(a, b, "", "above") for a, b in roc], labels=[(0.1, -0.07, "0.1", INK), (0.3, -0.07, "0.3", INK), (1, -0.07, "1", INK), (-0.06, 1, "1", INK)], aspect=1.2)),
        ]),
        ("eq", r"0.1 \cdot \frac{0 + 0.6}{2} + 0.2 \cdot \frac{0.6 + 0.9}{2} + 0.7 \cdot \frac{0.9 + 1}{2} = 0.845", "0.03 + 0.15 + 0.665 = 0.845", 25),
    ], notes="""
[11:00–13:00] AI people use this rule every day. Think of a spam filter. It gives each mail a score, and you stop every mail above some limit. A strict limit finds most of the spam, but it also stops good mails. So how good is the filter?
Try many limits. For each limit, note two numbers: how many good mails you stop, and how many spam mails you stop. Draw the points and join them. That's the ROC curve. Now compute the area with three trapezoids: 0.03, plus 0.15, plus 0.665. That's 0.845.
This number is called AUC, area under the curve. And it has a nice meaning. Take one spam mail and one good mail at random. With probability 0.845, the spam mail has the higher score. A perfect filter has 1. Guessing has 0.5.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: the area under 1/x from 1 to 3.",
        ], 20),
        ("bullets", [
            "Add all heights, but only half of the first and the last one. Multiply by the width.",
            "Twice as many strips give a quarter of the error.",
            "It is perfect for tables: distances, water, and the AUC of a filter.",
        ], 20),
    ], notes="""
[13:00–13:40] Your turn. Do the check questions and run the tutorial. Compare the AUC with the random mails. It's fun to see two very different computations give the same number.
In the next lesson, we replace the straight lines by parabolas.""")
    return d


# ------------------------------------------------------------------ Lesson 15.3
def lesson_15_3():
    d = Deck(COURSE, "Simpson’s rule", "Week 15 · Lesson 15.3")
    secs = ["Two errors that cancel", "The rule", "How good is it?", "Which rule?"]

    d.title_slide("Simpson’s rule", TOPIC, notes="""
[0:00–0:35] In the last lesson, you saw two rules. One is too large, and the other one is too small. Today, we put them together. We don't need a single extra function value, but we get many more correct digits.""")

    d.outline(secs, notes="""
[0:35–0:50] Four parts: how two errors cancel, the rule itself, how good it is, and which rule you should choose.""")

    d.frame("Let two errors cancel", [
        ("text", "For the area under x² from 0 to 2 with n = 4 (exact: 8/3 ≈ 2.6667):", 22),
        ("table", ["Rule", "Result", "Error"], [
            ["trapezoids T", "2.75", "+0.0833"],
            ["midpoints M", "2.625", "−0.0417"],
        ], [4, 4, 4]),
        ("eq", r"\frac{2M + T}{3} = \frac{2 \cdot 2.625 + 2.75}{3} = \frac{8}{3}", "(2M + T)/3 = 8/3", 28),
        ("text", "This is the **exact** answer. The mixture is called Simpson’s rule.", 23),
    ], section=secs[0], notes="""
[0:50–2:10] Here are the numbers from the last lesson. The trapezoids are too large by 0.083. The midpoints are too small by 0.042, half as much. So what do we do? We take the midpoint result twice and the trapezoid result once, and we divide by 3.
2 times 2.625 plus 2.75 is 8. Divided by 3: eight thirds. That's exactly the right answer. The two errors have cancelled. This mixture is called Simpson's rule.""")

    def wave(x):
        return 2 + 1.6 * math.sin(3 * x)

    par = parabola((0, 0.6, 1.2), [wave(v) for v in (0, 0.6, 1.2)])
    top = [(1.2 * i / 40, par(1.2 * i / 40)) for i in range(41)]
    d.frame("A parabola instead of a line", [
        ("cols", [
            ("bullets", [
                "Trapezoids join **two** points with a line.",
                "Simpson takes **three** points and draws a parabola.",
                "A parabola can bend, so it follows the curve.",
            ], 23),
            ("eq", r"\frac{\Delta x}{3} (y_0 + 4y_1 + y_2)", "Δx/3 · (y₀ + 4y₁ + y₂)", 28),
        ], [
            ("plot", 4.3, dict(x=(-0.15, 1.4), y=(-0.6, 4.2), axes=False, polys=[([(0, 0)] + top + [(1.2, 0)], ORANGE_FILL)], curves=[(wave, 0, 1.3, MAROON)], paths=[([(-0.1, 0), (1.35, 0)], MUTED, 1.5), (top, ORANGE_INK, 3)], dashes=[((0.6, 0), (0.6, wave(0.6)))],
                               points=[(v, wave(v), "", "above") for v in (0, 0.6, 1.2)], labels=[(0, -0.32, "y₀", INK), (0.6, -0.32, "y₁", INK), (1.2, -0.32, "y₂", INK)], aspect=1.2)),
        ]),
    ], section=secs[0], notes="""
[2:10–3:30] There's a second way to see the same rule. The trapezoidal rule joins two points with a straight line. Simpson takes three points, and draws a parabola through them. In the picture, the orange parabola and the dark curve are almost the same.
And the area under this parabola has a very simple formula: the width divided by 3, times the first height, plus 4 times the middle one, plus the last one. The proof is on the lesson page. It needs only the integral of a parabola.""")

    d.frame("Simpson’s rule", [
        ("block", "block", "n strips, where n is even", [
            ("eq", r"S_n = \frac{\Delta x}{3} \left( f(x_0) + 4f(x_1) + 2f(x_2) + 4f(x_3) + \ldots + 4f(x_{n-1}) + f(x_n) \right)", "Sₙ = Δx/3 (f(x₀) + 4f(x₁) + 2f(x₂) + 4f(x₃) + … + f(xₙ))", 23),
        ], 22),
        ("table", ["", "x₀", "x₁", "x₂", "x₃", "x₄"], [["first pair", "1", "4", "1", "", ""], ["second pair", "", "", "1", "4", "1"], ["together", "1", "4", "2", "4", "1"]], [3, 1.8, 1.8, 1.8, 1.8, 1.8]),
        ("text", "The strips come in **pairs**. That is why n must be even.", 23),
    ], section=secs[1], notes="""
[3:30–4:40] For more strips, take them in pairs. Each pair has its own parabola with the factors 1, 4, 1. Where two pairs meet, the height belongs to both of them, so 1 plus 1 is 2.
So the pattern is 1, 4, 2, 4, 2, 4, 1. It always begins and ends with 1, and the 4s are at the odd places. And because the strips come in pairs, the number of strips must be even.""")

    d.frame("Worked example: the logarithm of 2", [
        ("text", "The area under 1/x from 1 to 2 is ln 2 ≈ 0.693147. Take n = 4, so Δx = 0.25.", 22),
        ("table", ["x", "1", "1.25", "1.5", "1.75", "2"], [["1/x", "1", "0.8", "0.666667", "0.571429", "0.5"], ["factor", "1", "4", "2", "4", "1"]], [2, 2, 2, 2, 2, 2]),
        ("eq", r"S_4 = \frac{0.25}{3} (1 + 3.2 + 1.333333 + 2.285714 + 0.5) \approx 0.693254", "S₄ ≈ 0.693254", 25),
        ("text", "Error: 0.0001. The trapezoids give 0.697024, and their error is **36 times** larger.", 22),
    ], section=secs[1], notes="""
[4:40–6:10] Let's compute the logarithm of 2. It's the area under 1 over x from 1 to 2. We take 4 strips, so the width is 0.25.
Write the heights in one row and the factors below them: 1, 4, 2, 4, 1. Multiply and add: 8.319. Then multiply by 0.25 and divide by 3. You get 0.693254. The true value is 0.693147. So the error is about one ten-thousandth.
The trapezoidal rule with the same five heights is 36 times worse. The same work, but a better mixture.""")

    d.frame("Worked example: a Normal probability by hand", [
        ("eq", r"P(0 \le Z \le 1) = \int_0^1 \frac{1}{\sqrt{2\pi}} e^{-\frac{x^2}{2}}\,dx", "P(0 ≤ Z ≤ 1) = ∫₀¹ of the Normal density", 26),
        ("table", ["x", "0", "0.5", "1"], [["height", "0.398942", "0.352065", "0.241971"], ["factor", "1", "4", "1"]], [2, 3, 3, 3]),
        ("eq", r"S_2 = \frac{0.5}{3} (0.398942 + 4 \cdot 0.352065 + 0.241971) \approx 0.34153", "S₂ ≈ 0.34153", 25),
        ("text", "True value: 0.34134… **Three heights** give an error of only 0.0002.", 22),
    ], section=secs[1], notes="""
[6:10–7:30] In Week 11, Python gave us the Normal probabilities. How does a computer find them? There's no antiderivative. So let's do it by hand.
What's the probability that a standard Normal value is between 0 and 1? We need three heights of the bell curve: at 0, at one half, and at 1. Factors 1, 4, 1. You get 0.34153. The true value is 0.34134. Three heights, and the error is only 0.0002.""")

    d.frame("How good is it?", [
        ("block", "block", "Theorem", [
            "Simpson’s rule is **exact** for polynomials up to degree 3, even with n = 2.",
        ], 22),
        ("block", "block", "Theorem: the error is at most", [
            ("eq", r"\frac{(b - a)^5}{180 n^4} \cdot K", "(b − a)⁵/(180n⁴) · K", 26),
            "Here K is the largest value of the fourth derivative, without its sign.",
        ], 21),
        ("text", "Twice as many strips: **one sixteenth** of the error, because 2⁴ = 16.", 23),
    ], section=secs[2], notes="""
[7:30–8:50] Two theorems. The first one is a surprise. We use parabolas, so of course the rule is exact for parabolas. But it's also exact for cubic functions! For x cubed, the parabola is too high on one side and too low on the other side, and the two errors cancel.
The second one is about the error. Look at n to the fourth power. If you double the strips, 2 to the 4 is 16. So the error becomes 16 times smaller. With the trapezoids, it was only 4 times.""")

    def errors(n):
        y = [math.exp(i / n) for i in range(n + 1)]
        t = (sum(y) - (y[0] + y[-1]) / 2) / n
        s = (y[0] + y[-1] + sum((4 if i % 2 else 2) * y[i] for i in range(1, n))) / (3 * n)
        return math.log10(abs(t - math.e + 1)), math.log10(abs(s - math.e + 1))

    err = [errors(2 ** k) for k in range(1, 8)]
    slow, fast = [(k + 1, v[0]) for k, v in enumerate(err)], [(k + 1, v[1]) for k, v in enumerate(err)]
    d.frame("Doubling the strips", [
        ("cols", [
            ("text", "The area under eˣ from 0 to 1:", 21),
            ("table", ["n", "Trapezoids", "Simpson"], [["2", "0.0356", "0.00058"], ["4", "0.0089", "0.000037"], ["8", "0.0022", "0.0000023"], ["16", "0.00056", "0.00000015"]], [1, 2.2, 2.8]),
        ], [
            ("plot", 4.2, dict(x=(-0.4, 7.6), y=(-12, 0.6), axes=False, paths=[([(0.6, k), (7.4, k)], RULE, 1) for k in (0, -4, -8)] + [([(0.6, -10.8), (7.4, -10.8)], MUTED, 1.5), (slow, GOLD, 3), (fast, MAROON, 3)], points=[(px, py, "", "above") for px, py in slow + fast],
                               labels=[(0.1, 0, "1", INK), (0.1, -4, "10⁻⁴", INK), (0.1, -8, "10⁻⁸", INK), (5.6, -2.7, "trapezoids", ORANGE_INK), (3.2, -8.3, "Simpson", MAROON)] + [(k, -11.4, str(2 ** k), INK) for k in (1, 3, 5, 7)], aspect=1.2)),
        ]),
        ("text", "For ln 2 with six digits: **409** trapezoids, or **20** strips with Simpson.", 22),
    ], section=secs[2], notes="""
[8:50–10:10] Here are the errors for e to the x. In each row, the strips double. The trapezoid error is divided by 4, and the Simpson error by 16. In the picture, both are straight lines, but Simpson's line falls twice as steeply.
What does that mean in practice? If you want the logarithm of 2 with an error below one millionth, you need 409 trapezoids. With Simpson, 20 strips are enough.""")

    d.frame("Which rule should you take?", [
        ("table", ["", "Trapezoidal", "Simpson"], [
            ["Number of strips", "any", "even"],
            ["Exact for", "straight lines", "degree 3 or less"],
            ["Best for", "tables, noisy data", "smooth functions"],
        ], [3.6, 4.2, 4.2]),
        ("block", "alert", "Look at the function first", [
            "At a corner or a jump, Simpson loses its speed. Cut the interval **at the corner**.",
            "For noisy data, the factors 4 and 2 have no good reason.",
        ], 21),
    ], section=secs[3], notes="""
[10:10–11:20] So is Simpson always better? No. It hopes that the curve is smooth. If there's a corner, the parabola doesn't fit. Then cut the interval at the corner, and compute the two parts.
And for noisy data, use the trapezoidal rule. Simpson gives some measurements four times as much weight as others, and with noisy data, there's no good reason for that.""")

    d.frame("Let SciPy do the work", [
        ("code", "import numpy as np\nfrom scipy.integrate import quad\n\nvalue, error = quad(lambda x: np.exp(-x**2), 0, 1)\nprint(round(value, 10), error < 1e-10)", "0.7468241328 True"),
        ("bullets", [
            "**quad** chooses the strips itself: many where the function changes quickly, few where it is calm.",
            "It gives you two numbers: the integral and an estimate of the error.",
        ], 23),
    ], section=secs[3], notes="""
[11:20–12:10] In real projects, use quad from SciPy. You give it a function and two ends. It decides where it needs more strips. And it returns two numbers: the integral, and an estimate of the error. Here, the error is smaller than 10 to the minus 10. It can even integrate to infinity.""")

    d.frame("AI connection: the function GELU", [
        ("text", "BERT, GPT-2 and many other models send their numbers through the function **GELU**:", 22),
        ("eq", r"\text{GELU}(x) = x \cdot \Phi(x) \qquad \Phi(x) = \frac{1}{2} + \int_0^x \frac{1}{\sqrt{2\pi}} e^{-\frac{t^2}{2}}\,dt", "GELU(x) = x · Φ(x)", 25),
        ("bullets", [
            "Your result: Φ(1) ≈ 0.5 + 0.3415 = 0.8415, so GELU(1) ≈ 0.8415. SciPy says 0.8413.",
            "A model needs it billions of times. So programs use a fast formula, and test it with a careful integral.",
        ], 22),
    ], notes="""
[12:10–13:40] And here's a place where you wouldn't expect this integral: inside a language model. Between the matrix multiplications, each number goes through a small function. In many models, for example BERT and GPT-2, this function is called GELU. It's x times phi of x. And phi is our Normal integral.
You already computed it! Phi of 1 is one half plus 0.3415. So GELU of 1 is about 0.8415. The exact value is 0.8413.
Of course, a model needs this billions of times, so it doesn't add strips every time. It uses a fast formula. But how do you know that the fast formula is right? You compare it with a careful numerical integral.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: compute π with five heights.",
        ], 20),
        ("bullets", [
            "Factors 1, 4, 2, 4, …, 4, 1. The number of strips is even.",
            "Twice as many strips give one sixteenth of the error.",
            "Smooth function: Simpson or quad. Noisy table: trapezoids.",
        ], 20),
    ], notes="""
[13:40–14:20] Your turn. In the exercise, you compute pi with only five heights, and the error is about 0.00002.
In the last lesson of this topic, we compute pi again. But this time, with rain.""")
    return d


# ------------------------------------------------------------------ Lesson 15.4
def lesson_15_4():
    d = Deck(COURSE, "Monte Carlo simulation", "Week 15 · Lesson 15.4")
    secs = ["Let it rain", "How good is it?", "Average heights", "Simulate a process"]

    d.title_slide("Monte Carlo simulation", TOPIC, notes="""
[0:00–0:35] This is the last lesson about numerical methods, and it's the most playful one. We throw away the strips and the formulas. We let the computer try things at random, thousands of times, and we count.""")

    d.outline(secs, notes="""
[0:35–0:50] Four parts: raindrops, the error, integrals as average heights, and the simulation of a whole process.""")

    d.frame("How large is the lake?", [
        ("bullets", [
            "Take a map with a frame around the lake. Let raindrops fall on it at random.",
            "If 40% of the drops hit the water, the lake covers about 40% of the frame.",
        ], 23),
        ("flow", [("1", "Describe", "a probability or a mean"), ("2", "Simulate", "many random cases"), ("3", "Count", "or take the average"), ("4", "Check", "the standard error")]),
        ("text", "The **Law of Large Numbers** (Lesson 12.3) says that this works.", 23),
    ], section=secs[0], notes="""
[0:50–2:10] How large is a lake with a complicated shore? Put a map on the table, with a frame around the lake, and let it rain. Count the drops. If 40 percent land in the water, the lake covers about 40 percent of the frame.
That's a Monte Carlo method. The name comes from the casino in Monaco, because everything depends on chance.
The recipe has four steps. Write your quantity as a probability or as a mean. Produce many random cases. Count, or take the average. And always compute the standard error. The Law of Large Numbers from Week 12 says that this works.""")

    rnd = random.Random(15)
    pts = [(rnd.random(), rnd.random()) for _ in range(120)]
    arc = [(math.cos(math.pi * i / 80), math.sin(math.pi * i / 80)) for i in range(41)]

    def cross(p, c):
        return [([(p[0] - 0.008, p[1]), (p[0] + 0.008, p[1])], c, 6)]
    rain = [m for p in pts for m in cross(p, MAROON if p[0] ** 2 + p[1] ** 2 <= 1 else GOLD)]
    d.frame("A classic: estimate π", [
        ("cols", [
            ("bullets", [
                "The square has the area 1.",
                "The quarter circle has the area π/4.",
                "A point is inside if x² + y² ≤ 1.",
            ], 23),
            ("eq", r"\pi \approx 4 \cdot \frac{\text{points inside}}{\text{all points}}", "π ≈ 4 · inside/all", 28),
        ], [
            ("plot", 4.3, dict(x=(-0.05, 1.05), y=(-0.05, 1.05), axes=False, polys=[([(0, 0)] + arc, ORANGE_FILL)], paths=[([(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)], MUTED, 1.5), (arc, ORANGE_INK, 3)] + rain, aspect=1)),
        ]),
    ], section=secs[0], notes="""
[2:10–3:30] Here's the classic example. A square with side 1, and inside it, a quarter of a circle with radius 1. The square has area 1. The quarter circle has area pi over 4. So a random point lands inside with probability pi over 4.
How do we know if a point is inside? Compute x squared plus y squared. If that's at most 1, the point is inside. Now count the points inside, divide by all points, and multiply by 4. That's your estimate of pi.""")

    d.frame("Worked example: 1,000 raindrops", [
        ("text", "790 of 1,000 points are inside.", 23),
        ("eq", r"4 \cdot \frac{790}{1000} = 3.16 \qquad 4 \cdot \sqrt{\frac{0.79 \cdot 0.21}{1000}} \approx 0.052", "estimate 3.16, standard error 0.052", 27),
        ("eq", r"3.16 \pm 1.96 \cdot 0.052", "3.16 ± 1.96 · 0.052", 27),
        ("text", "The 95% confidence interval goes from about **3.06 to 3.26**. The true value is inside.", 23),
    ], section=secs[1], notes="""
[3:30–4:50] Let's say 790 of 1,000 points are inside. Then the estimate is 4 times 0.79, so 3.16. Not bad. But how good is it, if you don't know pi?
You know this from Week 13. 0.79 is a proportion, so you can compute its standard error. Our estimate is 4 times the proportion, so its standard error is also 4 times as large: 0.052. The 95 percent confidence interval is 3.16 plus or minus 0.10. So from 3.06 to 3.26. And the true value is inside.""")

    d.frame("How fast does it get better?", [
        ("block", "block", "The standard error of a Monte Carlo estimate", [
            ("eq", r"\frac{\sigma}{\sqrt{n}}", "σ/√n", 30),
        ], 22),
        ("table", ["Points", "Standard error for π"], [["100", "0.16"], ["10,000", "0.016"], ["1,000,000", "0.0016"]], [4, 5]),
        ("text", "Half the error needs **4 times** as many points. One more digit needs **100 times** as many.", 22),
    ], section=secs[1], notes="""
[4:50–6:10] A simulation is a random sample that you make yourself. So the standard error is the one from Week 12: sigma divided by the square root of n.
That square root is expensive. For half the error, you need 4 times as many points. For one more correct digit, you need 100 times as many. With a million points, the error for pi is still about 0.0016. In the last lesson, Simpson did better with five heights! So why should anybody use Monte Carlo? Wait for the answer.""")

    us = (0.3, 0.8, 1.1, 1.9)
    d.frame("An integral is an average height", [
        ("cols", [
            ("eq", r"\int_a^b f(x)\,dx \approx (b - a) \cdot \frac{f(u_1) + \ldots + f(u_n)}{n}", "∫ f(x) dx ≈ (b − a) · average of f(uᵢ)", 22),
            ("bullets", [
                "The points u are random, uniform between a and b.",
                "x² at 0.3, 1.9, 1.1 and 0.8: the mean is 1.3875.",
                "Estimate: 2 · 1.3875 = **2.775**. Exact: 2.667.",
            ], 21),
        ], [
            ("plot", 4.2, dict(x=(-0.2, 2.3), y=(-0.6, 4.4), axes=False, polys=[([(0, 0), (0, 1.3875), (2, 1.3875), (2, 0)], GOLD_FILL)], curves=[(lambda x: x * x, 0, 2.08, MAROON)], paths=[([(-0.1, 0), (2.2, 0)], MUTED, 1.5)] + [([(u, 0), (u, u * u)], ORANGE_INK, 2.5) for u in us], dashes=[((0, 1.3875), (2, 1.3875))],
                               points=[(u, u * u, "", "above") for u in us], labels=[(0, -0.32, "0", INK), (2, -0.32, "2", INK), (0.55, 1.75, "average height", INK)], aspect=1.2)),
        ]),
    ], section=secs[2], notes="""
[6:10–7:40] First, one more method. An area is the width times the average height. And an average, you can estimate with a random sample.
So choose random points between a and b, compute the heights, and take the mean. Then multiply by the width.
In the example, we have x squared from 0 to 2, and only four random points. The heights are 0.09, 3.61, 1.21 and 0.64. The mean is 1.3875. Times the width 2 is 2.775. The exact value is 2.667. With four points, that was good luck.""")

    d.frame("Where Monte Carlo wins", [
        ("table", ["Inputs", "Grid with 10 values each", "Monte Carlo"], [
            ["1", "10", "for example 10,000"],
            ["3", "1,000", "for example 10,000"],
            ["10", "10,000,000,000", "for example 10,000"],
        ], [2.4, 5, 4.6]),
        ("block", "block", "Look at the formula σ/√n", [
            "The number of inputs **does not appear in it**.",
        ], 23),
        ("text", "One input: use Simpson. Many inputs: use Monte Carlo.", 23),
    ], section=secs[2], notes="""
[7:40–9:00] And here's the answer. Think of a function with ten inputs. If you cut each input into only 10 pieces, you need 10 to the 10 function values. That's ten billion. With 20 inputs, no computer in the world can do it.
Now look at our formula: sigma over the square root of n. Where's the number of inputs? It's not there. Ten thousand random points give you a useful estimate, with one input or with a hundred. So for one input, use Simpson. For many inputs, use Monte Carlo.""")

    d.frame("The toy in the cereal box", [
        ("text", "Each box has one of 6 toys, all with the same probability. How many boxes do you need for **all six**?", 22),
        ("bullets", [
            "Play it on a computer: open random boxes until you have all 6. Repeat 10,000 times.",
            "The mean is about 14.8 boxes. In about 16% of the games, even 20 boxes are not enough.",
        ], 22),
        ("eq", r"\frac{6}{6} + \frac{6}{5} + \frac{6}{4} + \frac{6}{3} + \frac{6}{2} + \frac{6}{1} = 14.7", "6/6 + 6/5 + 6/4 + 6/3 + 6/2 + 6/1 = 14.7", 26),
        ("text", "Is one toy rare? Then the formula becomes hard, but only one line of the simulation changes.", 22),
    ], section=secs[3], notes="""
[9:00–10:50] The best thing about Monte Carlo: you don't even need a function. If you can describe the steps, you can simulate them.
Here's a problem from the breakfast table. Each cereal box has one of six toys. How many boxes must you buy to get all six? Guess a number.
The computer opens random boxes until it has all six, and it plays this game 10,000 times. The mean is about 14.8 boxes. And in 16 percent of the games, 20 boxes aren't enough. Poor parents!
Here, we can check the result, because there's a formula for the mean: 14.7. But if one toy is rare, or if you trade with a friend, the formula becomes really hard. In the simulation, you change one line.""")

    d.frame("The game in Python", [
        ("code", "import numpy as np\nrng = np.random.default_rng(15)\n\ndef boxes_needed(toys=6):\n    found, boxes = set(), 0\n    while len(found) < toys:\n        found.add(int(rng.integers(toys)))\n        boxes += 1\n    return boxes\n\ngames = [boxes_needed() for _ in range(10_000)]\nprint(round(np.mean(games), 1))", "14.8"),
        ("text", "The **seed** 15 gives everybody the same random numbers, so others can check your result.", 21),
    ], section=secs[3], notes="""
[10:50–11:50] In Python, the story becomes a small function. A set keeps each toy only once. While the set is too small, open another box. Then play 10,000 games and take the mean.
Look at the number 15 in the second line. That's the seed. The computer makes its random numbers with a formula, and the seed is the start. With the same seed, you get the same numbers, so other people can check your work.""")

    d.frame("Use chance with care", [
        ("bullets", [
            "**Always give the standard error.** “3.16 ± 0.10” says how much you know.",
            "**Rare events need many cases.** One in a million will probably not show up in 10,000 cases.",
            "**A wrong story gives a wrong answer.** More cases do not repair a wrong description.",
        ], 25),
    ], section=secs[3], notes="""
[11:50–12:40] Three rules. First: an estimate without a standard error is only half an answer. Second: if something happens once in a million times, 10,000 cases will probably show you nothing. That doesn't mean it can't happen. Third: if your description of the process is wrong, a billion cases don't help. The answer will be very exact, and wrong.""")

    d.frame("AI connection: how often is the chatbot right?", [
        ("bullets", [
            "A language model picks each next word **at random**, with probabilities. Ask twice, and you can get two answers.",
            "To add the probabilities of all right answers is impossible. There are too many texts.",
            "So ask 200 times, and count: **164 are right**.",
        ], 22),
        ("eq", r"\frac{164}{200} = 0.82 \qquad \sqrt{\frac{0.82 \cdot 0.18}{200}} \approx 0.027 \qquad 0.82 \pm 0.053", "0.82 ± 0.053", 26),
        ("text", "So the chatbot is right in about 77% to 87% of the cases.", 22),
    ], notes="""
[12:40–14:10] A chatbot is itself a random process. The model gives a probability to each next word, and then it picks one by chance. That's why you can get two different answers to the same question.
So what's the probability that it's right? You'd have to add up all right answers, and there are more possible texts than atoms in the universe. But you can use Monte Carlo. Ask 200 times, and count. 164 are right, so 82 percent. The standard error is 0.027. So the 95 percent interval goes from about 77 to 87 percent.
If you see a test of an AI model with only 20 questions, remember this formula.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: an integral with its confidence interval.",
        ], 20),
        ("bullets", [
            "Write the quantity as a probability or a mean, simulate, and count.",
            "The standard error is σ/√n. Half the error needs 4 times as many cases.",
            "Best for many inputs and for processes with random steps.",
        ], 20),
    ], notes="""
[14:10–15:00] Your turn. Do the check questions, run the tutorial, and make one toy rare. Then take the practice quiz.
This was the last lesson about numerical methods. You can now solve equations, find slopes and areas, and simulate things that have no formula at all. In the next topic, you use all of this to build your own mathematical models. See you then!""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]  # for example 15-2, to rebuild one deck
    for key, build, name in [("15-1", lesson_15_1, "week15-lesson15-1-numerical-differentiation.pptx"),
                             ("15-2", lesson_15_2, "week15-lesson15-2-trapezoidal-rule.pptx"),
                             ("15-3", lesson_15_3, "week15-lesson15-3-simpsons-rule.pptx"),
                             ("15-4", lesson_15_4, "week15-lesson15-4-monte-carlo-simulation.pptx")]:
        if only and key not in only:
            continue
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
