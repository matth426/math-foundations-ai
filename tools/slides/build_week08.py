"""Build the four Week 8 lesson decks (Topic 4, part 3: area under a curve and integrals).

    python tools/slides/build_week08.py

Writes weeks/week-08/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 13-17 minutes.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pptx.dml.color import RGBColor  # noqa: E402

from beamer_theme import INK, MAROON, ORANGE_INK, Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-08" / "slides"
TOPIC = "Week 8 · Calculus"
GOLD_FILL = RGBColor(0xEB, 0xDD, 0xB0)
ORANGE_FILL = RGBColor(0xF3, 0xCF, 0xB2)
GREEN_FILL = RGBColor(0xC5, 0xD6, 0xC6)


def under(f, a, b, fill, g=lambda x: 0, n=60):
    """The region between the graphs of f and g from a to b, as a shaded polygon."""
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    return ([(x, f(x)) for x in xs] + [(x, g(x)) for x in reversed(xs)], fill)


def bars(f, a, b, n, at):
    """Rectangles for a sum: at = 0 for left ends, 0.5 for midpoints, 1 for right ends."""
    w = (b - a) / n
    polys, paths = [], []
    for i in range(n):
        x, h = a + i * w, f(a + (i + at) * w)
        box = [(x, 0), (x, h), (x + w, h), (x + w, 0)]
        polys.append((box, ORANGE_FILL))
        paths.append((box, ORANGE_INK, 1.25))
    return dict(polys=polys, paths=paths)


def square(x):
    return x * x


# ------------------------------------------------------------------ Lesson 8.1
def lesson_8_1():
    d = Deck(COURSE, "Area under a curve", "Week 8 · Lesson 8.1")
    secs = ["A total is an area", "Rectangle sums", "The exact area", "Areas from measurements"]

    d.title_slide("Area under a curve", TOPIC, notes="""
[0:00–0:35] Welcome to Week 8, the last week of calculus. For two weeks, we asked how fast something changes. Now we go the other way. If you know how fast something changes at every moment, how much is it in total? How far did you drive? How much energy did the computer use? The answer is always the same: it's an area.""")

    d.outline(secs, notes="""
[0:35–0:50] Four parts: why a total is an area, how to estimate an area with rectangles, how a limit makes it exact, and what to do when you only have measurements.""")

    d.frame("A total is an area", [
        ("cols", [
            ("bullets", [
                "5 meters per second for 8 seconds: 5 · 8 = 40 meters.",
                "On the graph of the speed, 5 · 8 is the **area** of a rectangle.",
                "Distance is the area under the speed graph, **even when the speed changes**.",
                "The unit is height times width: (m/s) · s = m.",
            ], 21),
        ], [
            ("plot", 3.7, dict(x=(-0.8, 9), y=(-0.9, 7), polys=[([(0, 0), (0, 5), (8, 5), (8, 0)], GOLD_FILL)], paths=[([(0, 5), (8, 5)], MAROON, 3)],
                               labels=[(4, 2.5, "area = 40 m", INK), (4, 5.6, "speed 5 m/s", MAROON)], tick=2, aspect=1.35)),
        ]),
    ], section=secs[0], notes="""
[0:50–2:10] Start with something easy. A tricycle drives at a steady 5 meters per second, for 8 seconds. How far? 5 times 8 is 40 meters. Now look at the graph of the speed. It's a level line at height 5. And 5 times 8 is exactly the area of the rectangle under that line.
So the distance is the area under the speed graph. And here's the point of this whole week: that's still true when the speed changes.
Look at the units, too. Meters per second times seconds gives meters. The area under a graph is measured in height units times width units.""")

    d.frame("Areas you already know", [
        ("cols", [
            ("text", "Speeding up to 6 m/s in 2 s, steady for 3 s, slowing down to 0 in 3 s:", 21),
            ("table", ["Part", "Area"], [
                ["triangle, 0 to 2 s", "½ · 2 · 6 = 6"],
                ["rectangle, 2 to 5 s", "3 · 6 = 18"],
                ["triangle, 5 to 8 s", "½ · 3 · 6 = 9"],
            ], [3.2, 2.6]),
            ("text", "Total distance: 6 + 18 + 9 = **33 meters**.", 21),
        ], [
            ("plot", 3.7, dict(x=(-0.8, 9), y=(-0.9, 7), polys=[([(0, 0), (2, 6), (5, 6), (8, 0)], GOLD_FILL)], paths=[([(0, 0), (2, 6), (5, 6), (8, 0)], MAROON, 3)],
                               dashes=[((2, 0), (2, 6)), ((5, 0), (5, 6))], labels=[(1.4, 1.5, "6", INK), (3.5, 3, "18", INK), (5.9, 1.5, "9", INK)], tick=2, aspect=1.35)),
        ]),
    ], section=secs[0], notes="""
[2:10–3:20] Here the speed changes. The tricycle speeds up to 6 meters per second, holds that speed, and then slows down to a stop. No single multiplication works. But you can cut the area into shapes you know: a triangle, a rectangle, and another triangle. 6 plus 18 plus 9 is 33 meters.
On the lesson page you can move the time and watch the distance grow with the area. The same idea works for water, for money and for energy.""")

    d.frame("When the top is curved", [
        ("cols", [
            ("text", "No formula from geometry gives the area under f(x) = x² from 0 to 3.", 21),
            ("bullets", [
                "Cut the interval into n strips of equal width.",
                "Put a rectangle in each strip.",
                "Add up the areas of the rectangles.",
            ], 21),
            ("eq", r"\Delta x = \frac{b - a}{n}", "Δx = (b − a)/n", 26),
        ], [
            ("plot", 4.0, dict(x=(-0.4, 3.5), y=(-1, 9.9), curves=[(square, 0, 3, MAROON)], tick=3, aspect=1.15, **bars(square, 0, 3, 6, 0.5))),
        ]),
    ], section=secs[1], notes="""
[3:20–4:25] But what if the graph is curved? Take x squared from 0 to 3. That's not a triangle, and geometry has no formula for it. So we use a trick. Cut the interval into thin strips, all with the same width. We call that width delta x: the length of the interval divided by the number of strips. In each strip, put a rectangle that is about as high as the curve. Rectangles are easy. Add them all up, and you have an estimate.""")

    d.frame("Left, right and midpoint sums", [
        ("block", "block", "Take the height of each rectangle from one point of its strip", [
            "**Left sum** Lₙ: the left end. **Right sum** Rₙ: the right end. **Midpoint sum** Mₙ: the middle.",
            ("eq", r"R_n = \sum_{i=1}^{n} f(x_i)\,\Delta x \qquad x_i = a + i\,\Delta x", "Rₙ = Σ f(x_i) Δx"),
        ], 21),
        ("block", "example", "f(x) = x² from 0 to 3 with n = 3, so Δx = 1", [
            ("eq", r"L_3 = 0 + 1 + 4 = 5 \qquad R_3 = 1 + 4 + 9 = 14", "L₃ = 5, R₃ = 14"),
            ("eq", "M_3 = 0.25 + 2.25 + 6.25 = 8.75", "M₃ = 8.75"),
        ], 21),
    ], section=secs[1], notes="""
[4:25–6:00] How high should each rectangle be? You have a choice. Take the value of the function at the left end of the strip, at the right end, or in the middle. That gives three sums: left, right and midpoint. In general, they're called Riemann sums.
Try it with three rectangles for x squared. The width is 1. The left ends are 0, 1 and 2, so the left sum is 0 plus 1 plus 4, which is 5. The right ends are 1, 2 and 3, so the right sum is 14. And the midpoints give 8.75.
So which one is right? None of them, exactly. But look at how different they are.""")

    d.frame("Theorem: trap the area", [
        ("cols", [
            ("plot", 2.35, dict(x=(-0.3, 3.4), y=(-0.5, 9.9), curves=[(square, 0, 3, MAROON)], labels=[(0.9, 8, "left: too small", INK)], tick=0, aspect=2.1, **bars(square, 0, 3, 6, 0))),
        ], [
            ("plot", 2.35, dict(x=(-0.3, 3.4), y=(-0.5, 9.9), curves=[(square, 0, 3, MAROON)], labels=[(0.9, 8, "right: too large", INK)], tick=0, aspect=2.1, **bars(square, 0, 3, 6, 1))),
        ]),
        ("block", "block", "If f is positive and increasing from a to b", [
            ("eq", r"L_n \le \text{area} \le R_n \qquad R_n - L_n = (f(b) - f(a))\,\Delta x", "Lₙ ≤ area ≤ Rₙ"),
        ], 21),
        ("text", "For x² the gap is 27/n. With n = 2700 rectangles it is only 0.01. If f is decreasing, the left sum is the larger one.", 20),
    ], section=secs[1], notes="""
[6:00–7:30] Here are six rectangles. When the function goes up, the left end is the lowest point of each strip. So the left rectangles stay under the curve, and their sum is too small. The right rectangles stick out, and their sum is too large. The true area is trapped between the two.
How far apart are they? Both sums use the same heights, except the first and the last one. Everything else cancels. So the gap is f of b minus f of a, times the width. For our parabola that's 27 over n. With 2,700 rectangles, the gap is only 0.01. You can make it as small as you like.
Careful: if the function goes down, it's the other way around.""")

    d.frame("More rectangles, better sums", [
        ("table", ["n", "left sum", "midpoint sum", "right sum"], [
            ["3", "5", "8.75", "14"],
            ["6", "6.875", "8.9375", "11.375"],
            ["30", "8.555", "8.9975", "9.455"],
            ["300", "8.95505", "8.999975", "9.04505"],
        ], [1.8, 3.3, 3.6, 3.3]),
        ("text", "All three columns go to the **same number**: 9.", 23),
    ], section=secs[1], notes="""
[7:30–8:15] Look at this table for x squared. From top to bottom, we use more and more rectangles. The left sums climb, the right sums fall, and the midpoint sums are close from the start. But all of them go to the same number: 9.""")

    d.frame("Definition: the area is a limit", [
        ("block", "block", "For a continuous function f with f(x) ≥ 0 from a to b", [
            ("eq", r"A = \lim_{n \to \infty} \sum_{i=1}^{n} f(x_i)\,\Delta x", "A = limit of the sums"),
        ], 23),
        ("block", "block", "Theorem: every choice gives the same limit", [
            "If f is continuous, the limit exists. Left ends, right ends, midpoints or any other points of the strips lead to the **same** number.",
        ], 21),
        ("text", "**The idea:** in a very thin strip, a continuous function hardly changes. It does not matter where you read the height.", 21),
    ], section=secs[2], notes="""
[8:15–9:20] So let's use the limit from Week 6. The area under a curve is the limit of the rectangle sums, as the number of rectangles goes to infinity.
But we had three kinds of sums. Which one should we use? It doesn't matter, and that's a theorem. If the function is continuous, they all go to the same number. In a very thin strip the function hardly changes. So the left end, the right end and the middle give almost the same height.""")

    d.frame("Check it on a triangle", [
        ("block", "example", "f(x) = 2x from 0 to 4: a triangle with the area ½ · 4 · 8 = 16", [
            ("eq", r"\Delta x = \frac{4}{n} \qquad x_i = \frac{4i}{n} \qquad 1 + 2 + \dots + n = \frac{n(n + 1)}{2}", "Δx = 4/n, x_i = 4i/n"),
            ("eq", r"R_n = \sum_{i=1}^{n} \frac{8i}{n} \cdot \frac{4}{n} = \frac{32}{n^2} \cdot \frac{n(n + 1)}{2} = 16\left(1 + \frac{1}{n}\right)", "Rₙ = 16(1 + 1/n)"),
        ], 21),
        ("text", "As n → ∞, the fraction 1/n goes to 0, so the sums go to **16**. The limit agrees with geometry.", 22),
    ], section=secs[2], notes="""
[9:20–10:35] Before we trust this, let's test it on a shape we know. Under 2 x from 0 to 4 there's a triangle, and its area is 16. Do the rectangles agree?
The width is 4 over n, and the right ends are 4 i over n. So each rectangle has the height 8 i over n. Take the constants out of the sum. What's left is 1 plus 2 plus 3, up to n, and there's a formula for that. Simplify, and you get 16 times 1 plus 1 over n. When n goes to infinity, 1 over n disappears, and we get 16. It works.""")

    d.frame("The exact area under a parabola", [
        ("eq", r"1^2 + 2^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}", "sum of squares = n(n + 1)(2n + 1)/6", 23),
        ("block", "example", "f(x) = x² from 0 to 3, with Δx = 3/n", [
            ("eq", r"R_n = \sum_{i=1}^{n} \frac{9i^2}{n^2} \cdot \frac{3}{n} = \frac{27}{n^3} \cdot \frac{n(n + 1)(2n + 1)}{6}", "Rₙ = 27/n³ · n(n + 1)(2n + 1)/6"),
            ("eq", r"= \frac{9}{2}\left(1 + \frac{1}{n}\right)\left(2 + \frac{1}{n}\right) \quad\longrightarrow\quad \frac{9}{2} \cdot 1 \cdot 2 = 9", "goes to 9"),
        ], 21),
        ("text", "The area is **exactly 9**. Lesson 8.3 gets there in one line.", 22),
    ], section=secs[2], notes="""
[10:35–12:00] Now the parabola. The steps are the same, but this time we add squares, and we need the formula for a sum of squares. You can check it with n equals 3: 1 plus 4 plus 9 is 14, and the formula gives 14 too.
Put it in, and simplify. We get nine halves, times 1 plus 1 over n, times 2 plus 1 over n. In the limit, both small fractions disappear. Nine halves times 1 times 2 is 9. Not about 9. Exactly 9.
That was a lot of work for one area. Don't worry. In Lesson 8.3, you'll find the same number in one line.""")

    d.frame("When you only have measurements", [
        ("text", "A tank leaks. Someone reads the rate every 2 minutes. How much water is lost in 8 minutes?", 21),
        ("table", ["Time (min)", "0", "2", "4", "6", "8"], [["Rate (L/min)", "12", "9", "7", "4", "3"]], [3, 1.6, 1.6, 1.6, 1.6, 1.6]),
        ("eq", r"L_4 = 2(12 + 9 + 7 + 4) = 64 \qquad R_4 = 2(9 + 7 + 4 + 3) = 46", "L₄ = 64, R₄ = 46", 25),
        ("text", "If the rate falls the whole time, between **46 and 64 liters** are lost. The left sum is larger here, because the rate is decreasing.", 21),
    ], section=secs[3], notes="""
[12:00–13:05] Often there's no formula at all, just a list of readings. Rectangles don't mind. This tank leaks, and someone writes down the rate every 2 minutes. So the width is 2.
For the left sum, use all readings but the last one: 64 liters. For the right sum, use all but the first: 46 liters. The rate goes down, so this time the left sum is too large, and the right sum is too small. The lost water is somewhere between.""")

    d.frame("AI connection: the energy of a training run", [
        ("bullets", [
            "Training a model takes electrical power, and the power changes from hour to hour.",
            "**Energy is the area under the power graph**: kilowatts times hours gives kWh.",
        ], 21),
        ("block", "example", "4 hours of training, with one reading in the middle of each hour", [
            ("eq", r"M_4 = 1 \cdot (0.3 + 0.6 + 0.7 + 0.4) = 2 \text{ kWh}", "2 kWh"),
            "At ₱12 per kWh, the run costs about ₱24.",
        ], 21),
        ("text", "The energy use of large models is estimated in the same way, with many more readings.", 21),
    ], notes="""
[13:05–14:00] Here's a real use of this in AI. Training a model uses a lot of electricity. The power changes all the time, so you can't just multiply. The energy is the area under the power graph.
Our small example runs for 4 hours, and we read the meter in the middle of each hour. Those are midpoints. Add them, times a width of 1 hour: 2 kilowatt-hours, about 24 pesos. For large models people do the same, with a reading every few seconds.""")

    d.frame("Rectangle sums in Python", [
        ("cols", [
            ("bullets", [
                "**np.arange(n)** numbers the strips.",
                "Add half a width to get the midpoints.",
                "Add all the heights and multiply by the width.",
            ], 21),
        ], [
            ("code", "import numpy as np\n\na, b, n = 0, 3, 300\ndx = (b - a) / n\nleft = a + dx * np.arange(n)\nmid = left + dx / 2\nprint(round((left**2).sum() * dx, 4))\nprint(round((mid**2).sum() * dx, 4))", "8.9551\n9.0"),
        ]),
    ], notes="""
[14:00–14:40] In Python, 300 rectangles are as easy as three. Compute all the left ends at once, square them, add, and multiply by the width. The left sum is about 8.955. With midpoints we get 9.0, rounded to four decimals.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: a midpoint sum with 8 rectangles.",
        ], 20),
        ("bullets", [
            "The area under the graph of a rate is a total.",
            "Estimate it with rectangles: left, right or midpoint sums.",
            "For an increasing function, the area is between the left and the right sum.",
            "The limit of the sums is the exact area.",
        ], 20),
    ], notes="""
[14:40–15:15] Your turn. Do the check questions, run the tutorial, and write a midpoint sum yourself.
Remember: the area under a rate is a total. Rectangles estimate it, and a limit makes it exact. In the next lesson, this limit gets its own symbol, and we find out what happens below the axis.""")
    return d


# ------------------------------------------------------------------ Lesson 8.2
def lesson_8_2():
    d = Deck(COURSE, "The definite integral", "Week 8 · Lesson 8.2")
    secs = ["One symbol for the limit", "Signed area", "Rules for integrals"]

    d.title_slide("The definite integral", TOPIC, notes="""
[0:00–0:30] In the last lesson, we found an area as a limit of sums. That works, but it's long to write. In this lesson, you'll learn the symbol for it, the integral. You'll see what happens when a graph goes below the axis. And you'll learn a few rules that save a lot of work.""")

    d.outline(secs, notes="""
[0:30–0:45] Three parts: the symbol and how to read it, signed area, and the rules.""")

    d.frame("The definite integral", [
        ("block", "block", "Definition", [
            ("eq", r"\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{i=1}^{n} f(x_i)\,\Delta x", "the integral of f from a to b is the limit of the sums"),
        ], 23),
        ("table", ["Part", "Name", "In the sum"], [
            ["∫", "integral sign, a stretched S", "“sum”"],
            ["a and b", "limits of integration", "where the strips begin and end"],
            ["f(x)", "integrand", "the height of a rectangle"],
            ["dx", "tells you the variable", "the width Δx, made very thin"],
        ], [1.9, 4.9, 5.3]),
    ], section=secs[0], notes="""
[0:45–2:10] This is the definite integral. Read it as: the integral of f from a to b. It looks new, but every part comes from the sum.
The long sign is a stretched letter S, for sum. The numbers a and b say where the strips begin and end. F of x is the height of a rectangle. And d x reminds you of delta x, the width, when it gets very thin.
The result is a number. And the limit must exist, and be the same for every choice of points. When is that true?""")

    d.frame("When does it exist, and how to read it", [
        ("block", "block", "Theorem", [
            "If f is **continuous** from a to b, then its integral from a to b exists. A few jumps are fine too, if the values stay bounded.",
        ], 21),
        ("block", "example", "From words to an integral", [
            ("eq", r"\text{the area under } x^2 \text{ from 0 to 3:} \qquad \int_0^3 x^2\,dx = 9", "∫ x² dx from 0 to 3 = 9"),
            ("eq", r"\text{water pumped from minute 2 to 10:} \qquad \int_2^{10} r(t)\,dt", "∫ r(t) dt from 2 to 10"),
        ], 21),
        ("text", "The letter does not matter: with t in place of x, the first integral is still 9.", 21),
    ], section=secs[0], notes="""
[2:10–3:15] The good news: if the function is continuous, the integral always exists. A few jumps don't hurt either. You integrate the pieces and add them.
Let's translate. The area under x squared from 0 to 3 is the integral from 0 to 3 of x squared, d x. We know it's 9. If a pump runs at the rate r of t, then the water it moves from minute 2 to minute 10 is the integral of the rate.
And the letter inside doesn't matter. Call it x or t, the number is the same.""")

    d.frame("Integrals from geometry", [
        ("cols", [
            ("eq", r"\int_1^5 3\,dx = 4 \cdot 3 = 12", "rectangle: 12", 24),
            ("eq", r"\int_0^4 2x\,dx = \frac{1}{2} \cdot 4 \cdot 8 = 16", "triangle: 16", 24),
            ("eq", r"\int_0^3 \sqrt{9 - x^2}\,dx = \frac{9\pi}{4} \approx 7.07", "quarter circle: 9π/4", 24),
            ("text", "A rectangle, a triangle, and a **quarter of a circle** with radius 3.", 21),
        ], [
            ("plot", 3.8, dict(x=(-0.5, 3.7), y=(-0.5, 3.6), polys=[under(lambda x: math.sqrt(max(0, 9 - x * x)), 0, 3, GOLD_FILL)],
                               paths=[([(3 * math.sin(math.pi * i / 80), 3 * math.cos(math.pi * i / 80)) for i in range(41)], MAROON, 3)], labels=[(1.2, 1.2, "9π/4", INK)], aspect=1.02)),
        ]),
    ], section=secs[0], notes="""
[3:15–4:25] If the graph makes a simple shape, you don't need a limit. A constant 3 from 1 to 5 is a rectangle: 4 wide, 3 high, so 12. Two x from 0 to 4 is our triangle: 16.
And the root of 9 minus x squared? Square both sides, and you get x squared plus y squared equals 9. That's a circle with radius 3. From 0 to 3 it's a quarter of it, so the integral is 9 pi over 4. Always ask first: is this a shape I know?""")

    fall = lambda x: 4 - x  # noqa: E731
    d.frame("Theorem: the integral is a signed area", [
        ("cols", [
            ("block", "block", "Below the axis, area counts as negative", [
                "**Integral = area above the axis − area below the axis**",
            ], 21),
            ("eq", r"\int_0^6 (4 - x)\,dx = 8 - 2 = 6", "8 − 2 = 6", 25),
            ("text", "**Why:** where f(x) is negative, the height in the sum is negative, so the rectangle is subtracted.", 21),
        ], [
            ("plot", 4.0, dict(x=(-0.7, 7.2), y=(-3, 5), polys=[under(fall, 0, 4, GOLD_FILL), under(fall, 4, 6, ORANGE_FILL)], curves=[(fall, -0.5, 6.9, MAROON)],
                               labels=[(1.3, 1.3, "+ 8", INK), (5.45, -0.55, "− 2", INK)], tick=2, aspect=1.2)),
        ]),
    ], section=secs[1], notes="""
[4:25–5:50] Now, what if the graph goes below the axis? Then f of x is negative. A negative height times a positive width gives a negative number. So these rectangles are subtracted.
That means the integral is the area above the axis minus the area below it. We call it a signed area.
Take 4 minus x, from 0 to 6. The line crosses the axis at 4. Before that, there's a triangle with the area 8. After it, there's a small triangle below the axis, with the area 2. So the integral is 8 minus 2, which is 6.""")

    d.frame("Integral or total area?", [
        ("block", "alert", "Two different questions about 4 − x from 0 to 6", [
            "The **integral** is 8 − 2 = 6.",
            "The **total area** between the graph and the axis is 8 + 2 = 10. For it, split where the graph crosses the axis.",
        ], 21),
        ("block", "example", "When everything cancels", [
            ("eq", r"\int_{-2}^{2} x^3\,dx = 0 \qquad \int_{-3}^{3} x^2\,dx = 2 \cdot 9 = 18", "0 and 18"),
            "x³ has the same shape on both sides of 0, once below the axis and once above. x² is above the axis on both sides.",
        ], 21),
    ], section=secs[1], notes="""
[5:50–7:05] This is a common mistake in exams, so read the question carefully. If it asks for the integral, the answer is 6. If it asks for the total area, then nothing is subtracted: 8 plus 2 is 10. To get a total area, split the interval where the graph crosses the axis.
Sometimes everything cancels. The graph of x cubed looks the same on both sides, but once below and once above. So its integral from negative 2 to 2 is 0. For x squared, both sides are above the axis. So you get twice the area: 18.""")

    d.frame("Theorem: sums and constant factors", [
        ("eq", r"\int_a^b (f(x) + g(x))\,dx = \int_a^b f(x)\,dx + \int_a^b g(x)\,dx", "the integral of a sum is the sum of the integrals", 24),
        ("eq", r"\int_a^b c\,f(x)\,dx = c \int_a^b f(x)\,dx", "a constant factor comes out", 24),
        ("block", "example", "Build it from known parts", [
            ("eq", r"\int_0^3 x^2\,dx = 9 \qquad \int_0^3 x\,dx = 4.5 \qquad \int_0^3 1\,dx = 3", "9, 4.5 and 3"),
            ("eq", r"\int_0^3 (2x^2 - 4x + 1)\,dx = 2 \cdot 9 - 4 \cdot 4.5 + 3 = 3", "18 − 18 + 3 = 3"),
        ], 20),
    ], section=secs[2], notes="""
[7:05–8:25] Now the rules. An integral is a limit of sums, so it behaves like a sum. You can integrate a sum term by term, and you can take a constant factor out.
That lets you build new integrals from old ones. We know the integral of x squared from 0 to 3: it's 9. Under x there's a triangle: 4.5. Under 1 there's a rectangle: 3. So for 2 x squared minus 4 x plus 1, take 2 times 9, minus 4 times 4.5, plus 3. That's 3. No limits needed.""")

    d.frame("Theorem: joining and reversing", [
        ("block", "block", "Side by side, integrals add up", [
            ("eq", r"\int_a^c f(x)\,dx + \int_c^b f(x)\,dx = \int_a^b f(x)\,dx", "from a to c plus from c to b is from a to b"),
            ("eq", r"\int_a^a f(x)\,dx = 0 \qquad \int_b^a f(x)\,dx = -\int_a^b f(x)\,dx", "zero width gives 0, and reversing changes the sign"),
        ], 21),
        ("block", "example", "The integral from 0 to 5 is 10, and from 0 to 2 it is 4", [
            ("eq", r"\int_2^5 f(x)\,dx = 10 - 4 = 6 \qquad \int_5^2 f(x)\,dx = -6", "6 and −6"),
        ], 21),
    ], section=secs[2], notes="""
[8:25–9:40] Two pieces side by side make the whole. From a to c, plus from c to b, is from a to b. If the interval has no width, the integral is 0. And if you go from right to left, the sign changes, because the width delta x is negative.
Use it like a puzzle. From 0 to 5 the integral is 10. From 0 to 2 it's 4. So the missing piece, from 2 to 5, must be 6. And backward, from 5 to 2, it's negative 6.""")

    corner = lambda x: abs(x - 2)  # noqa: E731
    d.frame("Split at the corner", [
        ("cols", [
            ("eq", r"\int_0^5 |x - 2|\,dx", "∫ |x − 2| dx from 0 to 5", 26),
            ("bullets", [
                "The graph has a corner at x = 2, so split there.",
                "From 0 to 2: a triangle, ½ · 2 · 2 = 2.",
                "From 2 to 5: a triangle, ½ · 3 · 3 = 4.5.",
            ], 21),
            ("text", "The integral is 2 + 4.5 = **6.5**.", 22),
        ], [
            ("plot", 3.8, dict(x=(-0.6, 5.7), y=(-0.7, 4), polys=[under(corner, 0, 2, GOLD_FILL), under(corner, 2, 5, ORANGE_FILL)], paths=[([(0, 2), (2, 0), (5, 3)], MAROON, 3)],
                               labels=[(0.6, 0.6, "2", INK), (4.2, 0.8, "4.5", INK)], aspect=1.25)),
        ]),
    ], section=secs[2], notes="""
[9:40–10:40] Splitting also helps with corners. The absolute value of x minus 2 has a corner at 2. So cut the interval there. On the left there's a triangle with the area 2. On the right there's a larger one with the area 4.5. Together that's 6.5.""")

    d.frame("Theorem: between two rectangles", [
        ("block", "block", "If m ≤ f(x) ≤ M for all x from a to b", [
            ("eq", r"m(b - a) \le \int_a^b f(x)\,dx \le M(b - a)", "m(b − a) ≤ integral ≤ M(b − a)"),
        ], 22),
        ("block", "example", "A quick check of size", [
            ("eq", r"\int_0^2 \sqrt{1 + x^3}\,dx", "∫ √(1 + x³) dx from 0 to 2"),
            "The function goes up from 1 to 3, so the integral is between 1 · 2 = 2 and 3 · 2 = 6. (A computer gives about 3.24.)",
        ], 21),
        ("text", "If your answer is outside this range, look for a mistake.", 21),
    ], section=secs[2], notes="""
[10:40–11:45] The last rule is a quick check. If the function is never below m and never above M, then its graph is between two rectangles. So the integral is between their areas.
Try this one. The root of 1 plus x cubed is hard to integrate. But it goes up from 1 to 3. The interval has the length 2. So the integral must be between 2 and 6. If you ever get 15, or a negative number, you know that something went wrong.""")

    e3, e2 = (lambda x: abs(x - 3)), (lambda x: abs(x - 2))
    d.frame("AI connection: the error over all inputs", [
        ("text", "The right answer for the input x is x itself, for every x from 0 to 4. A very simple model always answers with the same number c.", 20),
        ("cols", [
            ("plot", 2.5, dict(x=(-0.4, 4.5), y=(-0.6, 3.4), polys=[under(e3, 0, 3, ORANGE_FILL), under(e3, 3, 4, ORANGE_FILL)], paths=[([(0, 3), (3, 0), (4, 1)], MAROON, 3)], labels=[(2.9, 2.6, "c = 3", INK)], aspect=1.7)),
            ("text", "Total error: 4.5 + 0.5 = **5**", 21),
        ], [
            ("plot", 2.5, dict(x=(-0.4, 4.5), y=(-0.6, 3.4), polys=[under(e2, 0, 2, ORANGE_FILL), under(e2, 2, 4, ORANGE_FILL)], paths=[([(0, 2), (2, 0), (4, 2)], MAROON, 3)], labels=[(2.2, 2.6, "c = 2", INK)], aspect=1.7)),
            ("text", "Total error: 2 + 2 = **4**, better", 21),
        ]),
        ("text", "An integral is a sum over **every** possible input, not only over the examples you have.", 21),
    ], notes="""
[11:45–13:10] In Lesson 7.3, we added the errors over two examples. But what if every input between 0 and 4 can happen? Then the sum becomes an integral.
Here's a very lazy model. The right answer for x is x, but the model always says the same number c. Its error is the distance between x and c. If it always says 3, the total error is the area of these two triangles: 5. If it always says 2, the total is 4. So 2 is the better answer.
You'll see integrals in many machine learning formulas. Now you know how to read them: a sum over every possible input.""")

    d.frame("Integrals in Python", [
        ("cols", [
            ("bullets", [
                "Many thin midpoint rectangles give the value to several decimals.",
                "Negative heights are subtracted automatically.",
                "With **abs** you get the total area.",
            ], 21),
        ], [
            ("code", "import numpy as np\n\nn = 10000\ndx = 6 / n\nx = dx * (np.arange(n) + 0.5)\nf = 4 - x\nprint(round((f * dx).sum(), 4))\nprint(round((abs(f) * dx).sum(), 4))", "6.0\n10.0"),
        ]),
    ], notes="""
[13:10–13:50] In Python, a large sum of rectangles is almost an integral. Here are 10,000 of them for 4 minus x. The heights after 4 are negative, so they're subtracted automatically, and we get 6. With the absolute value, nothing is subtracted, and we get the total area, 10.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: an integral from two triangles.",
        ], 20),
        ("bullets", [
            "The definite integral is the limit of rectangle sums. It is a number.",
            "Area below the axis counts as negative.",
            "Integrate term by term, take constant factors out, and split intervals where it helps.",
        ], 20),
    ], notes="""
[13:50–14:25] Your turn. Do the check questions, run the tutorial, and find an integral with two triangles.
Remember: an integral is a limit of sums. Above the axis counts as plus, below as minus. And you can split and combine integrals. In the next lesson comes the big one: the theorem that connects integrals with derivatives.""")
    return d


# ------------------------------------------------------------------ Lesson 8.3
def lesson_8_3():
    d = Deck(COURSE, "The fundamental theorem", "Week 8 · Lesson 8.3")
    secs = ["Antiderivatives", "An area that grows", "The shortcut"]

    d.title_slide("Antiderivatives and the fundamental theorem", TOPIC, notes="""
[0:00–0:35] Derivatives are about slopes. Integrals are about areas. They look like two separate subjects. In this lesson, you'll see that each one undoes the other. That's so important that it's called the fundamental theorem of calculus. And it turns a long limit into one line.""")

    d.outline(secs, notes="""
[0:35–0:50] Three parts: going backward from a derivative, watching an area grow, and the shortcut for integrals.""")

    d.frame("Going backward", [
        ("block", "block", "Antiderivative", [
            "F is an **antiderivative** of f on an interval if F'(x) = f(x) for every x in it.",
        ], 21),
        ("block", "example", "Guess, then check by differentiating", [
            ("eq", r"3x^2: \; F(x) = x^3 \qquad x^2: \; F(x) = \frac{x^3}{3} \qquad e^x: \; F(x) = e^x", "x³, x³/3 and eˣ"),
        ], 21),
        ("block", "block", "Theorem: two antiderivatives differ only by a constant", [
            "x², x² + 5 and x² − 1 all have the derivative 2x. **Why only a constant?** The difference has slope 0 everywhere, so it never goes up or down.",
        ], 21),
    ], section=secs[0], notes="""
[0:50–2:20] Let's turn the question from Week 6 around. I give you the derivative, and you find the function. Which function has the derivative 3 x squared? x cubed. Which one has the derivative x squared? x cubed over 3. A function like this is called an antiderivative. And you can always check it: differentiate, and see if you get back what you started with.
But there's more than one answer. x squared, x squared plus 5, x squared minus 1: they all have the derivative 2 x. The constant disappears. Can they differ by more than a constant? No. The difference of two antiderivatives has slope 0 everywhere. So it's constant.""")

    d.frame("Theorem: basic antiderivatives", [
        ("eq", r"\int f(x)\,dx = F(x) + C", "the indefinite integral: all antiderivatives of f", 24),
        ("block", "block", "Raise the power by 1 and divide by the new power", [
            ("eq", r"\int x^n\,dx = \frac{x^{n+1}}{n + 1} + C \qquad (n \ne -1)", "power rule backward"),
            ("eq", r"\int \frac{1}{x}\,dx = \ln |x| + C \qquad \int e^x\,dx = e^x + C \qquad \int e^{kx}\,dx = \frac{1}{k}\,e^{kx} + C", "1/x, eˣ and e^(kx)"),
        ], 21),
        ("text", "Sums and constant factors work term by term, as in Lesson 8.2. (In the last formula, k is not 0.)", 21),
    ], section=secs[0], notes="""
[2:20–3:35] We write all antiderivatives together like this: the integral sign without limits, and plus C at the end. This is called the indefinite integral.
Here are the ones you need. For a power, go backward: raise the power by 1, and divide by the new power. That fails for x to the negative 1, because you would divide by 0. For 1 over x, the antiderivative is the logarithm. e to the x stays e to the x. And for e to the k x, divide by k, because the chain rule would multiply by k.""")

    d.frame("Worked examples", [
        ("block", "example", "Term by term", [
            ("eq", r"\int (6x^2 - 4x + 5)\,dx = 2x^3 - 2x^2 + 5x + C", "2x³ − 2x² + 5x + C"),
            "Check: the derivative is 6x² − 4x + 5.",
        ], 20),
        ("block", "example", "Roots and fractions are powers (for x > 0)", [
            ("eq", r"\int \left(\sqrt{x} + \frac{1}{x^2}\right)dx = \int (x^{1/2} + x^{-2})\,dx = \frac{2}{3}\,x^{3/2} - \frac{1}{x} + C", "⅔ x^(3/2) − 1/x + C"),
        ], 20),
        ("block", "example", "Find the constant: F'(x) = 3x² and F(1) = 5", [
            "F(x) = x³ + C, and 1 + C = 5 gives C = 4. So F(x) = x³ + 4.",
        ], 20),
    ], section=secs[0], notes="""
[3:35–5:00] Three examples. First, a polynomial. 6 x squared becomes 6 times x cubed over 3, so 2 x cubed. Negative 4 x becomes negative 2 x squared. And 5 becomes 5 x. Differentiate it to check.
Second, roots and fractions. Write them as powers first. The root of x is x to the one half. Raise the power to three halves, and divide by three halves. That's the same as times two thirds.
Third, if you know one value of the function, you can find C. Here F of 1 is 5, so C is 4.""")

    d.frame("There is no product rule for integrals", [
        ("block", "alert", "You may not integrate the factors one by one", [
            ("eq", r"x \cdot x = x^2 \text{ has the antiderivative } \frac{x^3}{3}\text{, not } \frac{x^2}{2} \cdot \frac{x^2}{2} = \frac{x^4}{4}", "x³/3, not x⁴/4"),
        ], 21),
        ("block", "example", "Multiply out first, then integrate", [
            ("eq", r"\int x(x + 2)\,dx = \int (x^2 + 2x)\,dx = \frac{x^3}{3} + x^2 + C", "x³/3 + x² + C"),
        ], 21),
    ], section=secs[0], notes="""
[5:00–5:50] A warning. For derivatives there's a product rule. For integrals, there isn't one like it. If you integrate x times x factor by factor, you get x to the fourth over 4. But x times x is x squared, and that gives x cubed over 3. So with a product, multiply out first, and then go term by term.""")

    d.frame("An area that grows", [
        ("cols", [
            ("text", "Fix the left end a and let the right end x move:", 21),
            ("eq", r"A(x) = \int_a^x f(t)\,dt", "A(x) is the area from a to x", 25),
            ("block", "example", "f(t) = 2t and a = 0", [
                ("eq", r"A(x) = \frac{1}{2} \cdot x \cdot 2x = x^2", "A(x) = x²"),
                ("eq", "A'(x) = 2x = f(x)", "the derivative is f again"),
            ], 21),
        ], [
            ("plot", 4.0, dict(x=(-0.5, 4.3), y=(-0.9, 8.3), polys=[([(0, 0), (2.6, 5.2), (2.6, 0)], GOLD_FILL)], curves=[(lambda x: 2 * x, 0, 4, MAROON)], paths=[([(2.6, 0), (2.6, 5.2)], ORANGE_INK, 3)],
                               labels=[(1.75, 1.3, "A(x)", INK), (2.6, -0.5, "x", INK), (3.05, 7.2, "2t", MAROON)], tick=0, aspect=1.12)),
        ]),
    ], section=secs[1], notes="""
[5:50–7:10] Now back to areas. Fix the left end, and let the right end move. As x moves to the right, the area grows. So the area is a function of x. Call it A of x. Inside we write t, because x is already used for the right end.
Take f of t equals 2 t. The area from 0 to x is a triangle, with base x and height 2 x. So it's x squared. And now the surprise. Differentiate the area. You get 2 x. That's the function we started with! Is that an accident?""")

    bump = lambda x: 1.2 + 0.9 * x - 0.13 * x * x  # noqa: E731
    d.frame("The fundamental theorem, part 1", [
        ("cols", [
            ("block", "block", "Theorem (for a continuous f)", [
                ("eq", r"A'(x) = \frac{d}{dx} \int_a^x f(t)\,dt = f(x)", "A'(x) = f(x)"),
                "**The area grows at the rate given by the height.**",
            ], 21),
            ("bullets", [
                "The new strip has the width h and a height of about f(x).",
                "So A(x + h) − A(x) ≈ f(x) · h.",
                "Divide by h, and let h go to 0.",
            ], 21),
        ], [
            ("plot", 4.0, dict(x=(-0.5, 5.6), y=(-0.6, 3.6), polys=[under(bump, 0, 3.4, GOLD_FILL), under(bump, 3.4, 3.9, ORANGE_FILL)], curves=[(bump, 0, 5.4, MAROON)],
                               labels=[(1.6, 1, "A(x)", INK), (3.4, -0.3, "x", INK), (4.15, -0.3, "x + h", INK), (4.55, 1.3, "f(x) · h", ORANGE_INK)], tick=0, aspect=1.12)),
        ]),
    ], section=secs[1], notes="""
[7:10–8:50] It's no accident. This is part 1 of the fundamental theorem of calculus. The derivative of the area function is the function itself. In words: the area grows at the rate given by the height.
Look at the picture. Move the right end a little, from x to x plus h. The area gets one new strip, the orange one. It's h wide, and about f of x high. So the area grows by about f of x times h. Divide by h, and let h go to 0. Because f is continuous, the estimate becomes exact.
Think of filling a tank. The faster the water flows in, the faster the total grows. On the lesson page, you can move x and compare the height with the slope of the area.""")

    d.frame("The fundamental theorem, part 2", [
        ("block", "block", "If f is continuous from a to b and F is any antiderivative of f", [
            ("eq", r"\int_a^b f(x)\,dx = \left[ F(x) \right]_a^b = F(b) - F(a)", "F(b) − F(a)"),
        ], 23),
        ("text", "**Why:** by part 1, A is an antiderivative too, so A(x) = F(x) + C. And A(a) = 0 gives C = −F(a).", 21),
        ("block", "example", "The parabola in one line", [
            ("eq", r"\int_0^3 x^2\,dx = \left[ \frac{x^3}{3} \right]_0^3 = \frac{27}{3} - 0 = 9", "27/3 − 0 = 9"),
        ], 21),
    ], section=secs[2], notes="""
[8:50–10:20] And here's the shortcut, part 2. To find an integral from a to b, find any antiderivative. Put in b, put in a, and subtract. That's all.
Why does it work? By part 1, the area function A is an antiderivative of f. So it differs from F only by a constant. At the left end, the area is 0, and that tells us the constant.
Now remember the parabola. In Lesson 8.1 we needed a formula for a sum of squares and a limit. Now: x cubed over 3, from 0 to 3. That's 27 over 3, which is 9. One line. And you don't need plus C here, because it cancels when you subtract.""")

    d.frame("Definite integrals", [
        ("block", "example", "Antiderivative, right end minus left end", [
            ("eq", r"\int_1^4 (3x^2 - 2x)\,dx = \left[ x^3 - x^2 \right]_1^4 = 48 - 0 = 48", "48"),
            ("eq", r"\int_1^e \frac{1}{x}\,dx = \left[ \ln x \right]_1^e = 1 - 0 = 1", "1"),
            ("eq", r"\int_0^1 e^{2x}\,dx = \left[ \frac{1}{2}\,e^{2x} \right]_0^1 = \frac{e^2 - 1}{2} \approx 3.19", "about 3.19"),
            ("eq", r"\int_0^6 (4 - x)\,dx = \left[ 4x - \frac{x^2}{2} \right]_0^6 = 24 - 18 = 6", "6"),
        ], 21),
    ], section=secs[2], notes="""
[10:20–11:45] Four more. First, x cubed minus x squared. At 4 it's 64 minus 16, so 48. At 1 it's 0. The answer is 48.
Second, 1 over x from 1 to e. The logarithm of e is 1, and the logarithm of 1 is 0. So the area is exactly 1.
Third, e to the 2 x. Don't forget the factor one half. At the left end, e to the 0 is 1, not 0. That's a common mistake.
And the last one is the line from Lesson 8.2. There, two triangles gave us 6. The theorem says 6 too.""")

    para = lambda x: x * x - 4  # noqa: E731
    d.frame("Two things to watch", [
        ("cols", [
            ("block", "example", "x² − 4 from 0 to 3: integral and total area", [
                ("eq", r"\int_0^3 (x^2 - 4)\,dx = 9 - 12 = -3", "integral −3"),
                ("eq", r"\text{total area} = \frac{16}{3} + \frac{7}{3} = \frac{23}{3}", "total area 23/3"),
                "Split at x = 2, where the graph crosses the axis.",
            ], 20),
        ], [
            ("plot", 3.0, dict(x=(-0.6, 3.6), y=(-4.7, 5.6), polys=[under(para, 0, 2, ORANGE_FILL), under(para, 2, 3, GOLD_FILL)], curves=[(para, 0, 3.05, MAROON)], labels=[(0.85, -1.8, "16/3", INK), (2.8, 1.1, "7/3", INK)], tick=2, aspect=1.5)),
        ]),
        ("block", "alert", "The function must be continuous from a to b", [
            "For 1/x² from −1 to 1, the shortcut would give −2. But the function is always positive! It has no value at 0 and grows without bound there, so the theorem does not apply.",
        ], 20),
    ], section=secs[2], notes="""
[11:45–13:00] Two things to watch. First, the theorem gives the integral, the signed area. For x squared minus 4, from 0 to 3, that's negative 3. If you want the total area, split at 2, where the graph crosses the axis. That gives 16 thirds plus 7 thirds, so 23 thirds.
Second, check that the function is continuous. For 1 over x squared from negative 1 to 1, the shortcut would give negative 2. But this function is always positive. A negative area makes no sense. The problem is x equals 0, where the function shoots up without end. The theorem doesn't apply there.""")

    d.frame("AI connection: the integral of the sigmoid", [
        ("cols", [
            ("text", "The top of the fraction is the derivative of the bottom:", 20),
            ("eq", r"\sigma(x) = \frac{1}{1 + e^{-x}} = \frac{e^x}{1 + e^x}", "σ(x) = eˣ/(1 + eˣ)", 23),
            ("eq", r"(\ln(1 + e^x))' = \frac{e^x}{1 + e^x} = \sigma(x)", "so ln(1 + eˣ) is an antiderivative", 23),
            ("text", "ln(1 + eˣ) is called **softplus**. Some neural networks use it as a building block.", 20),
            ("eq", r"\int_0^2 \sigma(x)\,dx = \ln(1 + e^2) - \ln 2 \approx 1.43", "about 1.43", 21),
        ], [
            ("plot", 4.0, dict(x=(-3.4, 3.4), y=(-0.6, 3.5), polys=[under(lambda x: 1 / (1 + math.exp(-x)), 0, 2, GOLD_FILL)],
                               curves=[(lambda x: math.log(1 + math.exp(x)), -3.3, 3.3, MAROON), (lambda x: 1 / (1 + math.exp(-x)), -3.3, 3.3, ORANGE_INK)],
                               labels=[(1.1, 2.6, "softplus", MAROON), (-2.3, 0.75, "sigmoid", ORANGE_INK)], aspect=1.15)),
        ]),
    ], notes="""
[13:00–14:15] Here's the sigmoid from Week 6. Multiply the top and the bottom by e to the x. Now look: the top is exactly the derivative of the bottom. So by the chain rule, the logarithm of 1 plus e to the x has the sigmoid as its derivative.
This function is called softplus, and some neural networks use it. The fundamental theorem connects the two curves. The slope of softplus is the sigmoid. And the area under the sigmoid, the shaded part, is the change in softplus: about 1.43 from 0 to 2.""")

    d.frame("The theorem in Python", [
        ("cols", [
            ("bullets", [
                "**np.polyint** finds an antiderivative of a polynomial, with C = 0.",
                "Two values of F do the work of thousands of rectangles.",
            ], 21),
        ], [
            ("code", "import numpy as np\n\np = [3, -2, 0]      # 3x^2 - 2x\nP = np.polyint(p)\nprint(P)\nprint(np.polyval(P, 4)\n      - np.polyval(P, 1))", "[ 1. -1.  0.  0.]\n48.0"),
        ]),
    ], notes="""
[14:15–14:50] For polynomials, NumPy goes backward for you. Polyint gives the antiderivative: x cubed minus x squared. Put in 4, put in 1, and subtract: 48.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: one integral with an antiderivative.",
        ], 20),
        ("bullets", [
            "An antiderivative goes backward. Check it by differentiating.",
            "Part 1: the area grows at the rate given by the height.",
            "Part 2: the integral from a to b is F(b) − F(a).",
            "The function must be continuous from a to b.",
        ], 20),
    ], notes="""
[14:50–15:25] Your turn. Do the check questions, run the tutorial, and compute one integral with an antiderivative.
Remember: go backward, put in the right end, put in the left end, and subtract. In the last lesson of this topic, we use integrals: for totals, for areas between curves, and for averages.""")
    return d


# ------------------------------------------------------------------ Lesson 8.4
def lesson_8_4():
    d = Deck(COURSE, "Using integrals", "Week 8 · Lesson 8.4")
    secs = ["Net change", "Area between curves", "The average value"]

    d.title_slide("Using integrals", TOPIC, notes="""
[0:00–0:30] You can now compute integrals in a few lines. So what are they good for? In this lesson, we use them for three things: the total change of something, the area between two curves, and the average of infinitely many values. And at the end, you'll see the idea that leads to probability.""")

    d.outline(secs, notes="""
[0:30–0:45] Three parts: net change, area between curves, and the average value.""")

    d.frame("Theorem: net change", [
        ("block", "block", "The integral of a rate of change is the change itself", [
            ("eq", r"\int_a^b F'(x)\,dx = F(b) - F(a)", "F(b) − F(a)"),
            "Final value = starting value + integral of the rate.",
        ], 22),
        ("block", "example", "A tank holds 10 liters. Water flows at the rate 12 − 2t L/min for 8 minutes.", [
            ("eq", r"\int_0^8 (12 - 2t)\,dt = \left[ 12t - t^2 \right]_0^8 = 96 - 64 = 32", "32 liters"),
            "At the end the tank holds 10 + 32 = **42 liters**. (36 flow in, then 4 flow out.)",
        ], 21),
    ], section=secs[0], notes="""
[0:45–2:10] This is the fundamental theorem again, read in a new way. On the left is the integral of a rate of change. On the right is the change. So if you know how fast something changes, the integral tells you how much it changed.
A tank starts with 10 liters. Water flows in at 12 minus 2 t liters per minute. After 6 minutes, the rate is negative, so water flows out. What's in the tank after 8 minutes? Integrate the rate: 96 minus 64 is 32. Add the 10 liters from the start: 42.""")

    vel = lambda t: t * t - 4 * t + 3  # noqa: E731
    d.frame("Where you end up, and how far you went", [
        ("cols", [
            ("text", "A robot has the velocity v(t) = t² − 4t + 3 for 3 seconds.", 21),
            ("eq", r"\int_0^3 v(t)\,dt = \left[ \frac{t^3}{3} - 2t^2 + 3t \right]_0^3 = 0", "change of position 0", 22),
            ("bullets", [
                "**Change of position:** 0. It is back at the start.",
                "**Distance:** forward 4/3 until t = 1, then back 4/3. Together 8/3 ≈ 2.67 m.",
                "For a distance, split where v changes its sign.",
            ], 20),
        ], [
            ("plot", 3.9, dict(x=(-0.5, 3.6), y=(-1.5, 3.5), polys=[under(vel, 0, 1, GOLD_FILL), under(vel, 1, 3, ORANGE_FILL)], curves=[(vel, 0, 3.1, MAROON)], labels=[(0.32, 0.65, "4/3", INK), (2, -0.68, "4/3", INK)], aspect=1.1)),
        ]),
    ], section=secs[0], notes="""
[2:10–3:40] Be careful with movement. This robot has the velocity t squared minus 4 t plus 3. The integral from 0 to 3 is 0. Does that mean it didn't move? No. It means that it's back where it started.
Look at the graph. In the first second the velocity is positive, and the robot goes forward by 4 thirds of a meter. Then the velocity is negative, and it goes back by the same amount. So the change of position is 0, but the distance is 8 thirds.
The integral of a rate gives the net change. For the total, split where the sign changes.""")

    top = lambda x: x + 2  # noqa: E731
    d.frame("Theorem: the area between two curves", [
        ("cols", [
            ("block", "block", "If f(x) ≥ g(x) from a to b", [
                ("eq", r"A = \int_a^b (f(x) - g(x))\,dx", "∫ (f(x) − g(x)) dx"),
                "**Upper curve minus lower curve.**",
            ], 21),
            ("bullets", [
                "Cut the region into thin vertical strips.",
                "Each strip reaches from g(x) up to f(x), so its height is the difference.",
                "This also works below the axis.",
            ], 21),
        ], [
            ("plot", 4.0, dict(x=(-2.1, 3), y=(-0.7, 5.6), polys=[under(top, -1, 2, GOLD_FILL, square), ([(0.65, 0.4225), (0.65, 2.65), (0.8, 2.8), (0.8, 0.64)], ORANGE_INK)],
                               curves=[(square, -2.1, 2.35, MAROON), (top, -2.1, 3, ORANGE_INK)], points=[(-1, 1, "", "left"), (2, 4, "", "right")], labels=[(-1.35, 3.2, "x²", MAROON), (2.5, 3.6, "x + 2", ORANGE_INK)], aspect=1.12)),
        ]),
    ], section=secs[1], notes="""
[3:40–4:50] Next: the area between two curves. Cut the region into thin strips, as always. Each strip goes from the lower curve up to the upper curve. So its height is the upper value minus the lower value. Add up the strips, take the limit, and you have the integral of the difference.
It doesn't matter if part of the region is below the axis. Only the difference counts.""")

    d.frame("A line and a parabola", [
        ("block", "example", "The area between y = x + 2 and y = x²", [
            "**Where do they meet?** x² = x + 2 means (x − 2)(x + 1) = 0, so x = −1 and x = 2.",
            "**Which one is on top?** At x = 0 the line is at 2 and the parabola at 0: the line.",
            ("eq", r"A = \int_{-1}^{2} (x + 2 - x^2)\,dx = \left[ \frac{x^2}{2} + 2x - \frac{x^3}{3} \right]_{-1}^{2}", "integrate x + 2 − x²"),
            ("eq", r"= \frac{10}{3} - \left(-\frac{7}{6}\right) = \frac{27}{6} = 4.5", "4.5"),
        ], 21),
    ], section=secs[1], notes="""
[4:50–6:20] Here's the full recipe. First, where do the curves meet? Set them equal, and solve. We get negative 1 and 2. Those are the limits. Second, which one is on top? Test a point between them. At 0, the line is at 2 and the parabola is at 0. So the line is on top. Third, integrate upper minus lower.
At the right end we get 10 thirds. At the left end, negative 7 sixths. Watch the signs: minus a negative is plus. Together that's 4.5.""")

    d.frame("When the curves trade places", [
        ("cols", [
            ("text", "The area between y = x and y = x² from 0 to 2:", 21),
            ("eq", r"\int_0^1 (x - x^2)\,dx + \int_1^2 (x^2 - x)\,dx = \frac{1}{6} + \frac{5}{6} = 1", "1/6 + 5/6 = 1", 20),
            ("bullets", [
                "They cross at x = 1, so split there.",
                "Without the split you get 8/3 − 2 = 2/3. That is **not** the area, because one part was subtracted.",
            ], 21),
        ], [
            ("plot", 3.9, dict(x=(-0.3, 2.4), y=(-0.5, 4.4), polys=[under(lambda x: x, 0, 1, GOLD_FILL, square), under(square, 1, 2, ORANGE_FILL, lambda x: x)], curves=[(square, 0, 2.08, MAROON), (lambda x: x, 0, 2.3, ORANGE_INK)],
                               points=[(1, 1, "", "right")], labels=[(1.55, 3.4, "x²", MAROON), (2.2, 1.75, "x", ORANGE_INK)], aspect=1.0)),
        ]),
    ], section=secs[1], notes="""
[6:20–7:30] Sometimes the curves trade places. x and x squared cross at 1. Before that, the line is on top. After it, the parabola is on top. So use two integrals, and always subtract the lower from the upper one. That gives 1 sixth plus 5 sixths, which is 1.
If you forget to split, you get 2 thirds. That's the net result, not the area.""")

    d.frame("The average value of a function", [
        ("block", "block", "Definition: divide the integral by the length of the interval", [
            ("eq", r"\bar{f} = \frac{1}{b - a} \int_a^b f(x)\,dx", "average = integral / (b − a)"),
        ], 22),
        ("block", "example", "Temperature T(t) = 24 + 3t − 0.5t² for 6 hours", [
            ("eq", r"\bar{T} = \frac{1}{6}\left[ 24t + 1.5t^2 - \frac{t^3}{6} \right]_0^6 = \frac{144 + 54 - 36}{6} = 27", "27 degrees"),
            "The first and the last value are both 24, but the average is **27 degrees**, because the middle is warmer.",
        ], 21),
    ], section=secs[2], notes="""
[7:30–8:50] The average of five numbers is their sum divided by 5. But a temperature changes all the time. It has infinitely many values. So the sum becomes an integral, and the count becomes the length of the interval.
Take this temperature over 6 hours. Integrate: 144 plus 54 minus 36 is 162. Divide by 6: 27 degrees. If you only look at the start and the end, you see 24 and 24, and you miss the warm middle.""")

    d.frame("Theorem: the average is reached", [
        ("cols", [
            ("block", "block", "Mean value theorem for integrals", [
                "If f is continuous from a to b, there is a point c in the interval where f(c) **is the average value**.",
            ], 21),
            ("block", "example", "x² from 0 to 3", [
                ("eq", r"\bar{f} = \frac{1}{3} \cdot 9 = 3 \qquad c = \sqrt{3} \approx 1.73", "average 3, at c = √3"),
            ], 21),
            ("text", "The part of the curve above the line fills the gap below it.", 21),
        ], [
            ("plot", 4.0, dict(x=(-0.4, 3.5), y=(-1, 9.9), polys=[under(lambda x: 3, 0, 3 ** .5, GREEN_FILL, square), under(square, 3 ** .5, 3, ORANGE_FILL, lambda x: 3)], curves=[(square, 0, 3, MAROON)],
                               paths=[([(0, 3), (3, 3)], INK, 2.5)], dashes=[((3 ** .5, 0), (3 ** .5, 3))], points=[(3 ** .5, 3, "", "right")], labels=[(1.73, -0.55, "c", INK), (0.75, 3.6, "average 3", INK)], tick=0, aspect=1.1)),
        ]),
    ], section=secs[2], notes="""
[8:50–10:10] Here's the average as a picture. For x squared from 0 to 3, the average is 9 divided by 3, which is 3. Draw a level line at 3. The orange part above the line has exactly the same area as the green gap below it. If you push the top part down, it fills the gap.
And there's a theorem: a continuous function always reaches its average somewhere. It can't jump from its smallest to its largest value, so it must pass through the average. Here that's at the root of 3. It doesn't have to be in the middle.""")

    d.frame("The average error of a model", [
        ("text", "The right answer is x², and a model answers 2x. All inputs from 0 to 2 are equally likely.", 21),
        ("block", "example", "Average squared error", [
            ("eq", "(2x - x^2)^2 = 4x^2 - 4x^3 + x^4", "4x² − 4x³ + x⁴"),
            ("eq", r"\frac{1}{2} \int_0^2 (4x^2 - 4x^3 + x^4)\,dx = \frac{1}{2}\left[ \frac{4x^3}{3} - x^4 + \frac{x^5}{5} \right]_0^2 = \frac{8}{15} \approx 0.53", "8/15 ≈ 0.53"),
        ], 21),
        ("text", "The model is exact at 0 and 2, and its error is largest in the middle.", 21),
    ], section=secs[2], notes="""
[10:10–11:20] The same idea measures a model. The right answer is x squared, but the model says 2 x. At 0 and at 2 it's exactly right. Between them it's wrong. How wrong is it on average?
Take the squared error, 2 x minus x squared, squared. Multiply it out, because there's no product rule for integrals. Integrate from 0 to 2, and divide by the length 2. The average squared error is 8 fifteenths, about 0.53. Data scientists compare models with numbers like this one.""")

    wait = lambda x: math.exp(-x)  # noqa: E731
    d.frame("AI connection: shares are areas", [
        ("cols", [
            ("text", "Waiting times for a chatbot’s answer follow the curve e⁻ˣ (x in seconds). The **share** of answers between two times is the area between them.", 20),
            ("eq", r"\int_0^1 e^{-x}\,dx = \left[ -e^{-x} \right]_0^1 = 1 - e^{-1} \approx 0.63", "about 0.63", 21),
            ("bullets", [
                "About 63% arrive within 1 second.",
                "About 23% arrive between 1 and 2 seconds.",
                "From 0 to b the share is 1 − e⁻ᵇ. It goes to 1, because all shares together make 100%.",
            ], 20),
        ], [
            ("plot", 3.9, dict(x=(-0.3, 4.4), y=(-0.13, 1.12), polys=[under(wait, 0, 1, GOLD_FILL), under(wait, 1, 2, ORANGE_FILL)], curves=[(wait, 0, 4.3, MAROON)],
                               labels=[(0.45, 0.3, "63%", INK), (1.45, 0.1, "23%", INK), (1, -0.07, "1", INK), (2, -0.07, "2", INK), (3, -0.07, "3", INK)], tick=0, aspect=1.15)),
        ]),
    ], notes="""
[11:20–13:00] And now a look ahead. How long do people wait for an answer from a chatbot? Suppose the waiting times follow this curve. Where the curve is high, many answers arrive. The area under the curve between two times is the share of answers that arrive between them.
From 0 to 1 second: the antiderivative is negative e to the minus x, and we get about 0.63. So 63 percent of the answers arrive within 1 second. Another 23 percent arrive between 1 and 2 seconds. All the shares together make 100 percent.
Keep this picture in mind. In Weeks 10 and 11, probability works exactly like this: a probability is an area under a curve.""")

    d.frame("Area between curves in Python", [
        ("cols", [
            ("bullets", [
                "**np.roots** finds where the curves meet.",
                "Those points are the limits.",
                "Then add thin strips: upper minus lower.",
            ], 21),
        ], [
            ("code", "import numpy as np\n\n# x^2 = x + 2  ->  x^2 - x - 2 = 0\na, b = sorted(np.roots([1, -1, -2]))\n\nn = 10000\ndx = (b - a) / n\nx = a + dx * (np.arange(n) + 0.5)\narea = ((x + 2 - x**2) * dx).sum()\nprint(round(area, 4))", "4.5"),
        ]),
    ], notes="""
[13:00–13:40] In Python, roots finds where the two curves meet: negative 1 and 2. Then add up thin strips, upper minus lower. We get 4.5, the same as on paper.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: an area between two curves and an average.",
        ], 20),
        ("bullets", [
            "The integral of a rate is the net change.",
            "Area between curves: upper minus lower. Split where they cross.",
            "Average value: the integral divided by the length of the interval.",
            "Then take the **Week 8 practice quiz**. Next is the midterm, on Topics 1 to 4.",
        ], 20),
    ], notes="""
[13:40–14:30] Your turn. Do the check questions and the tutorial, and find an area and an average on your own.
Remember: the integral of a rate is the net change. Between curves, take upper minus lower. And for an average, divide by the length.
That's the end of calculus. Well done! Take the Week 8 practice quiz. Next comes the midterm, which covers Topics 1 to 4. The practice quizzes of all the weeks are a good way to prepare. Good luck!""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]  # for example 8-2, to rebuild one deck
    for key, build, name in [("8-1", lesson_8_1, "week08-lesson8-1-area-under-a-curve.pptx"),
                             ("8-2", lesson_8_2, "week08-lesson8-2-the-definite-integral.pptx"),
                             ("8-3", lesson_8_3, "week08-lesson8-3-the-fundamental-theorem.pptx"),
                             ("8-4", lesson_8_4, "week08-lesson8-4-using-integrals.pptx")]:
        if only and key not in only:
            continue
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
