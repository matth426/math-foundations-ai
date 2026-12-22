"""Build the four Week 6 lesson decks (Topic 4, part 1: limits, derivatives, rules, chain rule).

    python tools/slides/build_week06.py

Writes weeks/week-06/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 13-17 minutes.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pptx.dml.color import RGBColor  # noqa: E402

from beamer_theme import INK, MAROON, ORANGE_INK, Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-06" / "slides"
TOPIC = "Week 6 · Calculus"
GOLD_INK = RGBColor(0x8F, 0x6F, 0x10)  # gold that stays readable on white
PEACH = RGBColor(0xF8, 0xD9, 0xC2)
ROSE = RGBColor(0xE6, 0xC3, 0xC6)
SAND = RGBColor(0xEF, 0xE3, 0xB8)
TO = r" \quad\longrightarrow\quad "


def lim(at, body):
    return rf"\lim_{{x \to {at}}} {body}"


def frac(a, b):
    return rf"\frac{{{a}}}{{{b}}}"


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


# ------------------------------------------------------------------ Lesson 6.1
def lesson_6_1():
    d = Deck(COURSE, "Limits", "Week 6 · Lesson 6.1")
    secs = ["What a limit is", "Finding limits", "One side at a time", "Limits far away"]

    d.title_slide("Limits", TOPIC, notes="""
[0:00–0:30] Welcome to Week 6. We finished linear algebra, and today we start calculus. Calculus is about change, and it begins with one idea: getting closer and closer to something.
In this lesson you'll learn what a limit is, and how to find one from a table, from a graph, and with algebra.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: what a limit is, how to find one, looking from one side at a time, and what happens far away.""")

    d.frame("Getting close to a gap", [
        ("cols", [
            ("eq", "f(x) = " + frac("x^2 - 1", "x - 1"), "f(x) = (x² − 1)/(x − 1)", 28),
            ("text", "At x = 1 this is 0/0, so f(1) does not exist. What happens **near** 1?", 20),
            ("table", ["x", "0.9", "0.99", "1.01", "1.1"], [["f(x)", "1.9", "1.99", "2.01", "2.1"]], [1.1, 1, 1, 1, 1]),
            ("text", "From both sides, the outputs approach **2**.", 20),
        ], [
            ("plot", 4.1, dict(x=(-2, 4), y=(-1, 4), curves=[(lambda x: x + 1, -2, 0.94, MAROON), (lambda x: x + 1, 1.06, 3, MAROON)],
                               labels=[(2.6, 1.6, "a hole at (1, 2)", INK)], aspect=1.2)),
        ]),
    ], section=secs[0], notes="""
[0:45–2:15] Look at this function. Put in x equals 1, and you get 0 over 0. That has no meaning, so the function has no value at 1.
But nothing stops us from looking near 1. At 0.9 the function is 1.9. At 0.99 it's 1.99. From the other side, at 1.1 it's 2.1, and at 1.01 it's 2.01. Both sides are closing in on the same number: 2.
In the graph you see a straight line with one point missing. The function never reaches the hole, but you can see exactly how high the hole is.""")

    d.frame("The limit of a function", [
        ("block", "block", "Definition", [
            ("eq", lim("a", "f(x) = L"), "the limit of f(x), as x approaches a, is L"),
            "f(x) gets as close to L as you like when x is close enough to a, on **both sides** of a, without being equal to a.",
        ], 21),
        ("block", "alert", "The limit ignores the point itself", [
            "A limit describes what happens **near** a, not **at** a. The value f(a) may be missing, or it may be a different number.",
        ], 21),
    ], section=secs[0], notes="""
[2:15–3:15] We write it like this, and read it as: the limit of f of x, as x approaches a, is L. It means that f of x gets as close to L as you like, if x is close enough to a. And it has to work from both sides.
The important word is near. A limit does not care about the point itself. The value there may be missing, like in our example. It may even be some completely different number. The limit stays the same.""")

    d.frame("Theorem: limit laws", [
        ("eq", r"\text{Suppose } " + lim("a", "f(x) = L") + r" \text{ and } " + lim("a", "g(x) = K") + r"\text{. Then:}", "Suppose f(x) → L and g(x) → K as x → a. Then:", 24),
        ("cols", [
            ("block", "block", "Sums and constants", [
                ("eq", lim("a", r"\big(f(x) + g(x)\big) = L + K"), "the limit of a sum is L + K"),
                ("eq", lim("a", r"c\,f(x) = cL"), "the limit of c f(x) is cL"),
            ], 20),
        ], [
            ("block", "block", "Products and quotients (if K is not 0)", [
                ("eq", lim("a", r"f(x)\,g(x) = LK"), "the limit of a product is LK"),
                ("eq", lim("a", r"\frac{f(x)}{g(x)} = \frac{L}{K}"), "the limit of a quotient is L/K"),
            ], 20),
        ]),
        ("text", "If f(x) is almost L and g(x) is almost K, their sum is almost L + K.", 21),
    ], section=secs[1], notes="""
[3:15–4:15] You don't want to make a table every time. These laws let you compute limits. Say f approaches L and g approaches K. Then the sum approaches L plus K, and the product approaches L times K. A constant factor just waits outside.
That's what you'd expect. If one number is almost 3 and another is almost 5, their sum is almost 8.
The quotient works too, with one condition: the bottom must not approach 0.""")

    d.frame("Theorem: direct substitution", [
        ("block", "block", "Polynomials and quotients of polynomials", [
            "To find the limit at a, **substitute x = a**, as long as no denominator becomes 0.",
        ], 21),
        ("block", "example", "Worked examples", [
            ("eq", lim(2, "(3x^2 - 4x + 1) = 12 - 8 + 1 = 5"), "12 − 8 + 1 = 5"),
            ("eq", lim(3, frac("x^2 + 1", "x - 1") + " = " + frac("10", "2") + " = 5"), "10/2 = 5"),
        ], 20),
        ("text", "A function whose limit at a equals f(a) is **continuous** at a: no hole, no jump.", 20),
    ], section=secs[1], notes="""
[4:15–5:30] A polynomial is built from x and constants by adding and multiplying. So the limit laws tell us something very convenient: just substitute.
As x approaches 2, 3 x squared minus 4 x plus 1 approaches 12 minus 8 plus 1, which is 5. In the second one, the denominator at 3 is 2, not 0, so it's fine: 10 over 2 is 5.
When the limit is simply the value of the function, we say that the function is continuous there. Its graph has no hole and no jump. You can draw it without lifting your pen.""")

    d.frame("When substitution gives 0/0", [
        ("text", "0/0 is not an answer. It tells you to **rewrite** the function first.", 21),
        ("block", "example", "Factor and cancel", [
            ("eq", lim(3, frac("x^2 - 9", "x - 3")) + " = " + lim(3, frac("(x - 3)(x + 3)", "x - 3")) + " = " + lim(3, "(x + 3) = 6"), "x + 3 approaches 6"),
            ("eq", lim(2, frac("x^2 - 5x + 6", "x - 2")) + " = " + lim(2, frac("(x - 2)(x - 3)", "x - 2")) + " = " + lim(2, "(x - 3) = -1"), "x − 3 approaches −1"),
        ], 20),
        ("text", "You may cancel x − 3 because, in a limit, x is **never equal** to 3.", 20),
    ], section=secs[1], notes="""
[5:30–7:15] What if you substitute and get 0 over 0? It doesn't mean that the limit is 0, and it doesn't mean that there is no limit. It means: not yet. Rewrite first.
Here, x squared minus 9 is x minus 3 times x plus 3. Cancel x minus 3, and x plus 3 is left. At 3 that's 6.
Are we allowed to cancel? Yes, because in a limit x is never exactly 3, so we never divide by 0.
Second one: factor the quadratic into x minus 2 times x minus 3. Cancel, and x minus 3 approaches negative 1. Same 0 over 0 at the start, and a different answer.""")

    d.frame("Two more ways to rewrite", [
        ("block", "example", "Expand", [
            ("eq", r"\lim_{h \to 0} \frac{(3 + h)^2 - 9}{h} = \lim_{h \to 0} \frac{6h + h^2}{h} = \lim_{h \to 0} (6 + h) = 6", "6 + h approaches 6"),
        ], 20),
        ("block", "example", "Factor with a square root", [
            ("eq", lim(4, r"\frac{\sqrt{x} - 2}{x - 4}") + " = " + lim(4, r"\frac{1}{\sqrt{x} + 2} = \frac{1}{4}"), "1/(√x + 2) approaches 1/4"),
            "because x − 4 = (√x − 2)(√x + 2).",
        ], 20),
        ("text", "Remember the first one: Lesson 6.2 is built on limits of exactly this form.", 20),
    ], section=secs[1], notes="""
[7:15–8:45] In the first one, the variable is h, and it goes to 0. Expand 3 plus h squared: 9 plus 6 h plus h squared. The 9s cancel. Divide by h, and you get 6 plus h. As h goes to 0, that's 6. Remember this one, because the whole next lesson is built on it.
In the second, treat x minus 4 as a difference of squares: root x minus 2, times root x plus 2. Cancel, and you get 1 over root x plus 2. At 4 that's one quarter.""")

    d.frame("One side at a time", [
        ("cols", [
            ("text", "f(x) = 1 for x < 2 and f(x) = 3 for x ≥ 2", 20),
            ("eq", lim("2^-", "f(x) = 1") + r" \qquad " + lim("2^+", "f(x) = 3"), "left limit 1, right limit 3", 25),
            ("text", "2⁻ means from the left, 2⁺ from the right.", 19),
            ("block", "block", "Theorem: both sides must agree", [
                "The limit exists exactly when the left limit and the right limit are **equal**.",
            ], 20),
        ], [
            ("plot", 4.1, dict(x=(-1, 5), y=(-1, 4), curves=[(lambda x: 1, -1, 1.95, MAROON), (lambda x: 3, 2, 5, ORANGE_INK)],
                               points=[(2, 3, "", "right")], labels=[(0.7, 1.45, "left: 1", MAROON), (3.7, 3.45, "right: 3", ORANGE_INK)], aspect=1.2)),
        ]),
    ], section=secs[2], notes="""
[8:45–10:00] Sometimes the two sides don't agree. This function is 1 up to x equals 2, and then it jumps to 3. Come from the left, and you see 1. Come from the right, and you see 3.
We write a small minus for the left side and a small plus for the right side.
The theorem is simple. A limit exists exactly when both one-sided limits exist and are equal. Here they're 1 and 3, so the limit at 2 does not exist. The value f of 2 is 3, but that doesn't help.""")

    d.frame("Two pieces that meet, and values that explode", [
        ("block", "example", "g(x) = x + 1 for x < 2 and g(x) = 5 − x for x ≥ 2", [
            ("eq", lim("2^-", "(x + 1) = 3") + r" \qquad " + lim("2^+", "(5 - x) = 3"), "both one-sided limits are 3"),
            "Both sides agree, so the limit is **3**.",
        ], 20),
        ("block", "example", "1/x² near 0", [
            "Values: 100 at 0.1,  10,000 at 0.01,  1,000,000 at 0.001. The limit does **not** exist.",
            ("eq", lim(0, frac(1, "x^2") + r" = \infty"), "the values grow without end"),
        ], 20),
    ], section=secs[2], notes="""
[10:00–11:15] Here's a function in two pieces that does have a limit. From the left, use x plus 1, which gives 3. From the right, use 5 minus x, which also gives 3. They agree, so the limit is 3.
Another way to fail: 1 over x squared near 0. At 0.1 it's 100. At 0.01 it's ten thousand. It never settles. So there's no limit. People still write equals infinity, but that's not a number. It just says how the limit fails: the values grow without end.""")

    d.frame("Limits far away", [
        ("eq", lim(r"\infty", frac(1, "x") + " = 0"), "1/x approaches 0", 28),
        ("block", "example", "Divide the top and the bottom by the highest power", [
            ("eq", lim(r"\infty", frac("3x + 2", "x + 5")) + " = " + lim(r"\infty", r"\frac{3 + 2/x}{1 + 5/x}") + r" = \frac{3 + 0}{1 + 0} = 3", "3"),
            "Check: at x = 1000 the quotient is about 2.99.",
        ], 20),
    ], section=secs[3], notes="""
[11:15–12:30] You can also ask what happens when x becomes huge. We write x approaches infinity. The key fact: 1 divided by a huge number is almost 0.
Use it like this. In 3 x plus 2 over x plus 5, divide everything by x. You get 3 plus 2 over x, over 1 plus 5 over x. The small fractions disappear, and 3 is left.
Quick check with x equals 1000: 3002 over 1005 is about 2.99. Good.""")

    d.frame("AI connection: an output between 0 and 1", [
        ("cols", [
            ("eq", r"\sigma(x) = \frac{1}{1 + e^{-x}}", "σ(x) = 1/(1 + e⁻ˣ)", 28),
            ("bullets", [
                "Turns any score into a number between 0 and 1.",
                "x → ∞: e⁻ˣ goes to 0, so σ(x) → **1**.",
                "x → −∞: e⁻ˣ explodes, so σ(x) → **0**.",
                "In the middle, σ(0) = 0.5.",
            ], 20),
        ], [
            ("plot", 3.4, dict(x=(-6, 6), y=(-0.2, 1.2), curves=[(sigmoid, -6, 6, ORANGE_INK)], dashes=[((-6, 1), (6, 1))], tick=0,
                               points=[(0, 0.5, "(0, 0.5)", "right")], labels=[(-0.6, 1.1, "1", INK)], aspect=1.6)),
        ]),
    ], notes="""
[12:30–13:45] Where does AI use this? Many models answer yes-or-no questions. Is this email spam? The model computes a score, which can be any number. Then this function, called the sigmoid, squeezes the score between 0 and 1.
Limits tell you why it works. For a very large score, e to the minus x is almost 0, so the output is almost 1. For a very negative score, the bottom explodes, so the output is almost 0. It gets as close as you like to 0 and 1, but it never reaches them.""")

    d.frame("Limits in Python", [
        ("cols", [
            ("bullets", [
                "A computer cannot take a limit exactly.",
                "It can compute values **very close** to the point.",
                "Use this to guess a limit or to check your algebra.",
            ], 20),
        ], [
            ("code", "def f(x):\n    return (x**2 - 1) / (x - 1)\n\nfor h in [0.1, 0.01, 0.001]:\n    print(round(f(1 - h), 4),\n          round(f(1 + h), 4))", "1.9 2.1\n1.99 2.01\n1.999 2.001"),
        ]),
    ], notes="""
[13:45–14:30] Python can't take an exact limit with this code, but it can get very close. This loop computes the function a little to the left and a little to the right of 1, with smaller and smaller steps. Both columns approach 2.
Use this to check your algebra. If your answer and the table don't agree, look for a mistake.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: find a limit from a table that you compute.",
        ], 20),
        ("bullets", [
            "A limit is the value that f(x) approaches near a point.",
            "Substitute first. If you get 0/0, rewrite and try again.",
            "Both sides must agree.",
            "Next: **Lesson 6.2**, the derivative as a rate of change.",
        ], 20),
    ], notes="""
[14:30–15:10] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and find a limit from your own table.
To sum up: a limit is the value that a function approaches near a point. Substitute first. If you get 0 over 0, rewrite. And both sides must agree.
Next, Lesson 6.2. We'll use a limit to answer a very practical question: how fast is something changing right now?""")
    return d


# ------------------------------------------------------------------ Lesson 6.2
def lesson_6_2():
    d = Deck(COURSE, "The derivative", "Week 6 · Lesson 6.2")
    secs = ["Average rate of change", "The derivative", "From the definition", "Reading a derivative"]

    d.title_slide("The Derivative as a Rate of Change", TOPIC, notes="""
[0:00–0:30] Welcome to Lesson 6.2. A car's speedometer shows how fast you're going right now, not on average. How can you measure change at one single moment? That's what the derivative does, and it's the most important idea in calculus.""")

    d.outline(secs, notes="""
[0:30–0:45] We start with average rates, use a limit to get the derivative, compute a few from the definition, and then learn to read what a derivative says.""")

    d.frame("How fast, on average?", [
        ("block", "block", "Average rate of change of f from a to b", [
            ("eq", frac("f(b) - f(a)", "b - a"), "(f(b) − f(a)) / (b − a)"),
        ], 20),
        ("block", "example", "A ball falls s(t) = 5t² meters in t seconds", [
            ("eq", r"\frac{s(2) - s(1)}{2 - 1} = \frac{20 - 5}{1} = 15 \text{ meters per second}", "15 meters per second"),
        ], 20),
        ("bullets", [
            "A plant: 12 cm on day 3, 20 cm on day 7. It grew 8 cm in 4 days: 2 cm per day.",
            "A battery: from 90% to 60% in 2 hours: **−15** points per hour.",
        ], 20),
    ], section=secs[0], notes="""
[0:45–2:15] An average rate is the change in the output divided by the change in the input. A ball falls 5 t squared meters in t seconds. After 1 second it has fallen 5 meters, and after 2 seconds 20 meters. So between them it fell 15 meters in 1 second: 15 meters per second.
The same formula works for anything that changes. The plant grew 8 centimeters in 4 days, 2 per day. The battery lost 30 points in 2 hours. That's negative 15 per hour. A negative rate means that the quantity goes down.""")

    d.frame("How fast, right now?", [
        ("text", "The ball speeds up as it falls, so 15 is too large for the speed at t = 1. Use shorter intervals:", 20),
        ("table", ["From 1 to", "Distance fallen", "Time", "Average speed"], [
            ["2", "15", "1", "15"], ["1.1", "1.05", "0.1", "10.5"], ["1.01", "0.1005", "0.01", "10.05"], ["1.001", "0.010005", "0.001", "10.005"],
        ], [2.6, 3, 2.4, 3]),
        ("text", "The average speeds approach **10 meters per second**, the speed at the moment t = 1.", 21),
    ], section=secs[1], notes="""
[2:15–3:30] But the ball keeps speeding up. So 15 is the average over that second, not the speed at the start of it. How fast is it at exactly 1 second?
You can't use one moment alone, because then the time is 0. So make the interval shorter. From 1 to 1.1 seconds: 10.5. From 1 to 1.01: 10.05. From 1 to 1.001: 10.005.
You know what this is from the last lesson. It's a limit, and the limit is 10. At exactly 1 second, the ball falls at 10 meters per second.""")

    d.frame("The derivative", [
        ("block", "block", "Definition", [
            ("eq", r"f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}", "f'(x) = limit of (f(x + h) − f(x))/h as h → 0"),
            "The limit of the average rates of change over shorter and shorter intervals.",
        ], 21),
        ("bullets", [
            "As a **rate**: how fast the output changes at that moment.",
            "As a **slope**: how steep the graph is at that point.",
        ], 21),
        ("eq", r"f'(x) = \frac{dy}{dx} = \frac{d}{dx} f(x)", "three ways to write it", 24),
    ], section=secs[1], notes="""
[3:30–4:45] Here's the definition. Take a point x and a second point, a distance h away. Compute the average rate between them. Then let h go to 0. The limit is the derivative, written f prime of x.
Keep both meanings in your head. As a rate, it tells you how fast the output changes at that moment. As a slope, it tells you how steep the graph is at that point.
You'll also see it written dy over dx. That means the same thing.""")

    d.frame("The derivative is a slope", [
        ("cols", [
            ("bullets", [
                "The line through (1, 1) and (2, 4) has slope 3.",
                "Slide the second point toward the first.",
                "The line turns into the **tangent line** at (1, 1).",
                "Its slope is the derivative: **2**.",
            ], 21),
        ], [
            ("plot", 4.5, dict(x=(-1, 3), y=(-1, 5), curves=[(lambda x: 3 * x - 2, 0.34, 2.33, GOLD_INK), (lambda x: 2 * x - 1, 0, 3, ORANGE_INK), (lambda x: x * x, -1, 2.236, MAROON)],
                               points=[(1, 1, "(1, 1)", "left"), (2, 4, "(2, 4)", "left")],
                               labels=[(2.35, 2.5, "tangent", ORANGE_INK)], aspect=1.05)),
        ]),
    ], section=secs[1], notes="""
[4:45–5:45] Now the picture. This is y equals x squared. The gold line goes through two points of the curve, and its slope, 3, is an average rate of change.
Imagine sliding the upper point down along the curve toward 1, 1. The line turns, and in the limit it becomes the orange line. It touches the curve at 1, 1 and has the same steepness there. That's the tangent line, and its slope is the derivative, 2.""")

    d.frame("From the definition: x²", [
        ("text", "Four steps: write f(x + h), subtract f(x), divide by h, let h go to 0.", 21),
        ("block", "example", "f(x) = x²", [
            ("eq", r"\frac{(x + h)^2 - x^2}{h} = \frac{2xh + h^2}{h} = 2x + h" + TO + "2x", "2x + h approaches 2x"),
            "So **f'(x) = 2x**. The slope is 2 at x = 1, 6 at x = 3 and −4 at x = −2.",
        ], 21),
        ("text", "In the same way, s(t) = 5t² has s'(t) = 10t. At t = 1 that is 10, as in the table.", 20),
    ], section=secs[2], notes="""
[5:45–7:15] Let's do it for every x at once. Always the same four steps.
f of x plus h is x plus h, squared. Expand: x squared plus 2 x h plus h squared. Subtract x squared, and 2 x h plus h squared is left. Divide by h: 2 x plus h. Now let h go to 0. We get 2 x.
So the derivative of x squared is 2 x. One formula gives the slope everywhere. At 1 it's 2, at 3 it's 6, at negative 2 it's negative 4.
For the ball, the 5 just comes along: 10 t. At 1 second, 10. That's what the table told us.""")

    d.frame("Three more derivatives", [
        ("cols", [("block", "example", "A line: f(x) = 3x + 2", [
            ("eq", r"\frac{3(x + h) + 2 - (3x + 2)}{h} = \frac{3h}{h} = 3", "3"),
        ], 19)],
        [("block", "example", "Two terms: f(x) = x² − 4x", [
            ("eq", r"\frac{2xh + h^2 - 4h}{h} = 2x + h - 4" + TO + "2x - 4", "2x − 4"),
        ], 19)]),
        ("block", "example", "A fraction: f(x) = 1/x", [
            ("eq", r"\frac{1}{h} \cdot \frac{x - (x + h)}{x(x + h)} = \frac{-1}{x(x + h)}" + TO + r"-\frac{1}{x^2}", "−1/x²"),
        ], 19),
    ], section=secs[2], notes="""
[7:15–9:00] Three more. For the line 3 x plus 2, everything cancels except 3 h. Divided by h, that's 3. Of course: a line has the same slope everywhere.
For x squared minus 4 x, be careful to subtract all of f of x, with brackets. What's left is 2 x h plus h squared minus 4 h. Divide by h, and let h go to 0: 2 x minus 4. At x equals 2 that's 0, so the graph is flat there.
A good check: every term without an h must cancel. If one is left, you've made a sign mistake.
For 1 over x, put the two fractions over one denominator. The top becomes minus h, and the h cancels. In the limit you get negative 1 over x squared.""")

    d.frame("Reading a derivative", [
        ("table", ["Derivative at a", "The graph there", "The quantity"], [
            ["f'(a) > 0", "rises", "is increasing"], ["f'(a) < 0", "falls", "is decreasing"], ["f'(a) = 0", "is flat", "is not changing at that moment"],
        ], [3, 3, 5]),
        ("block", "example", "A leaking tank holds V(t) = 100 − 4t² liters after t minutes", [
            "V'(t) = −8t. At t = 3 there are V(3) = 64 liters, and V'(3) = **−24 liters per minute**.",
        ], 20),
        ("text", "The units are always units of the output **per** unit of the input.", 20),
    ], section=secs[3], notes="""
[9:00–10:15] What does the number tell you? Start with the sign. Positive: the graph rises. Negative: it falls. Zero: it's flat at that point.
Then the units. A tank leaks, and after t minutes it holds 100 minus 4 t squared liters. The derivative is negative 8 t. At 3 minutes there are 64 liters left. That's V. And V prime is negative 24: at that moment, the tank is losing 24 liters every minute.
Don't mix up the two. V of 3 is how much. V prime of 3 is how fast.""")

    d.frame("The tangent line", [
        ("block", "block", "Tangent line to f at x = a", [
            ("eq", "y = f(a) + f'(a)(x - a)", "y = f(a) + f'(a)(x − a)"),
        ], 20),
        ("block", "example", "f(x) = x² at x = 3", [
            "f(3) = 9 and f'(3) = 6, so y = 9 + 6(x − 3) = **6x − 9**.",
            "Estimate 3.02² with it: 9 + 6(0.02) = **9.12**. The exact value is 9.1204.",
        ], 20),
        ("text", "Near a, the curve and its tangent line are almost the same.", 21),
    ], section=secs[3], notes="""
[10:15–11:30] You know a point on the tangent line, and you know its slope. So you can write its equation: start at f of a, and add the slope times the distance from a.
For x squared at 3: the height is 9 and the slope is 6. So y is 9 plus 6 times x minus 3, which is 6 x minus 9.
This is useful for estimates. What's 3.02 squared? Move 0.02 along the tangent line: 9 plus 0.12. That's 9.12. The exact value is 9.1204. Close to the point, the curve is almost a straight line.""")

    d.frame("When there is no derivative", [
        ("cols", [
            ("block", "block", "Theorem", [
                "If f has a derivative at a, then f is **continuous** at a.",
            ], 20),
            ("text", "The reverse is **false**. The graph of |x| has no break at 0, but it has a **corner**:", 20),
            ("bullets", ["for h > 0 the rate is 1;", "for h < 0 the rate is −1."], 20),
            ("text", "The two sides disagree, so there is no derivative at 0.", 20),
        ], [
            ("plot", 3.8, dict(x=(-3, 3), y=(-1, 3), curves=[(abs, -3, 3, MAROON)], points=[(0, 0, "", "right")], tick=0,
                               labels=[(-1.7, 2.5, "slope −1", MAROON), (1.7, 2.5, "slope 1", MAROON)], aspect=1.35)),
        ]),
    ], section=secs[3], notes="""
[11:30–12:45] A derivative is a limit, and limits can fail. If the graph has a break at a point, there's no derivative there. That's the theorem, read backwards: having a derivative forces the function to be continuous. The lesson page shows the short proof.
But continuous is not enough. The absolute value of x has no break at 0. It has a corner. From the right the slope is 1, from the left it's negative 1. The two one-sided limits disagree, so there's no derivative at 0.""")

    d.frame("AI connection: what if I change this weight?", [
        ("cols", [
            ("text", "A model predicts w · 2. The right answer is 6. The squared error is", 20),
            ("eq", "E(w) = (2w - 6)^2", "E(w) = (2w − 6)²", 26),
            ("text", "Now w = 2, so E(2) = 4. Change w a little:", 20),
        ], [
            ("table", ["h", "E(2 + h)", "Rate"], [["0.1", "3.24", "−7.6"], ["0.01", "3.9204", "−7.96"], ["0.001", "3.992004", "−7.996"]], [1.4, 2.2, 1.9]),
        ]),
        ("bullets", [
            "E'(2) = **−8**: a slightly larger weight makes the error **smaller**.",
            "The size, 8, says how strongly the error reacts.",
            "A model needs one such number for **each** of its weights.",
        ], 20),
    ], notes="""
[12:45–14:15] Now AI. Take a tiny model with one weight. For one example, the input is 2 and the right answer is 6. The model says w times 2, and the error is the difference, squared.
Right now the weight is 2. The prediction is 4, and the error is 4. What if you change the weight a little? The table shows the average rates. They approach negative 8.
That one number tells you two things. The minus sign says: make the weight a bit larger, and the error goes down. The 8 says how strongly the error reacts.
A big model has millions of weights, and it needs a number like this for every one of them. That's why the rules in the next two lessons matter.""")

    d.frame("The derivative in Python", [
        ("cols", [
            ("bullets", [
                "`rate` is the average rate of change.",
                "A very small h comes close to the derivative.",
                "Here f(x) = x² at x = 3, where the derivative is 6.",
            ], 20),
        ], [
            ("code", "def rate(f, x, h):\n    return (f(x + h) - f(x)) / h\n\ndef square(x):\n    return x**2\n\nfor h in [0.1, 0.01, 0.001]:\n    print(round(rate(square, 3, h), 4))", "6.1\n6.01\n6.001"),
        ]),
    ], notes="""
[14:15–15:00] In Python, one short function computes the average rate of change of any function you give it. Make h small, and you get very close to the derivative. For x squared at 3, the values go to 6, just as our formula says.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: find the speed of the falling ball at t = 3.",
        ], 20),
        ("bullets", [
            "The derivative is the limit of average rates of change.",
            "It is a rate, and it is the slope of the tangent line.",
            "Its sign says whether the quantity goes up or down.",
            "Next: **Lesson 6.3**, rules that make derivatives quick.",
        ], 20),
    ], notes="""
[15:00–15:40] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and find the speed of the ball after 3 seconds.
To sum up: the derivative is a limit of average rates. It's a rate, and it's a slope. The sign tells you up or down.
Working out a limit every time is slow. In Lesson 6.3, you'll learn rules that do it in one line.""")
    return d


# ------------------------------------------------------------------ Lesson 6.3
def lesson_6_3():
    d = Deck(COURSE, "Differentiation rules", "Week 6 · Lesson 6.3")
    secs = ["Powers and sums", "Exponentials and logarithms", "The product rule", "The quotient rule"]

    d.title_slide("Differentiation Rules", TOPIC, notes="""
[0:00–0:25] Welcome to Lesson 6.3. In the last lesson, every derivative took a limit and several lines of algebra. Today you'll get rules that do the same work in one line.""")

    d.outline(secs, notes="""
[0:25–0:40] Four groups of rules: powers and sums, exponentials and logarithms, products, and quotients.""")

    d.frame("Theorem: the power rule", [
        ("table", ["f(x)", "x", "x²", "x³", "x⁴"], [["f'(x)", "1", "2x", "3x²", "4x³"]], [2, 2.2, 2.2, 2.2, 2.2]),
        ("block", "block", "The power rule, for every real number n", [
            ("eq", r"\frac{d}{dx}\, x^n = n x^{n-1}", "(xⁿ)' = n xⁿ⁻¹"),
            "Bring the exponent down in front, then lower it by 1.",
        ], 21),
        ("eq", r"\frac{(x + h)^3 - x^3}{h} = 3x^2 + 3xh + h^2" + TO + "3x^2", "why it works for n = 3", 24),
    ], section=secs[0], notes="""
[0:40–2:00] Look at the pattern. x squared gives 2 x. x cubed gives 3 x squared. x to the fourth gives 4 x cubed. The exponent comes down in front, and the new exponent is one less. That's the power rule.
Why? Take n equals 3. Expand x plus h, cubed. The x cubed cancels, and after dividing by h you have 3 x squared, plus terms that still contain h. Those go to 0. The same happens for every power.
And the rule isn't only for whole numbers. It works for negative exponents and for fractions too.""")

    d.frame("Rewrite, then use the rule", [
        ("block", "example", "A fraction is a negative power", [
            ("eq", r"\left(\frac{1}{x^2}\right)' = \left(x^{-2}\right)' = -2x^{-3} = -\frac{2}{x^3}", "−2/x³"),
        ], 20),
        ("block", "example", "A root is a power of one half", [
            ("eq", r"\left(\sqrt{x}\right)' = \left(x^{1/2}\right)' = \frac{1}{2}x^{-1/2} = \frac{1}{2\sqrt{x}}", "1/(2√x)"),
        ], 20),
        ("text", "The laws of exponents from Lesson 3.2 do the work.", 20),
    ], section=secs[0], notes="""
[2:00–3:15] That means fractions and roots are easy, if you rewrite them first. 1 over x squared is x to the negative 2. The negative 2 comes down, and the new exponent is negative 3. Careful: one less than negative 2 is negative 3, not negative 1.
The square root of x is x to the one half. Bring down the one half. One half minus 1 is negative one half. Written with a root again, that's 1 over 2 root x.""")

    d.frame("Theorem: constants, multiples and sums", [
        ("table", ["Function", "Derivative", "In words"], [
            ["c", "0", "a constant does not change"],
            ["c · f(x)", "c · f'(x)", "a constant factor stays"],
            ["f(x) + g(x)", "f'(x) + g'(x)", "differentiate term by term"],
        ], [2.8, 3.2, 5]),
        ("block", "example", "A polynomial, term by term", [
            ("eq", "f(x) = 4x^3 - 5x^2 + 7x - 2", "f(x) = 4x³ − 5x² + 7x − 2"),
            ("eq", "f'(x) = 12x^2 - 10x + 7", "f'(x) = 12x² − 10x + 7"),
        ], 20),
    ], section=secs[0], notes="""
[3:15–4:30] Three small rules. A constant has derivative 0, because it doesn't change. A constant factor just stays. And a sum is differentiated term by term. All of them come from the limit laws.
Together they handle every polynomial. 4 times 3 x squared is 12 x squared. 5 times 2 x is 10 x. 7 x gives 7. And the negative 2 disappears.""")

    d.frame("Two more examples", [
        ("block", "example", "Roots and fractions together", [
            ("eq", r"f(x) = \frac{3}{x^2} + 6\sqrt{x} = 3x^{-2} + 6x^{1/2}", "3x⁻² + 6√x"),
            ("eq", r"f'(x) = -6x^{-3} + 3x^{-1/2} = -\frac{6}{x^3} + \frac{3}{\sqrt{x}}", "−6/x³ + 3/√x"),
        ], 20),
        ("block", "example", "The tangent line to f(x) = x³ − 3x at x = 2", [
            "f(2) = 8 − 6 = 2,   f'(x) = 3x² − 3,   f'(2) = 9.",
            "y = 2 + 9(x − 2) = **9x − 16**",
        ], 20),
    ], section=secs[0], notes="""
[4:30–5:45] First example: rewrite everything as powers. Then the power rule on each term: 3 times negative 2 is negative 6, and 6 times one half is 3. Write it back with fractions and roots.
Second: a tangent line, now quickly. At 2, the height is 2. The derivative is 3 x squared minus 3, which is 9 at 2. So the line is y equals 2 plus 9 times x minus 2. That's 9 x minus 16.""")

    d.frame("Theorem: two special derivatives", [
        ("eq", r"\frac{d}{dx}\, e^x = e^x \qquad\qquad \frac{d}{dx} \ln x = \frac{1}{x}", "(eˣ)' = eˣ and (ln x)' = 1/x", 28),
        ("block", "block", "Why eˣ is its own derivative", [
            ("eq", r"\frac{e^{x+h} - e^x}{h} = e^x \cdot \frac{e^h - 1}{h}" + TO + r"e^x \cdot 1", "the second factor approaches 1"),
            "The last fraction is 1.0517, 1.0050, 1.0005 for h = 0.1, 0.01, 0.001.",
        ], 20),
        ("block", "alert", "Where is the variable?", [
            "xⁿ: the variable is the base. eˣ: it is the exponent, so the power rule does **not** apply.",
        ], 20),
    ], section=secs[1], notes="""
[5:45–7:15] e to the x is its own derivative. That's what makes the number e special: at every point, the slope of the curve is equal to its height.
Here's why. e to the x plus h is e to the x times e to the h. Take out e to the x. What remains is e to the h minus 1, over h. The numbers show that it approaches 1.
The natural logarithm has the derivative 1 over x, for positive x. In the next lesson, you'll see where that comes from.
And a warning. The power rule is for x to a number. In e to the x, the variable is in the exponent. So don't write x times e to the x minus 1.
A quick example: 5 e to the x minus 2 ln x has the derivative 5 e to the x minus 2 over x.""")

    d.frame("Theorem: the product rule", [
        ("cols", [
            ("eq", "(f g)' = f' g + f g'", "(fg)' = f'g + fg'", 28),
            ("text", "Differentiate the first and keep the second, **plus** keep the first and differentiate the second.", 20),
            ("block", "alert", "Not the product of the derivatives", [
                "x · x = x² has the derivative 2x, but 1 · 1 = 1.",
            ], 20),
        ], [
            ("plot", 3.7, dict(x=(-0.6, 5.4), y=(-0.5, 4.2), tick=0, aspect=1.27,
                               polys=[([(0, 0), (4, 0), (4, 3), (0, 3)], ROSE), ([(4, 0), (5, 0), (5, 3), (4, 3)], PEACH), ([(0, 3), (4, 3), (4, 3.8), (0, 3.8)], SAND)],
                               labels=[(2, 1.5, "f · g", MAROON), (4.5, 1.5, "Δf · g", ORANGE_INK), (2, 3.4, "f · Δg", GOLD_INK), (2, -0.25, "f", INK), (4.5, -0.25, "Δf", INK), (-0.3, 1.5, "g", INK), (-0.3, 3.4, "Δg", INK)])),
        ]),
    ], section=secs[2], notes="""
[7:15–8:45] Now products. You might hope that you can just multiply the two derivatives. Test it: x times x is x squared, with derivative 2 x. But 1 times 1 is 1. So no.
The right rule has two parts. Derivative of the first times the second, plus the first times the derivative of the second.
The picture shows why. Think of the product as the area of a rectangle with sides f and g. Let both sides grow a little. The area gains a strip on the right, delta f times g, and a strip on top, f times delta g. The tiny corner is a small number times a small number, and in the limit it disappears. Two strips, two terms.""")

    d.frame("Using the product rule", [
        ("block", "example", "y = (x² + 1)(3x − 2)", [
            ("eq", "y' = 2x(3x - 2) + (x^2 + 1)(3) = 9x^2 - 4x + 3", "9x² − 4x + 3"),
            "Check: expanding gives 3x³ − 2x² + 3x − 2, with the same derivative.",
        ], 20),
        ("block", "example", "When you cannot expand", [
            ("eq", r"(x^2 e^x)' = 2x\,e^x + x^2 e^x = (x^2 + 2x)e^x", "(x² + 2x)eˣ"),
            ("eq", r"(x \ln x)' = 1 \cdot \ln x + x \cdot \frac{1}{x} = \ln x + 1", "ln x + 1"),
        ], 20),
    ], section=secs[2], notes="""
[8:45–10:15] First example. The derivative of x squared plus 1 is 2 x. Keep 3 x minus 2. Plus: keep x squared plus 1, and the derivative of the other factor is 3. Simplify, and you get 9 x squared minus 4 x plus 3. You can check it by expanding first.
In the next two, you can't expand, so you need the rule. x squared times e to the x gives 2 x e to the x plus x squared e to the x. And x times ln x gives ln x, plus x times 1 over x, which is 1.""")

    d.frame("A product in real life: growing sales", [
        ("text", "A shop sells n(t) = 100 + 5t snacks per day at p(t) = 20 + 2t pesos, t weeks from now.", 21),
        ("text", "How fast does the daily income n(t) · p(t) grow at the start?", 21),
        ("eq", "n'(0)\\,p(0) + n(0)\\,p'(0) = 5(20) + 100(2) = 300", "5(20) + 100(2) = 300", 26),
        ("bullets", [
            "₱100 comes from the **extra customers**.",
            "₱200 comes from the **higher price**.",
            "Together the daily income grows by ₱300 each week.",
        ], 21),
    ], section=secs[2], notes="""
[10:15–11:15] Here's what the two terms mean in real life. A shop sells 100 snacks a day at 20 pesos. Each week it sells 5 more, and the price goes up by 2 pesos. How fast does the income grow right now?
Use the product rule at t equals 0. 5 more snacks at 20 pesos each: 100 pesos. And 100 snacks at 2 pesos more each: 200 pesos. The daily income grows by 300 pesos per week. Each term is one reason why the income grows.""")

    d.frame("Theorem: the quotient rule", [
        ("block", "block", "Where g(x) is not 0", [
            ("eq", r"\left(\frac{f}{g}\right)' = \frac{f' g - f g'}{g^2}", "(f'g − fg')/g²"),
            "You subtract, so the order matters: **start with the derivative of the top**.",
        ], 20),
        ("block", "example", "Worked examples", [
            ("eq", r"\left(\frac{2x + 1}{x - 3}\right)' = \frac{2(x - 3) - (2x + 1)(1)}{(x - 3)^2} = \frac{-7}{(x - 3)^2}", "−7/(x − 3)²"),
            ("eq", r"\left(\frac{x}{x^2 + 1}\right)' = \frac{1(x^2 + 1) - x(2x)}{(x^2 + 1)^2} = \frac{1 - x^2}{(x^2 + 1)^2}", "(1 − x²)/(x² + 1)²"),
        ], 20),
    ], section=secs[3], notes="""
[11:15–13:00] For a quotient: derivative of the top times the bottom, minus the top times the derivative of the bottom, all over the bottom squared. It follows from the product rule, and the lesson page shows how.
There's a minus sign, so the order matters. Always start with the derivative of the top.
First example: 2 times x minus 3, minus 2 x plus 1 times 1. The 2 x cancels, and you get negative 7 on top.
Second example: 1 times x squared plus 1, minus x times 2 x. That's 1 minus x squared on top. So the slope is 0 when x is 1 or negative 1. The graph is flat at those two points.""")

    d.frame("AI connection: the slope of the sigmoid", [
        ("eq", r"\sigma(x) = \frac{e^x}{e^x + 1} \qquad \sigma'(x) = \frac{e^x(e^x + 1) - e^x e^x}{(e^x + 1)^2} = \sigma(x)\big(1 - \sigma(x)\big)", "σ' = σ(1 − σ)", 24),
        ("cols", [
            ("bullets", [
                "The output gives you the slope almost for free.",
                "Output 0.5: slope 0.5 · 0.5 = **0.25**, the largest.",
                "Output 0.99: slope 0.99 · 0.01 = **0.0099**.",
                "A model that is almost certain hardly reacts.",
            ], 20),
        ], [
            ("plot", 2.9, dict(x=(-6, 6), y=(-0.15, 1.15), curves=[(sigmoid, -6, 6, ORANGE_INK), (lambda x: sigmoid(x) * (1 - sigmoid(x)), -6, 6, MAROON)], tick=0,
                               labels=[(3.2, 0.8, "sigmoid", ORANGE_INK), (-3.4, 0.33, "derivative", MAROON)], aspect=1.75)),
        ]),
    ], notes="""
[13:00–14:15] Remember the sigmoid from Lesson 6.1. Multiply top and bottom by e to the x, and use the quotient rule. The result simplifies beautifully: the derivative is the output times 1 minus the output.
So once a program has the output, the slope costs almost nothing.
What does it say? In the middle, the output is 0.5 and the slope is 0.25, the largest it can be. When the output is 0.99, the slope is less than 0.01. A model that is almost certain hardly reacts to a small change in its score.""")

    d.frame("Checking a rule in Python", [
        ("cols", [
            ("bullets", [
                "Find the derivative on paper.",
                "Let Python estimate it with a tiny step on **both** sides.",
                "`np.polyder` differentiates a polynomial from its coefficients.",
            ], 20),
        ], [
            ("code", "import numpy as np\n\ndef slope(f, x, h=0.0001):\n    return (f(x+h) - f(x-h)) / (2*h)\n\nprint(round(slope(np.log, 2), 4))\nprint(np.polyder([4, -5, 7, -2]))", "0.5\n[ 12 -10   7]"),
        ]),
    ], notes="""
[14:15–15:00] Python is a good checker. The function slope takes a tiny step on both sides of x and computes the average rate. For ln x at 2, it gives 0.5, and the rule says 1 over 2.
For polynomials, NumPy has polyder. Give it the coefficients, and it returns the coefficients of the derivative: 12, negative 10, 7. That's our polynomial from before.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: two derivatives that Python checks for you.",
        ], 20),
        ("bullets", [
            "Power rule: n comes down, and the exponent goes down by 1.",
            "eˣ stays eˣ, and ln x becomes 1/x.",
            "Products have two terms with a plus. Quotients have a minus, over the bottom squared.",
            "Next: **Lesson 6.4**, a function inside a function.",
        ], 20),
    ], notes="""
[15:00–15:45] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and find two derivatives that Python will check for you.
To sum up: bring the power down, and lower it by 1. e to the x stays the same, ln x becomes 1 over x. Products have two terms with a plus. Quotients have two terms with a minus, over the bottom squared.
One rule is still missing: what if one function is inside another? That's Lesson 6.4.""")
    return d


# ------------------------------------------------------------------ Lesson 6.4
def lesson_6_4():
    d = Deck(COURSE, "The chain rule", "Week 6 · Lesson 6.4")
    secs = ["Rates that multiply", "The chain rule", "Combining the rules"]

    d.title_slide("The Chain Rule", TOPIC, notes="""
[0:00–0:25] Welcome to Lesson 6.4, the last lesson of Week 6. Today you'll differentiate a function that sits inside another function. This rule is the one that neural networks depend on.""")

    d.outline(secs, notes="""
[0:25–0:40] We start with rates that multiply, then the rule itself, and then we combine it with the other rules.""")

    d.frame("Rates that multiply", [
        ("text", "A motorcycle uses 0.02 liters per kilometer. Fuel costs ₱60 per liter.", 21),
        ("flow", [("Distance", "× 0.02", "liters per km"), ("Fuel", "× 60", "pesos per liter"), ("Cost", "1.20", "pesos per km")]),
        ("eq", r"60 \cdot 0.02 = 1.20 \text{ pesos per kilometer}", "60 · 0.02 = 1.20 pesos per kilometer", 26),
        ("text", "When one quantity drives a second, and the second drives a third, **the rates multiply**.", 21),
    ], section=secs[0], notes="""
[0:40–1:45] A motorcycle uses 0.02 liters of fuel for each kilometer. A liter costs 60 pesos. What does one kilometer cost? You multiply: 0.02 times 60 is 1 peso and 20 centavos.
Look at what happened. Distance drives fuel, and fuel drives cost. Each step has its own rate, and to get the rate of the whole thing, you multiply. That is the chain rule. Everything else today is practice.""")

    d.frame("A function inside a function", [
        ("table", ["Function", "Inside u", "Outside"], [
            ["(3x + 1)⁵", "3x + 1", "u⁵"], ["e⁻²ˣ", "−2x", "eᵘ"], ["ln(x² + 1)", "x² + 1", "ln u"], ["√(x² + 9)", "x² + 9", "√u"],
        ], [4, 3.5, 3.5]),
        ("block", "alert", "How to find the inside", [
            "Ask: with a calculator, what would I compute **first**?",
        ], 21),
    ], section=secs[0], notes="""
[1:45–2:45] Many functions work in two steps. For 3 x plus 1 to the fifth, you first compute 3 x plus 1, and then you raise it to the fifth power. We call the first step the inside, and give it the name u. The second step is the outside.
Go through the table. In e to the negative 2 x, the inside is negative 2 x. In the logarithm, it's x squared plus 1. Under the root, x squared plus 9.
If you're not sure, imagine a calculator. What would you compute first? That's the inside.""")

    d.frame("Theorem: the chain rule", [
        ("block", "block", "With y = f(u) and u = g(x)", [
            ("eq", r"\big(f(g(x))\big)' = f'(g(x)) \cdot g'(x) \qquad\quad \frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx}", "outside derivative times inside derivative"),
            "The derivative of the outside, with the inside left alone, **times** the derivative of the inside.",
        ], 21),
        ("eq", r"\frac{\Delta y}{\Delta x} = \frac{\Delta y}{\Delta u} \cdot \frac{\Delta u}{\Delta x}", "Δy/Δx = Δy/Δu · Δu/Δx", 26),
        ("text", "For small changes the rates multiply. In the limit, they become derivatives.", 20),
    ], section=secs[1], notes="""
[2:45–4:00] Here's the rule in two forms. On the left: take the derivative of the outside, leave the inside alone, and multiply by the derivative of the inside. On the right, the same thing with dy, du and dx.
Why is it true? For a small change in x, u changes a little, and then y changes a little. Delta y over delta x is delta y over delta u, times delta u over delta x. Let the changes go to 0, and each fraction becomes a derivative.
A complete proof also has to handle the case where delta u is 0, but this is the idea.""")

    d.frame("Four worked examples", [
        ("eq", r"\big((3x + 1)^5\big)' = 5(3x + 1)^4 \cdot 3 = 15(3x + 1)^4", "15(3x + 1)⁴", 25),
        ("eq", r"\big(e^{-2x}\big)' = e^{-2x} \cdot (-2) = -2e^{-2x}", "−2e⁻²ˣ", 25),
        ("eq", r"\big(\ln(x^2 + 1)\big)' = \frac{1}{x^2 + 1} \cdot 2x = \frac{2x}{x^2 + 1}", "2x/(x² + 1)", 25),
        ("eq", r"\big(\sqrt{x^2 + 9}\big)' = \frac{1}{2\sqrt{x^2 + 9}} \cdot 2x = \frac{x}{\sqrt{x^2 + 9}}", "x/√(x² + 9)", 25),
        ("text", "Each time: outside derivative, inside unchanged, **times** the inside derivative.", 20),
    ], section=secs[1], notes="""
[4:00–6:15] Four examples. The first: the outside is u to the fifth, so 5 u to the fourth, with 3 x plus 1 still inside. Then times the derivative of the inside, 3. That's 15 times 3 x plus 1 to the fourth.
The second: e to the u is its own derivative. Times negative 2.
The third: the derivative of ln u is 1 over u. So 1 over x squared plus 1, times 2 x.
The fourth: the root gives 1 over 2 times the root. Times 2 x. The 2s cancel. At x equals 4, that's 4 over 5, or 0.8.
Say it to yourself each time: outside derivative, inside unchanged, times inside derivative.""")

    d.frame("Two common mistakes", [
        ("block", "alert", "Forgetting the inside derivative", [
            "The derivative of e⁴ˣ is **4e⁴ˣ**, not e⁴ˣ.",
        ], 21),
        ("block", "alert", "Changing the inside too early", [
            "The derivative of (x² + 1)³ is **3(x² + 1)² · 2x**, not 3(2x)².",
        ], 21),
        ("block", "example", "Check by expanding", [
            ("eq", r"\big((x^2 + 1)^2\big)' = 2(x^2 + 1) \cdot 2x = 4x^3 + 4x", "4x³ + 4x"),
            "Expanding first gives x⁴ + 2x² + 1, with the same derivative.",
        ], 20),
    ], section=secs[1], notes="""
[6:15–7:30] Two mistakes happen all the time. The first is to forget the inside derivative. e to the 4 x has the derivative 4 e to the 4 x. The 4 must be there.
The second is to change the inside too early. In the first factor, the inside stays exactly as it was. Its derivative comes at the end, as a separate factor.
When the numbers are small, you can check by expanding. x squared plus 1, squared: the chain rule gives 4 x cubed plus 4 x, and so does expanding first.""")

    d.frame("What the chain rule explains", [
        ("block", "block", "Theorem: the derivatives of ln x and aˣ", [
            ("eq", r"\frac{d}{dx} \ln x = \frac{1}{x} \qquad\qquad \frac{d}{dx}\, a^x = a^x \ln a", "1/x and aˣ ln a"),
        ], 20),
        ("eq", r"e^{\ln x} = x \qquad\qquad a^x = e^{x \ln a}", "e to the ln x is x, and aˣ is e to the x ln a", 25),
        ("bullets", [
            "**ln x**: differentiate both sides of the first equation. That gives x · (ln x)' = 1.",
            "**aˣ**: use the second equation. The derivative of the inside is ln a.",
        ], 20),
        ("block", "example", "Copies of a file double every day: N(t) = 100 · 2ᵗ", [
            "After 3 days: 800 copies, growing at 800 · ln 2 ≈ **555 copies per day**.",
        ], 20),
    ], section=secs[1], notes="""
[7:30–9:00] Last time I promised to show where the derivative of ln x comes from. Start with e to the ln x, which is just x. Differentiate both sides. On the right you get 1. On the left, the chain rule gives e to the ln x, that's x, times the derivative of ln x. So x times the derivative is 1, and the derivative is 1 over x.
For any base a, write a to the x as e to the x times ln a. The chain rule gives an extra factor ln a.
An example: a file starts with 100 copies, and they double every day. After 3 days there are 800, and the number grows at 800 times ln 2, about 555 copies per day.""")

    d.frame("Combining the rules", [
        ("text", "Ask: what is the **last** operation? Start with the rule for that one.", 21),
        ("block", "example", "A product, with a chain inside", [
            ("eq", r"y = x\,e^{-x^2}", "x times e to the −x²"),
            ("eq", r"y' = 1 \cdot e^{-x^2} + x \cdot e^{-x^2}(-2x) = (1 - 2x^2)\,e^{-x^2}", "(1 − 2x²) e^(−x²)"),
        ], 20),
        ("block", "example", "A square with a quotient inside", [
            ("eq", r"y = \left(\frac{x + 1}{x - 1}\right)^2 \qquad y' = 2 \cdot \frac{x + 1}{x - 1} \cdot \frac{-2}{(x - 1)^2} = \frac{-4(x + 1)}{(x - 1)^3}", "−4(x + 1)/(x − 1)³"),
        ], 20),
    ], section=secs[2], notes="""
[9:00–10:45] Real formulas mix the rules. How do you know where to start? Ask what the last operation is.
In the first example, the last thing you do is multiply x by the exponential. So start with the product rule. Derivative of x is 1. Then keep x, and differentiate the exponential with the chain rule: negative 2 x comes out. Collect the terms.
In the second, the last thing you do is square. So start with the chain rule: 2 times the inside, times the derivative of the inside. The inside is a quotient, and its derivative is negative 2 over x minus 1 squared. Multiply, and you're done.""")

    d.frame("More layers, and a rate over time", [
        ("block", "example", "Three layers: work from the outside in", [
            ("eq", r"\big(e^{(2x+1)^2}\big)' = e^{(2x+1)^2} \cdot 2(2x + 1) \cdot 2", "outside, middle, inside"),
        ], 20),
        ("block", "example", "A ripple with radius r = 3t cm. How fast does its area grow at t = 2?", [
            ("eq", r"\frac{dA}{dt} = \frac{dA}{dr} \cdot \frac{dr}{dt} = 2\pi r \cdot 3 = 6\pi r", "6πr"),
            "At t = 2 the radius is 6: 36π ≈ **113 cm² per second**.",
        ], 20),
    ], section=secs[2], notes="""
[10:45–12:15] With three layers, keep going from the outside in. The exponential, then the square, then 2 x plus 1. Three layers, three factors.
The second example is about time. A drop of water makes a circular ripple, and its radius grows 3 centimeters per second. How fast does the area grow? The area is pi r squared. Its rate with respect to r is 2 pi r. The rate of r with respect to time is 3. Multiply: 6 pi r. After 2 seconds the radius is 6, so the area grows at 36 pi, about 113 square centimeters per second.""")

    d.frame("AI connection: the chain rule inside a model", [
        ("flow", [("Weight", "w = 2", "start"), ("Prediction", "p = 2w = 4", "times the input 2"), ("Error", "E = (p − 6)² = 4", "right answer: 6")]),
        ("eq", r"\frac{dE}{dw} = \frac{dE}{dp} \cdot \frac{dp}{dw} = 2(p - 6) \cdot 2 = 2(-2)(2) = -8", "dE/dw = 2(−2)(2) = −8", 25),
        ("bullets", [
            "The same −8 that you read from a table in Lesson 6.2.",
            "A neural network is a long chain of such steps, called **layers**.",
            "Multiplying the rates backward from the error is called **backpropagation**.",
        ], 20),
    ], notes="""
[12:15–13:45] Back to the small model from Lesson 6.2. The weight is 2. Times the input 2, that gives a prediction of 4. The right answer is 6, so the error is 4.
How does the error change with the weight? Go back along the chain. The error changes with the prediction at a rate of 2 times p minus 6, which is negative 4. The prediction changes with the weight at a rate of 2. Multiply: negative 8. That's the number we found with a table, and now it takes one line.
A neural network is a long chain of steps like this, called layers. To find the rate for every weight, the program starts at the error and multiplies backward, one layer at a time. That's called backpropagation, and it's the chain rule.""")

    d.frame("The chain rule in Python", [
        ("cols", [
            ("bullets", [
                "**Forward**: from the weight to the error.",
                "**Backward**: from the error to the weight, multiplying the rates.",
                "A tiny change in w confirms the answer.",
            ], 20),
        ], [
            ("code", "w = 2.0\np = 2 * w           # prediction\nE = (p - 6)**2      # error\n\ndE_dp = 2 * (p - 6)\ndp_dw = 2\nprint(dE_dp * dp_dw)", "-8.0"),
        ]),
    ], notes="""
[13:45–14:30] In Python, it looks like this. First forward: from the weight to the prediction to the error. Then backward: the rate of each step, multiplied together. Negative 8. In the tutorial, you'll confirm it by changing the weight a tiny bit.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: the chain rule through a sigmoid.",
        ], 20),
        ("bullets", [
            "Chain rule: the outside derivative times the inside derivative.",
            "Leave the inside alone in the first factor.",
            "Start with the rule for the last operation.",
            "Then take the **Week 6 practice quiz**. Next week: functions with several inputs.",
        ], 20),
    ], notes="""
[14:30–15:15] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and use the chain rule on a model with a sigmoid.
To sum up: the outside derivative, with the inside left alone, times the inside derivative. When you combine rules, start with the last operation.
Then take the Week 6 practice quiz. Next week, we look at functions with more than one input, because real models have many weights, not just one. See you there.""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]  # for example 6-2, to rebuild one deck
    for key, build, name in [("6-1", lesson_6_1, "week06-lesson6-1-limits.pptx"),
                             ("6-2", lesson_6_2, "week06-lesson6-2-the-derivative.pptx"),
                             ("6-3", lesson_6_3, "week06-lesson6-3-differentiation-rules.pptx"),
                             ("6-4", lesson_6_4, "week06-lesson6-4-the-chain-rule.pptx")]:
        if only and key not in only:
            continue
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
