"""Build the four Week 7 lesson decks (Topic 4, part 2: partial derivatives, gradient, maxima and minima).

    python tools/slides/build_week07.py

Writes weeks/week-07/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 13-17 minutes.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pptx.dml.color import RGBColor  # noqa: E402

from beamer_theme import INK, MAROON, ORANGE_INK, Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-07" / "slides"
TOPIC = "Week 7 · Calculus"
GREEN = RGBColor(0x2E, 0x6B, 0x3A)
SHADE = RGBColor(0xE9, 0xA8, 0x74)


def vec(*v):
    return r"\begin{bmatrix} " + r" \\ ".join(str(q) for q in v) + r" \end{bmatrix}"


def ellipse(a, b, n=60):
    return [(a * math.cos(2 * math.pi * i / n), b * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]


def surface(f, r, lift, turn=25, n=8, tilt=0.46, height=3.4, aspect=1.3):
    """A wire drawing of z = f(x, y) for -r <= x, y <= r, with the two slices through the middle."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    at = lambda x, y: (x * c - y * s, -(x * s + y * c) * tilt + lift * f(x, y))  # noqa: E731
    line = lambda g: [at(*g(-r + 2 * r * i / 30)) for i in range(31)]  # noqa: E731
    paths = []
    for k in range(n + 1):
        q = -r + 2 * r * k / n
        paths += [(line(lambda t, q=q: (t, q)), SHADE, 1), (line(lambda t, q=q: (q, t)), SHADE, 1)]
    paths += [(line(lambda t: (t, 0)), MAROON, 3), (line(lambda t: (0, t)), GREEN, 3)]
    pts = [p for path in paths for p in path[0]]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    pad = 0.12 * (max(xs) - min(xs))
    return ("plot", height, dict(x=(min(xs) - pad, max(xs) + pad), y=(min(ys) - pad * .7, max(ys) + pad * .7), paths=paths, axes=False,
                                 points=[(*at(0, 0), "", "right")], aspect=aspect))


# ------------------------------------------------------------------ Lesson 7.1
def lesson_7_1():
    d = Deck(COURSE, "Partial derivatives", "Week 7 · Lesson 7.1")
    secs = ["Several inputs", "Computing partial derivatives", "What they mean", "Differentiating twice"]

    d.title_slide("Partial derivatives", TOPIC, notes="""
[0:00–0:35] Welcome to Week 7. Last week, every function had one input. But real results depend on many things at once. Sales depend on the price and on the weather. The error of a model depends on every one of its weights.
In this lesson you'll learn how to measure the effect of one input at a time. The good news: you already know all the rules.""")

    d.outline(secs, notes="""
[0:35–0:50] Four parts: functions with several inputs, how to compute partial derivatives, what they mean, and what happens when you differentiate twice.""")

    d.frame("Functions with several inputs", [
        ("cols", [
            ("eq", "f(x, y) = 9 - x^2 - y^2", "f(x, y) = 9 − x² − y²", 27),
            ("bullets", [
                "Two numbers go in, and one number comes out.",
                "f(0, 0) = 9 and f(1, 1) = 7.",
                "The graph is a **surface**: above each point (x, y) of the floor, the height is f(x, y).",
            ], 21),
        ], [
            surface(lambda x, y: -x * x - y * y, 1.15, 0.36, height=3.7),
        ]),
    ], section=secs[0], notes="""
[0:50–2:00] Here's a function of two variables. You give it a pair of numbers, x and y, and it returns one number. Put in 0 and 0, and you get 9. Put in 1 and 1, and you get 9 minus 1 minus 1, which is 7.
What does the graph look like? With one input, the graph is a curve. With two inputs, picture a floor with x and y on it. Above every point of the floor, mark the height. All those points together make a surface. This one is a dome, with its top at 9.""")

    d.frame("Freeze one input", [
        ("cols", [
            ("bullets", [
                "How fast does f change? It depends on **which way you move**.",
                "Let x change, and hold y still. This cuts a **slice** through the surface.",
                "The edge of the slice is an ordinary curve. You know how to find its slope.",
            ], 21),
            ("text", "Slice at y = 1: f(x, 1) = 8 − x², with slope −2x.", 20),
        ], [
            ("plot", 3.9, dict(x=(-3, 3), y=(-1, 9.5), curves=[(lambda x: 8 - x * x, -3, 3, MAROON), (lambda x: 7 - 2 * (x - 1), -0.2, 2.6, ORANGE_INK)],
                               points=[(1, 7, "(1, 7)", "right")], labels=[(2.1, 8.6, "slope −2", ORANGE_INK)], tick=2, aspect=1.25)),
        ]),
    ], section=secs[0], notes="""
[2:00–3:10] Now, how fast does this function change? Standing on a hillside, that depends on which way you walk. So start simple. Walk only in the x direction, and don't let y change at all.
That's like cutting the surface with a knife. The edge of the cut is an ordinary curve. If you hold y at 1, the function becomes 8 minus x squared. That's a function of one variable, and its slope is negative 2 x. At x equals 1 the slope is negative 2.
On the lesson page you can move the knife and watch the slope change.""")

    d.frame("Partial derivatives", [
        ("block", "block", "Definition: with respect to x, hold y constant", [
            ("eq", r"\frac{\partial f}{\partial x} = f_x = \lim_{h \to 0} \frac{f(x + h, y) - f(x, y)}{h}", "∂f/∂x: change x, hold y"),
        ], 21),
        ("block", "block", "With respect to y, hold x constant", [
            ("eq", r"\frac{\partial f}{\partial y} = f_y = \lim_{h \to 0} \frac{f(x, y + h) - f(x, y)}{h}", "∂f/∂y: change y, hold x"),
        ], 21),
        ("text", "The rounded ∂ says: there are other variables, and they are held still.", 21),
    ], section=secs[1], notes="""
[3:10–4:20] That slope has a name: the partial derivative of f with respect to x. It's the same limit as in Lesson 6.2. Only x gets the small step h. The y stays where it is.
The partial derivative with respect to y works the other way around: y moves, and x stays.
We write it with a rounded d. You can also write f with a small x, which is shorter. I'll use both.""")

    d.frame("Theorem: all the old rules still work", [
        ("block", "block", "To find the partial derivative with respect to x", [
            "**Treat every other variable as a constant**, and use the rules of Week 6: power, product, quotient and chain.",
        ], 21),
        ("block", "example", "Worked example", [
            ("eq", "f(x, y) = x^3 + 4xy - y^2", "f(x, y) = x³ + 4xy − y²"),
            ("eq", r"f_x = 3x^2 + 4y \qquad f_y = 4x - 2y", "f_x = 3x² + 4y, f_y = 4x − 2y"),
            ("eq", r"f_x(1, 2) = 3 + 8 = 11 \qquad f_y(1, 2) = 4 - 4 = 0", "11 and 0"),
        ], 20),
    ], section=secs[1], notes="""
[4:20–6:00] And here's the good news. You don't need new rules. Treat the other variable as a constant, as if it were the number 5, and differentiate as usual. Why is that allowed? Because once y is fixed, this really is a function of one variable.
Take x cubed plus 4 x y minus y squared. With respect to x: x cubed gives 3 x squared. In 4 x y, the 4 y is just a constant factor, so it stays. And y squared is a constant, so it's gone.
With respect to y: x cubed is gone, 4 x y gives 4 x, and minus y squared gives minus 2 y.
At the point 1, 2 we get 11 and 0. So a small step in x raises f quickly, and a small step in y does almost nothing.""")

    d.frame("A constant term or a constant factor?", [
        ("cols", [
            ("block", "alert", "As a separate term, y disappears", [
                ("eq", r"\frac{\partial}{\partial x}(x + y^2) = 1", "1"),
            ], 21),
        ], [
            ("block", "alert", "As a factor, y stays", [
                ("eq", r"\frac{\partial}{\partial x}(x\,y^2) = y^2", "y²"),
            ], 21),
        ]),
        ("block", "example", "Powers", [
            ("eq", r"f(x, y) = x^2y^3 \qquad f_x = 2x\,y^3 \qquad f_y = 3x^2y^2", "f_x = 2xy³, f_y = 3x²y²"),
        ], 21),
        ("block", "example", "Three variables: hold two still", [
            ("eq", r"f = x^2y + yz^3 \qquad f_x = 2xy \qquad f_y = x^2 + z^3 \qquad f_z = 3yz^2", "2xy, x² + z³, 3yz²"),
        ], 21),
    ], section=secs[1], notes="""
[6:00–7:15] This is the most common mistake, so look closely. The variable y is a constant here. But where does it stand? If it's a separate term, like x plus y squared, its derivative is 0 and it disappears. If it's multiplied with x, it's a constant factor, and it stays.
In x squared times y cubed, with respect to x, you get 2 x times y cubed.
With three variables it's the same: hold two still, and differentiate with respect to the third. A function with a hundred inputs has a hundred partial derivatives.""")

    d.frame("The chain rule and the quotient rule", [
        ("block", "example", "The inside derivative is a partial derivative too", [
            ("eq", r"f = (2x + 3y)^2 \qquad f_x = 2(2x + 3y) \cdot 2 \qquad f_y = 2(2x + 3y) \cdot 3", "4(2x + 3y) and 6(2x + 3y)"),
            ("eq", r"f = e^{xy} \qquad f_x = y\,e^{xy} \qquad f_y = x\,e^{xy}", "y e^(xy) and x e^(xy)"),
        ], 20),
        ("block", "example", "The share of x in the total x + y", [
            ("eq", r"f = \frac{x}{x + y} \qquad f_x = \frac{y}{(x + y)^2} \qquad f_y = \frac{-x}{(x + y)^2}", "y/(x + y)² and −x/(x + y)²"),
            "More x raises the share of x. More y lowers it.",
        ], 20),
    ], section=secs[1], notes="""
[7:15–8:45] The chain rule: the outside derivative times the inside derivative. In the first example, the inside is 2 x plus 3 y. With respect to x its derivative is 2. With respect to y it's 3. That's the only difference.
In e to the x y, the inside is x times y. With respect to x, that gives y.
The last one is a quotient: the part of x in the total. The quotient rule gives y over the total squared, and negative x over the total squared. Look at the signs. More x raises the share, more y lowers it. Always ask whether the sign makes sense.""")

    d.frame("What the number means", [
        ("block", "example", "Iced coffee: cups per day at t °C and a price of p pesos", [
            ("eq", r"n = 50 + 4t - 2p \qquad \frac{\partial n}{\partial t} = 4 \qquad \frac{\partial n}{\partial p} = -2", "4 more cups per degree, 2 fewer per peso"),
            "At the **same price**, each extra degree sells 4 more cups.",
            "At the **same temperature**, each extra peso loses 2 cups.",
        ], 21),
        ("block", "example", "Daily income I = p · n, on a 30° day at ₱40", [
            ("eq", r"\frac{\partial I}{\partial p} = 50 + 4t - 4p = 50 + 120 - 160 = 10", "10 pesos per day for each extra peso"),
        ], 21),
    ], section=secs[2], notes="""
[8:45–10:15] What does the number tell you? A stall sells 50 plus 4 t minus 2 p cups of iced coffee, where t is the temperature and p is the price. The partial derivative with respect to t is 4. So if the price stays the same, one more degree sells 4 more cups. With respect to p it's negative 2. If the temperature stays the same, one more peso loses 2 cups. Always say what is held still. That's part of the meaning.
The income is price times cups. On a 30-degree day with a price of 40, its partial derivative with respect to the price is 10. So a slightly higher price would bring in a little more money: about 10 pesos a day for each extra peso.""")

    d.frame("Theorem: small changes add up", [
        ("block", "block", "If both inputs change a little", [
            ("eq", r"\Delta f \approx f_x\,\Delta x + f_y\,\Delta y", "Δf ≈ f_x Δx + f_y Δy"),
            "First move x, then move y, and add the two effects. (The partial derivatives must be continuous.)",
        ], 21),
        ("block", "example", "Estimate f(3.1, 2.1) for f(x, y) = x²y", [
            ("eq", r"f(3, 2) = 18 \qquad f_x = 2xy = 12 \qquad f_y = x^2 = 9", "18, 12 and 9"),
            ("eq", r"f(3.1, 2.1) \approx 18 + 12(0.1) + 9(0.1) = 20.1", "about 20.1"),
            "The exact value is 20.181.",
        ], 21),
    ], section=secs[2], notes="""
[10:15–11:30] What if both inputs change? For small changes, add the two effects. First move x: f changes by about f x times delta x. Then move y: it changes by about f y times delta y.
Example: x squared y at the point 3, 2. The value is 18, and the partial derivatives are 12 and 9. Move both inputs by 0.1. The estimate is 18 plus 1.2 plus 0.9, which is 20.1. The exact value is 20.181. That's close, and it gets better for smaller steps. We'll need this formula in the next lesson.""")

    d.frame("Differentiating twice", [
        ("block", "example", "f(x, y) = x³ + 4xy − y² again", [
            ("eq", r"f_x = 3x^2 + 4y \qquad f_y = 4x - 2y", "first derivatives"),
            ("eq", r"f_{xx} = 6x \qquad f_{xy} = 4 \qquad f_{yx} = 4 \qquad f_{yy} = -2", "f_xx = 6x, f_xy = f_yx = 4, f_yy = −2"),
        ], 21),
        ("block", "block", "Theorem (Clairaut): the order does not matter", [
            ("eq", "f_{xy} = f_{yx}", "f_xy = f_yx"),
            "It holds whenever the second partial derivatives are continuous.",
        ], 21),
    ], section=secs[3], notes="""
[11:30–12:40] A partial derivative is a function too, so you can differentiate it again. f x x means twice with respect to x. f x y means first x, then y.
In our example, f x is 3 x squared plus 4 y. Differentiate with respect to x: 6 x. With respect to y: 4. Now start from f y, which is 4 x minus 2 y. With respect to x: 4 again.
That's no accident. The mixed derivatives are equal whenever they're continuous, and that's true for every function in this course. It's called Clairaut's theorem, and it's a free check of your work. We'll use these second derivatives in Lesson 7.4.""")

    d.frame("AI connection: one error, two weights", [
        ("text", "A model computes p = 2w + b for the input 2. The right answer is 6.", 21),
        ("eq", "E(w, b) = (2w + b - 6)^2", "E(w, b) = (2w + b − 6)²", 27),
        ("eq", r"\frac{\partial E}{\partial w} = 2(2w + b - 6) \cdot 2 \qquad \frac{\partial E}{\partial b} = 2(2w + b - 6) \cdot 1", "4(2w + b − 6) and 2(2w + b − 6)", 25),
        ("bullets", [
            "At w = 2, b = 0 the rates are **−8** and **−4**.",
            "Raising either number a little lowers the error. The weight w has twice the effect of b.",
        ], 21),
    ], notes="""
[12:40–13:50] Remember the small model of last week: a weight w times the input 2. Real models usually add one more number, b, called the bias. So now the error depends on two numbers.
Take the partial derivatives with the chain rule. With respect to w, the inside derivative is 2. With respect to b, it's 1. At w equals 2 and b equals 0, we get negative 8 and negative 4.
Both are negative, so raising either number lowers the error. And w matters twice as much. A program computes one such number for every weight in a model, even when there are millions of them.""")

    d.frame("Partial derivatives in Python", [
        ("cols", [
            ("bullets", [
                "Take a tiny step in **one** input.",
                "Leave the other input alone.",
                "Compare with your formula: 11 and 0.",
            ], 21),
        ], [
            ("code", "def f(x, y):\n    return x**3 + 4*x*y - y**2\n\nh = 0.001\nprint(round((f(1+h, 2) - f(1, 2))/h, 2))\nprint(round((f(1, 2+h) - f(1, 2))/h, 2))", "11.0\n-0.0"),
        ]),
    ], notes="""
[13:50–14:30] In Python, do what the definition says. Take a tiny step in x and leave y alone. Then a tiny step in y and leave x alone. We get about 11 and 0, the numbers from our formula. Don't worry about the minus sign in front of the 0: that's a tiny negative number, rounded.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: two partial derivatives, checked by estimates.",
        ], 20),
        ("bullets", [
            "Hold every other variable still, and use the rules of Week 6.",
            "A constant term disappears, and a constant factor stays.",
            "Small changes add up: Δf is about f_x Δx + f_y Δy.",
            "The order of differentiation does not matter.",
        ], 20),
    ], notes="""
[14:30–15:10] Your turn. Answer the check questions, run the Python tutorial, and find two partial derivatives on your own.
Remember: hold the other variables still, and use the rules you know. A constant term disappears, a constant factor stays. Small changes add up. In the next lesson, we put the partial derivatives together into one vector, and that vector points somewhere very useful.""")
    return d


# ------------------------------------------------------------------ Lesson 7.2
def lesson_7_2():
    d = Deck(COURSE, "The gradient", "Week 7 · Lesson 7.2")
    secs = ["The gradient vector", "The rate in any direction", "The steepest direction"]

    d.title_slide("The gradient", TOPIC, notes="""
[0:00–0:30] You're standing on a hillside in thick fog, and you want to go up as fast as possible. Which way do you step? You can't see the top, but you can feel the slope under your feet. In this lesson, you'll learn to compute that direction.""")

    d.outline(secs, notes="""
[0:30–0:45] Three parts: the gradient vector, the rate of change in any direction, and the steepest direction of all.""")

    d.frame("One vector for all the rates", [
        ("block", "block", "The gradient", [
            ("eq", r"\nabla f = " + vec("f_x", "f_y"), "∇f, with entries f_x and f_y"),
            "The vector of all partial derivatives. With n variables, it has n entries.",
        ], 21),
        ("block", "example", "Two variables: f(x, y) = x²y", [
            ("eq", r"\nabla f = " + vec("2xy", "x^2") + r" \qquad \nabla f(3, 2) = " + vec(12, 9), "at (3, 2): entries 12 and 9"),
        ], 21),
    ], section=secs[0], notes="""
[0:45–2:00] In the last lesson we found two partial derivatives. Put them into a vector, and you have the gradient. The symbol is an upside-down triangle. You can read it as gradient of f, or del f.
Take x squared times y. The partial derivatives are 2 x y and x squared. At the point 3, 2 that's 12 and 9. Remember this example. We'll use it for the whole lesson.""")

    d.frame("More gradients", [
        ("block", "example", "Three variables: g(x, y, z) = x² + yz", [
            ("eq", r"\nabla g = " + vec("2x", "z", "y") + r" \qquad \nabla g(1, 2, 5) = " + vec(2, 5, 2), "at (1, 2, 5): entries 2, 5, 2"),
        ], 20),
        ("block", "example", "A linear function has the same gradient everywhere", [
            ("eq", r"f(x, y) = 3x + 4y \qquad \nabla f = " + vec(3, 4), "entries 3 and 4"),
        ], 20),
        ("eq", r"\nabla (f + g) = \nabla f + \nabla g \qquad \nabla (c\,f) = c\,\nabla f", "sums and constant multiples", 24),
    ], section=secs[0], notes="""
[2:00–3:00] With three variables, the gradient has three entries. Here they are 2 x, z and y. At the point 1, 2, 5, that's 2, 5, 2.
For a linear function, the partial derivatives are just the numbers in front of x and y. So the gradient is the same at every point.
And because derivatives respect sums and constant factors, gradients do too.""")

    d.frame("Level curves", [
        ("cols", [
            ("bullets", [
                "A map shows height with lines: each line joins points of the **same height**.",
                "A **level curve** joins all points where f(x, y) has one fixed value.",
                "Lines close together mean a steep surface.",
            ], 21),
            ("text", "Here: the function x²/2 + y², with its gradient at three points, drawn at one third of its length.", 19),
        ], [
            ("plot", 4.0, dict(x=(-3.4, 3.4), y=(-2.5, 2.5), tick=0, paths=[(ellipse(math.sqrt(2 * c), math.sqrt(c)), SHADE, 2) for c in (0.4, 1.2, 3, 4.6)],
                               arrows=[((2, 1), (2.667, 1.667), MAROON), ((-2, 1), (-2.667, 1.667), MAROON), ((0, -math.sqrt(1.2)), (0, -math.sqrt(1.2) * 5 / 3), MAROON)],
                               points=[(2, 1, "", "right"), (-2, 1, "", "right"), (0, -math.sqrt(1.2), "", "right")], aspect=1.36)),
        ]),
    ], section=secs[0], notes="""
[3:00–4:15] A hiking map shows mountains on flat paper. It joins all points of the same height with a line. We can do the same for any function. Each of these ovals is a level curve: along it, the function has one fixed value.
Now look at the arrows. They're gradients at three points. Do you notice something? They point outward, to higher values. And each one crosses its level curve at a right angle. That's no accident, and by the end of this lesson you'll know why.""")

    d.frame("Theorem: the rate in a direction", [
        ("block", "block", "In the direction of a unit vector u, f changes at the rate", [
            ("eq", r"\nabla f \cdot \mathbf{u} = f_x u_1 + f_y u_2", "∇f · u = f_x u₁ + f_y u₂"),
            "This rate is called the **directional derivative**.",
        ], 21),
        ("text", "**Why:** a small step of length h along u changes x by hu₁ and y by hu₂. By the small changes theorem,", 21),
        ("eq", r"\Delta f \approx f_x\,hu_1 + f_y\,hu_2", "Δf ≈ f_x hu₁ + f_y hu₂", 25),
        ("text", "Divide by h, and let h go to 0. (Again, the partial derivatives must be continuous.)", 21),
    ], section=secs[1], notes="""
[4:15–5:30] The partial derivatives give the rate in the x direction and in the y direction. What about a direction in between? Describe the direction with a unit vector u, a vector of length 1. Then the rate is a dot product: the gradient dot u.
Why? Take a small step of length h along u. Then x changes by h times u 1, and y by h times u 2. We know from the last lesson that small changes add up. So f changes by about f x times h u 1, plus f y times h u 2. Divide by the length of the step, and the h is gone. What's left is the dot product.""")

    d.frame("Three directions from one point", [
        ("eq", r"f(x, y) = x^2y \text{ at } (3, 2)\text{:} \qquad \nabla f = " + vec(12, 9), "gradient with entries 12 and 9", 20),
        ("block", "example", "The dot product with three unit vectors", [
            ("eq", r"\nabla f \cdot " + vec(1, 0) + r" = 12 \qquad \nabla f \cdot " + vec("0.8", "0.6") + r" = 9.6 + 5.4 = 15 \qquad \nabla f \cdot " + vec("-0.6", "0.8") + " = -7.2 + 7.2 = 0", "rates 12, 15 and 0"),
            "The first is f_x. The second is faster. In the third, f does not change at first.",
        ], 20),
        ("block", "alert", "Make it a unit vector first: here the length is 5", [
            ("eq", r"\mathbf{v} = " + vec(3, -4) + r" \qquad \mathbf{u} = \frac{1}{5}\,\mathbf{v} = " + vec("0.6", "-0.8") + r" \qquad \nabla f \cdot \mathbf{u} = 7.2 - 7.2 = 0", "divide by the length 5, then the rate is 0"),
        ], 20),
    ], section=secs[1], notes="""
[5:30–7:10] Let's try it with x squared y at the point 3, 2. The gradient is 12, 9.
Go in the x direction, so u is 1, 0. The dot product is 12. That's just the partial derivative, as it should be.
Now go along 0.8, 0.6. We get 9.6 plus 5.4, which is 15. That's faster than 12.
And along negative 0.6, 0.8, the two parts cancel. The rate is 0. If you start walking that way, you stay level.
One warning. The formula needs a vector of length 1. If someone gives you the direction 3, negative 4, divide by its length first, which is 5.""")

    d.frame("Theorem: the direction of steepest increase", [
        ("eq", r"\nabla f \cdot \mathbf{u} = \lVert \nabla f \rVert \, \lVert \mathbf{u} \rVert \cos \theta = \lVert \nabla f \rVert \cos \theta", "∇f · u = ‖∇f‖ cos θ", 26),
        ("table", ["Direction of u", "cos θ", "Rate of change"], [
            ["along the gradient (θ = 0°)", "1", "‖∇f‖: the **fastest increase**"],
            ["at a right angle (θ = 90°)", "0", "0: no change"],
            ["opposite to the gradient (θ = 180°)", "−1", "−‖∇f‖: the **fastest decrease**"],
        ], [5.0, 1.8, 5.3]),
        ("text", "The gradient points in the direction in which f rises fastest, and its **length** is that fastest rate.", 21),
    ], section=secs[2], notes="""
[7:10–8:50] Can any direction beat 15? This is the most important result of the week. Remember Lesson 4.2: a dot product is the product of the two lengths, times the cosine of the angle. The length of u is 1. So the rate is the length of the gradient times cosine theta.
The length of the gradient doesn't change. Only the cosine does. And the largest cosine is 1, when the angle is 0. So the function rises fastest when you go exactly along the gradient, and the rate is the gradient's length.
In the opposite direction, the cosine is negative 1. That's the fastest way down. And at a right angle, the cosine is 0: no change.""")

    d.frame("Which way, and how fast?", [
        ("cols", [
            ("block", "example", "f(x, y) = x²y at (3, 2)", [
                ("eq", r"\lVert \nabla f \rVert = \sqrt{12^2 + 9^2} = 15", "length 15"),
                ("eq", r"\mathbf{u} = \frac{1}{15}" + vec(12, 9) + " = " + vec("0.8", "0.6"), "u = (0.8, 0.6)"),
                "The largest possible rate is **15**.",
            ], 21),
            ("text", "The gradient is **perpendicular** to the level curve (dark), because the rate along a level curve is 0.", 21),
        ], [
            ("plot", 4.0, dict(x=(0.8, 5.4), y=(0.4, 3.8), tick=0, axes=False,
                               curves=[(lambda x, c=c: c / (x * x), 0.8, 5.4, SHADE) for c in (5, 9, 13, 24, 32, 42)] + [(lambda x: 18 / (x * x), 0.8, 5.4, MAROON)],
                               arrows=[((3, 2), (4.2, 2.9), ORANGE_INK)], points=[(3, 2, "(3, 2)", "below")],
                               labels=[(4.55, 3.15, "gradient", ORANGE_INK)], aspect=1.35)),
        ]),
    ], section=secs[2], notes="""
[8:50–10:10] Back to our example. The length of the gradient is the root of 144 plus 81. That's the root of 225, which is 15. So 15 is the best possible rate. The direction is the gradient divided by its length: 0.8, 0.6. That's exactly the second direction we tried.
Now the picture. The dark curve is the level curve through our point. Along it, the function doesn't change, so the rate is 0. And a rate of 0 means a right angle. That's why the gradient is always perpendicular to the level curve.
On the lesson page, turn the direction yourself and watch the rate.""")

    d.frame("A warm spot on the floor", [
        ("block", "example", "T(x, y) = 30 − x² − 2y² degrees. An ant stands at (2, 1). Which way is it warmer?", [
            ("eq", r"\nabla T = " + vec("-2x", "-4y") + r" \qquad \nabla T(2, 1) = " + vec(-4, -4) + r" \qquad \lVert \nabla T \rVert = \sqrt{32} \approx 5.66", "gradient (−4, −4), length about 5.66"),
            "Left and down at 45°. At first it gets warmer by 5.66 degrees per meter.",
        ], 20),
        ("block", "alert", "Steepest here is not the way to the top", [
            "From the ant, the warmest spot (0, 0) is 2 m left and 1 m down, not straight along the gradient. The gradient knows only what happens **near the point**, and it changes as you move.",
        ], 20),
    ], section=secs[2], notes="""
[10:10–11:40] An ant stands on a floor that's warm in the middle. The temperature is 30 minus x squared minus 2 y squared. At the point 2, 1 the gradient is negative 4, negative 4. So the ant should walk left and down, at 45 degrees. At first, it gets warmer by about 5.66 degrees per meter.
But be careful. The warmest spot is at 0, 0. From where the ant stands, that's the direction negative 2, negative 1. That's not the direction of the gradient. The gradient doesn't know where the top is. It only knows what's steepest right here. As the ant walks, the gradient changes, and the ant has to turn.
And where the gradient is zero, the surface is flat in every direction. Those points are the topic of the next two lessons.""")

    d.frame("AI connection: which way does the error grow?", [
        ("eq", r"E(w, b) = (2w + b - 6)^2 \qquad \nabla E(2, 0) = " + vec(-8, -4), "gradient (−8, −4)", 26),
        ("bullets", [
            "The error **grows** fastest along the gradient.",
            "It **falls** fastest in the opposite direction: raise both, and raise w twice as much as b.",
            "A small step from (2, 0) to (2.08, 0.04) lowers the error from 4 to **3.24**.",
            "With a million weights, the gradient has a million entries. It means the same thing.",
        ], 21),
    ], notes="""
[11:40–13:10] Now the model from the last lesson, with a weight and a bias. At 2 and 0, the gradient of the error is negative 8, negative 4. In that direction, the error grows fastest. We want the opposite. So go along 8, 4: raise w, raise b, and raise w twice as much.
Try a small step in that direction: w becomes 2.08 and b becomes 0.04. The error drops from 4 to 3.24.
A large model has millions of weights, so its gradient has millions of entries. Nobody can draw that. But the meaning is the same. It tells you how to change all the weights together so that the error changes fastest.""")

    d.frame("The gradient in Python", [
        ("cols", [
            ("bullets", [
                "A gradient is a NumPy array.",
                "**@** gives the rate in a direction.",
                "**np.linalg.norm** gives the fastest rate.",
            ], 21),
        ], [
            ("code", "import numpy as np\n\nx, y = 3, 2\ng = np.array([2*x*y, x**2])\nu = np.array([0.8, 0.6])\nprint(g)\nprint(round(g @ u, 4))\nprint(np.linalg.norm(g))", "[12  9]\n15.0\n15.0"),
        ]),
    ], notes="""
[13:10–13:50] In Python, a gradient is an array, so all the vector tools of Week 4 work. The at sign gives the dot product, and norm gives the length. Along 0.8, 0.6 the rate is 15, and that's also the length. So this is the steepest direction.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: a gradient, its fastest rate, and the rate in one direction.",
        ], 20),
        ("bullets", [
            "The gradient is the vector of partial derivatives.",
            "Its dot product with a unit vector u is the rate in the direction of u.",
            "It points where f rises fastest, and its length is that rate.",
            "It is perpendicular to the level curve.",
        ], 20),
    ], notes="""
[13:50–14:30] Your turn. Do the check questions and the tutorial, and find a gradient on your own.
To sum up: put the partial derivatives into a vector. Dot it with a unit vector, and you get the rate in that direction. The gradient itself points to the steepest increase, and its length is the rate. Next, we'll look for the points where the slope is zero: the tops and the bottoms.""")
    return d


# ------------------------------------------------------------------ Lesson 7.3
def lesson_7_3():
    d = Deck(COURSE, "Maxima and minima", "Week 7 · Lesson 7.3")
    secs = ["Critical points", "Two tests", "On an interval", "Choosing the best value"]
    cubic = lambda x: x**3 - 3 * x  # noqa: E731

    d.title_slide("Maxima and minima", TOPIC, notes="""
[0:00–0:30] What price earns the most? What shape uses the least material? Which weight gives a model the smallest error? All of these ask the same thing: where is a function highest or lowest? In this lesson, the derivative finds the answer.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: where to look, how to test what you found, what changes on an interval, and how to solve real problems.""")

    d.frame("Hills and valleys", [
        ("cols", [
            ("bullets", [
                "**Local maximum**: the top of a hill. No value nearby is larger.",
                "**Local minimum**: the bottom of a valley. No value nearby is smaller.",
                "**Global** maximum and minimum: the largest and smallest values of all.",
                "At the top and at the bottom, the tangent line is **level**.",
            ], 21),
        ], [
            ("plot", 4.1, dict(x=(-2.6, 2.6), y=(-3.4, 3.4), curves=[(cubic, -2.2, 2.2, MAROON), (lambda x: 2, -1.7, -0.3, ORANGE_INK), (lambda x: -2, 0.3, 1.7, ORANGE_INK)],
                               points=[(-1, 2, "", "above"), (1, -2, "", "below")], labels=[(-1, 2.65, "maximum", INK), (1, -2.65, "minimum", INK)], aspect=1.2)),
        ]),
    ], section=secs[0], notes="""
[0:45–1:50] First, the words. A local maximum is the top of a hill: no value close to it is larger. A local minimum is the bottom of a valley. Local means close by. Somewhere else, the function may be even higher. The largest value of all is the global maximum.
Now imagine you walk over this hill from left to right. Before the top you go up. After the top you go down. And exactly at the top, the path is level. The slope is 0.""")

    d.frame("Fermat’s theorem: the slope is 0", [
        ("block", "block", "Theorem", [
            "If f has a local maximum or minimum at c, inside its domain, and the derivative exists there, then",
            ("eq", "f'(c) = 0", "f'(c) = 0"),
        ], 21),
        ("text", "**Why:** if the slope were positive, the values just to the right would be larger and those just to the left smaller. That is neither a top nor a bottom.", 21),
        ("block", "block", "Critical point", [
            "A point c in the domain where the derivative is **0** or **does not exist**. Maxima and minima inside the domain can only be there.",
        ], 21),
    ], section=secs[0], notes="""
[1:50–3:00] That's a theorem, named after Fermat. If there's a local maximum or minimum inside the domain, and the function has a derivative there, then the derivative is 0.
Why? Suppose the slope at c were positive. Then the graph goes up through c: larger values on the right, smaller ones on the left. So c can't be a top, and it can't be a bottom. The same goes for a negative slope. Only 0 is left.
This saves a lot of work. You don't have to search everywhere. Look only at the critical points, where the derivative is 0 or doesn't exist.""")

    d.frame("Find the candidates, then test them", [
        ("block", "example", "Worked example: f(x) = x³ − 3x", [
            ("eq", "f'(x) = 3x^2 - 3 = 3(x - 1)(x + 1) = 0", "3(x − 1)(x + 1) = 0"),
            "Critical points: x = −1 with f(−1) = 2, and x = 1 with f(1) = −2.",
        ], 21),
        ("block", "alert", "A zero derivative is not enough", [
            "For f(x) = x³ the derivative 3x² is 0 at x = 0, but the graph rises before and after. It is **neither** a maximum nor a minimum.",
        ], 21),
        ("text", "A critical point is only a **candidate**. You must test it.", 21),
    ], section=secs[0], notes="""
[3:00–4:15] Try it with x cubed minus 3 x. The derivative is 3 x squared minus 3. Factor it: 3 times x minus 1 times x plus 1. It's 0 at 1 and at negative 1. These are our two candidates.
But a candidate is not yet a winner. Look at x cubed. Its derivative is 0 at x equals 0. But the graph goes up, becomes flat for a moment, and goes up again. There's no top and no bottom. So the theorem works in one direction only. Once you have a critical point, you must test it.""")

    d.frame("Theorem: the first derivative test", [
        ("text", "Where the derivative is positive, f **increases**. Where it is negative, f **decreases**.", 21),
        ("table", ["Sign of f' through c", "The graph", "At c"], [
            ["from + to −", "up, then down", "local maximum"],
            ["from − to +", "down, then up", "local minimum"],
            ["no change", "keeps its direction", "neither"],
        ], [4, 4, 4.1]),
        ("block", "example", "f(x) = x³ − 3x: test one number in each interval", [
            ("eq", r"f'(-2) = 9 \qquad f'(0) = -3 \qquad f'(2) = 9", "positive, negative, positive"),
            "Up, down, up: a local maximum at −1 and a local minimum at 1.",
        ], 20),
    ], section=secs[1], notes="""
[4:15–6:00] The first test looks at the sign of the derivative. A positive derivative means going up, and a negative one means going down. If the sign changes from plus to minus, you went up and then down. That's a maximum. From minus to plus is a minimum. If it doesn't change, it's neither.
For our cubic, pick one number in each interval. At negative 2 the derivative is 9: up. At 0 it's negative 3: down. At 2 it's 9: up. So we have a maximum at negative 1 and a minimum at 1.
This test also works at a corner, like in the absolute value function, where the derivative doesn't exist.""")

    d.frame("Theorem: the second derivative test", [
        ("cols", [
            ("block", "block", "If f'(c) = 0", [
                "f''(c) > 0: the graph bends up like a cup, a local **minimum**.",
                "f''(c) < 0: it bends down like a cap, a local **maximum**.",
                "f''(c) = 0: **no answer**. Use the first test.",
            ], 20),
        ], [
            ("block", "example", "f(x) = x³ − 3x", [
                ("eq", "f''(x) = 6x", "f''(x) = 6x"),
                ("eq", "f''(-1) = -6 < 0", "maximum at −1"),
                ("eq", "f''(1) = 6 > 0", "minimum at 1"),
            ], 20),
        ]),
        ("text", "**Why:** if f''(c) > 0, the slope is increasing and passes 0 at c. So it goes from − to +.", 21),
    ], section=secs[1], notes="""
[6:00–7:30] The second test is often faster. Differentiate again. The second derivative tells you how the slope changes, and so which way the graph bends. If it's positive, the graph bends upward, like a cup. A flat point in a cup is at the bottom: a minimum. If it's negative, the graph bends down, like a cap, and the flat point is a maximum.
For our cubic, the second derivative is 6 x. At negative 1 it's negative: a maximum. At 1 it's positive: a minimum. The same answers as before.
If the second derivative is 0, this test says nothing. Go back to the first one.""")

    d.frame("Two more functions", [
        ("block", "example", "Three critical points: f(x) = x⁴ − 2x²", [
            ("eq", r"f'(x) = 4x(x - 1)(x + 1) \qquad f''(x) = 12x^2 - 4", "critical points −1, 0, 1"),
            "At x = 0: f'' = −4, a local maximum. At x = ±1: f'' = 8, local minima with the value −1.",
        ], 20),
        ("block", "example", "With an exponential: f(x) = x · e⁻ˣ", [
            ("eq", "f'(x) = e^{-x} - xe^{-x} = (1 - x)e^{-x}", "(1 − x)e⁻ˣ"),
            "The only critical point is x = 1. The sign goes from + to −: a maximum, with the value 1/e ≈ 0.368.",
        ], 20),
    ], section=secs[1], notes="""
[7:30–9:00] Two more. The first has three critical points: negative 1, 0 and 1. Put them into the second derivative, 12 x squared minus 4. At 0 it's negative 4, so there's a maximum. At 1 and negative 1 it's 8, so there are two minima. The graph looks like a W.
The second one needs the product rule and the chain rule. Factor out e to the minus x, which is never 0. So the derivative is 0 only when x is 1. Before 1 it's positive, after 1 it's negative. A maximum.""")

    d.frame("Theorem: extreme values on a closed interval", [
        ("block", "block", "On a ≤ x ≤ b, a continuous function always has a maximum and a minimum", [
            "Each one is at a **critical point** or at an **endpoint**. Compute f at all of them and compare.",
        ], 21),
        ("block", "example", "f(x) = x³ − 3x for 0 ≤ x ≤ 3", [
            ("eq", r"f(0) = 0 \qquad f(1) = -2 \qquad f(3) = 18", "0, −2 and 18"),
            "The minimum is −2 at x = 1. The maximum is 18, at the **endpoint** x = 3, where the slope is not 0.",
        ], 21),
    ], section=secs[2], notes="""
[9:00–10:15] Often only some inputs make sense, like hours from 0 to 24. On a closed interval, there's always a highest and a lowest value, as long as the function is continuous. And there are only a few places to look: the critical points inside, and the two endpoints.
Take our cubic from 0 to 3. The only critical point inside is 1. So compare three numbers: 0, negative 2 and 18. The minimum is negative 2, at the critical point. But the maximum is 18, at the endpoint. The slope isn't 0 there. The interval simply ends. So don't forget the endpoints.""")

    d.frame("A fence by a wall", [
        ("cols", [
            ("text", "40 meters of fence, and a wall as the fourth side. What shape has the largest area?", 21),
            ("eq", "A(x) = x(40 - 2x) = 40x - 2x^2", "A(x) = 40x − 2x²", 24),
            ("eq", "A'(x) = 40 - 4x = 0", "x = 10", 24),
            ("bullets", [
                "x = 10, and A'' = −4 < 0: a maximum.",
                "The garden is **10 m by 20 m**, with 200 square meters.",
            ], 21),
        ], [
            ("plot", 4.1, dict(x=(-2, 22), y=(-2.4, 23), curves=[(lambda x: (40 * x - 2 * x * x) / 10, 0, 20, MAROON), (lambda x: 20, 6, 14, ORANGE_INK)], tick=0,
                               dashes=[((10, 0), (10, 20))], points=[(10, 20, "", "above")],
                               labels=[(10, 21.6, "200 m²", INK), (10, -1.3, "x = 10", INK), (3.2, 15, "A(x)", MAROON)], aspect=1.2)),
        ]),
    ], section=secs[3], notes="""
[10:15–11:45] A classic problem. You have 40 meters of fence for a garden next to a wall. The wall is one side, so the fence covers only three. What shape is best?
Give the unknown a name. The two sides at the wall have length x. Then 40 minus 2 x is left for the third side. The area is x times 40 minus 2 x.
Differentiate: 40 minus 4 x. That's 0 at x equals 10. The second derivative is negative 4, so it's a maximum. The garden is 10 by 20, and the area is 200 square meters.
The steps are always the same: name the variable, write the function, find the critical points, and test.""")

    d.frame("The best price", [
        ("block", "example", "A snack costs ₱20 to make. At a price of p pesos, a shop sells 120 − 2p per day.", [
            ("eq", "P(p) = (p - 20)(120 - 2p) = -2p^2 + 160p - 2400", "−2p² + 160p − 2400"),
            ("eq", r"P'(p) = -4p + 160 = 0 \quad \text{at} \quad p = 40", "p = 40"),
            ("eq", "P''(p) = -4 < 0", "a maximum"),
        ], 21),
        ("text", "At ₱40 the shop sells 40 snacks and earns 20 · 40 = **₱800** per day.", 22),
    ], section=secs[3], notes="""
[11:45–12:45] Now a price. Each snack costs 20 pesos to make, so at a price of p, the shop earns p minus 20 on each one. It sells 120 minus 2 p of them. A higher price earns more per snack, but sells fewer. Where's the best balance?
Multiply, expand, and differentiate: negative 4 p plus 160. That's 0 at 40 pesos. The second derivative is negative, so it's a maximum. The shop sells 40 snacks and earns 800 pesos a day.""")

    d.frame("AI connection: the best weight", [
        ("text", "A model p = wx and two examples: input 1 with answer 2, and input 2 with answer 6.", 21),
        ("eq", "E(w) = (w - 2)^2 + (2w - 6)^2", "E(w) = (w − 2)² + (2w − 6)²", 26),
        ("eq", "E'(w) = 2(w - 2) + 4(2w - 6) = 10w - 28 = 0", "10w − 28 = 0", 26),
        ("bullets", [
            "The best weight is **w = 2.8**, and E'' = 10 > 0 confirms a minimum.",
            "The error there is 0.64 + 0.16 = 0.8.",
            "Training a model means looking for a minimum like this one.",
        ], 21),
    ], notes="""
[12:45–14:00] And here's why this matters for AI. Training a model means making its error small. That's a minimum problem.
This model has one weight and two examples. The first example wants w to be 2, the second wants 3. No weight fits both. So add the two squared errors, and look for the lowest point. The derivative is 10 w minus 28. It's 0 at 2.8. The second derivative is 10, so it's a minimum.
So 2.8 is the best compromise. It's closer to 3, because the second example has the larger input, and so it has a stronger say.""")

    d.frame("Maxima and minima in Python", [
        ("cols", [
            ("bullets", [
                "**polyder** differentiates a polynomial.",
                "**roots** finds where it is 0.",
                "The sign of the second derivative decides.",
            ], 21),
        ], [
            ("code", "import numpy as np\n\np = [1, 0, -3, 0]    # x^3 - 3x\ndp = np.polyder(p)\nddp = np.polyder(dp)\nfor c in sorted(np.roots(dp)):\n    print(round(c, 2),\n          round(np.polyval(ddp, c), 2))", "-1.0 -6.0\n1.0 6.0"),
        ]),
    ], notes="""
[14:00–14:40] For polynomials, Python does all the steps. Polyder differentiates, and roots finds the zeros. Then put each critical point into the second derivative. At negative 1 it's negative: a maximum. At 1 it's positive: a minimum.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: the best price for a shirt.",
        ], 20),
        ("bullets", [
            "Solve f'(x) = 0 to find the critical points. They are only candidates.",
            "Test them: the sign of f' on both sides, or the sign of f''.",
            "On a closed interval, compare the endpoints too.",
        ], 20),
    ], notes="""
[14:40–15:15] Your turn. In the tutorial, you'll find the best price for a shirt.
Remember: solve f prime equals 0. Test every candidate. And on an interval, check the endpoints. In the last lesson of this week, we do the same with two inputs, and we meet a new kind of point: the saddle.""")
    return d


# ------------------------------------------------------------------ Lesson 7.4
def lesson_7_4():
    d = Deck(COURSE, "Two inputs", "Week 7 · Lesson 7.4")
    secs = ["Critical points", "Saddle points", "The second derivative test", "Choosing the best pair"]

    d.title_slide("Maxima and minima with two inputs", TOPIC, notes="""
[0:00–0:30] In the last lesson we found the best price, one number. But what if you must choose two numbers at once? The gradient from Lesson 7.2 and the test from Lesson 7.3 now come together. And at the end, you'll fit a line to data, which is a real machine learning task.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: critical points, a new kind of point called a saddle, a test that tells them apart, and some real problems.""")

    d.frame("Theorem: the gradient is zero there", [
        ("block", "block", "At a local maximum or minimum inside the domain, if the partial derivatives exist,", [
            ("eq", r"\nabla f = " + vec(0, 0), "∇f = (0, 0)"),
        ], 21),
        ("bullets", [
            "On the top of a hill, the ground is level **whichever way you face**.",
            "**Why:** hold y still. The slice has a maximum or minimum too, so its slope f_x is 0. Hold x still, and f_y is 0.",
            "A point where the gradient is zero is a **critical point**. To find it, solve two equations with two unknowns.",
        ], 21),
    ], section=secs[0], notes="""
[0:45–2:00] On the top of a hill, the ground is level whichever way you face. So both partial derivatives must be 0. In other words, the gradient is the zero vector.
Why? Hold y still and look at the slice. It's an ordinary curve, and it also has its top there. By Fermat's theorem, its slope is 0. The same works for the other slice.
So to find candidates, set both partial derivatives to 0, and solve two equations with two unknowns. You practiced that in Week 5.""")

    d.frame("A bowl", [
        ("block", "example", "f(x, y) = x² + y² − 4x − 2y + 7", [
            ("eq", r"f_x = 2x - 4 = 0 \qquad f_y = 2y - 2 = 0", "x = 2, y = 1"),
            "The critical point is (2, 1), with the value 4 + 1 − 8 − 2 + 7 = **2**.",
        ], 21),
        ("block", "example", "Maximum or minimum? Complete the squares", [
            ("eq", "f(x, y) = (x - 2)^2 + (y - 1)^2 + 2", "(x − 2)² + (y − 1)² + 2"),
            "Squares are never negative, so f is at least 2 everywhere: a **minimum**.",
        ], 21),
    ], section=secs[0], notes="""
[2:00–3:10] Let's do one. The partial derivatives are 2 x minus 4 and 2 y minus 2. Set both to 0: x is 2 and y is 1. That's the only critical point, and the value there is 2.
Is it a top or a bottom? Here you can complete the squares. The function is x minus 2 squared, plus y minus 1 squared, plus 2. Squares are never negative. So the function can't go below 2. It's a minimum.""")

    d.frame("A new kind of point: the saddle", [
        ("cols", [
            ("eq", "f(x, y) = x^2 - y^2", "f(x, y) = x² − y²", 27),
            ("bullets", [
                "Both f_x = 2x and f_y = −2y are 0 at (0, 0).",
                "Along x, f = x²: a **minimum** there.",
                "Along y, f = −y²: a **maximum** there.",
                "So (0, 0) is neither. It is a **saddle point**.",
            ], 21),
        ], [
            surface(lambda x, y: x * x - y * y, 1.15, 0.36, height=3.9),
        ]),
    ], section=secs[1], notes="""
[3:10–4:20] With two inputs, something new can happen. Take x squared minus y squared. The gradient is zero at 0, 0. Now look at the slices. Along the x direction, the dark red curve, the function is x squared, so 0 is the lowest point. Along the y direction, the green curve, it's minus y squared, so 0 is the highest point.
So it's a minimum one way and a maximum the other way. It's called a saddle point, because the surface looks like the saddle of a horse. On the lesson page you can turn this surface and compare it with a bowl and a dome.""")

    d.frame("Theorem: the test for two variables", [
        ("eq", r"D = \det \begin{bmatrix} f_{xx} & f_{xy} \\ f_{xy} & f_{yy} \end{bmatrix} = f_{xx} f_{yy} - (f_{xy})^2", "D = f_xx f_yy − (f_xy)²", 26),
        ("table", ["D at the critical point", "f_xx", "The point is"], [
            ["positive", "positive", "a local **minimum**"],
            ["positive", "negative", "a local **maximum**"],
            ["negative", "any", "a **saddle point**"],
            ["0", "any", "not decided by this test"],
        ], [4.6, 3, 4.5]),
        ("text", "Look at D first. Only when D is positive does the sign of f_xx matter.", 21),
    ], section=secs[2], notes="""
[4:20–6:00] Usually you can't just complete the squares. So here's a test, and it uses a determinant from Week 5. Put the second partial derivatives in a 2 by 2 matrix: f x x and f y y on the diagonal, and the mixed one twice. Take the determinant, and call it D.
If D is negative, it's a saddle point. You're done. If D is positive, it's a real maximum or minimum. Then f x x decides, just like in one variable: positive means a cup, so a minimum. Negative means a cap, so a maximum. If D is 0, the test doesn't decide.
The idea behind it is completing the square. The notes on the lesson page show the details.""")

    d.frame("With a mixed term", [
        ("block", "example", "f(x, y) = x² + xy + y² − 3x: find the critical point", [
            ("eq", r"f_x = 2x + y - 3 = 0 \qquad f_y = x + 2y = 0", "x = 2, y = −1"),
            "From the second, x = −2y. Then −4y + y = 3, so y = −1 and x = 2.",
        ], 21),
        ("block", "example", "Test it", [
            ("eq", r"D = \det \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} = 4 - 1 = 3 > 0 \qquad f_{xx} = 2 > 0", "D = 3, f_xx = 2"),
            "A local **minimum** at (2, −1), with the value −3.",
        ], 21),
    ], section=secs[2], notes="""
[6:00–7:20] Here's one with a mixed term. The partial derivatives are 2 x plus y minus 3, and x plus 2 y. The second equation says x is negative 2 y. Put that into the first, and y is negative 1. So x is 2.
Now the second derivatives. f x x is 2, f y y is 2, and the mixed one is 1. D is 4 minus 1, which is 3. Positive, so it's not a saddle. f x x is positive too, so it's a minimum. The value there is negative 3.""")

    d.frame("Two critical points", [
        ("block", "example", "f(x, y) = x³ + y³ − 3xy", [
            ("eq", r"f_x = 3x^2 - 3y = 0 \qquad f_y = 3y^2 - 3x = 0", "y = x² and x = y²"),
            "So y = x², and then x⁴ = x. The critical points are (0, 0) and (1, 1).",
            ("eq", r"f_{xx} = 6x \qquad f_{yy} = 6y \qquad f_{xy} = -3 \qquad D = 36xy - 9", "D = 36xy − 9"),
        ], 20),
        ("table", ["Point", "D", "f_xx", "Result"], [
            ["(0, 0)", "−9", "0", "saddle point"],
            ["(1, 1)", "27", "6", "local minimum, value −1"],
        ], [2.4, 2.4, 2.4, 4.9]),
    ], section=secs[2], notes="""
[7:20–8:50] A function can have several critical points, and each one needs its own test. Here the first equation says y equals x squared. Put that into the second, and you get x to the fourth equals x. So x is 0 or 1. That gives two points: 0, 0 and 1, 1.
D is 36 x y minus 9. It depends on the point. At 0, 0 it's negative 9: a saddle. At 1, 1 it's 27, and f x x is 6: a minimum, with the value negative 1.
So always put the point into D before you decide.""")

    d.frame("Look at D first", [
        ("block", "alert", "A positive f_xx alone does not make a minimum", [
            ("eq", r"f(x, y) = x^2 + 4xy + y^2 \qquad f_{xx} = 2 \qquad f_{yy} = 2 \qquad f_{xy} = 4", "f_xx = f_yy = 2, f_xy = 4"),
            ("eq", r"D = 2 \cdot 2 - 4^2 = -12 < 0", "D = −12"),
            "Both slices bend up, but (0, 0) is a **saddle point**.",
        ], 21),
        ("text", "Along the line y = −x the function is x² − 4x² + x² = −2x², and that goes **down**.", 21),
    ], section=secs[2], notes="""
[8:50–9:50] A warning. In this function, f x x and f y y are both positive. Along x it bends up, and along y it bends up. Surely a minimum? No. The mixed derivative is 4, so D is 4 minus 16, which is negative 12. It's a saddle.
You can see it if you walk diagonally, along y equals minus x. There the function is negative 2 x squared, and it goes down. The two slices don't show you everything. D does.""")

    d.frame("The best production plan", [
        ("block", "example", "Profit from x trays of bread and y trays of cakes", [
            ("eq", "P(x, y) = 50x + 70y - x^2 - y^2 - xy", "50x + 70y − x² − y² − xy"),
            ("eq", r"50 - 2x - y = 0 \qquad 70 - 2y - x = 0", "x = 10, y = 30"),
            ("eq", r"D = (-2)(-2) - (-1)^2 = 3 > 0 \qquad P_{xx} = -2 < 0", "a maximum"),
        ], 21),
        ("text", "The best plan is 10 trays of bread and 30 trays of cakes, for a profit of **₱1,300** per day.", 22),
    ], section=secs[3], notes="""
[9:50–11:00] Now a real choice of two numbers. A bakery makes x trays of bread and y trays of cakes, and this is its profit. Set both partial derivatives to 0. From the first, y is 50 minus 2 x. Put that into the second, and x is 10. So y is 30.
Test it: D is 4 minus 1, which is 3. Positive. And P x x is negative 2. So it's a maximum. 10 trays of bread, 30 trays of cakes, and 1,300 pesos a day.""")

    d.frame("A box with the least cardboard", [
        ("text", "An open box holds 32 liters (cubic decimeters). With a base of x by y, the height is 32/(xy).", 21),
        ("eq", r"S(x, y) = xy + \frac{64}{x} + \frac{64}{y} \qquad S_x = y - \frac{64}{x^2} = 0 \qquad S_y = x - \frac{64}{y^2} = 0", "surface area and its partial derivatives", 24),
        ("bullets", [
            "x²y = 64 and xy² = 64 give x = y, so x³ = 64 and **x = y = 4**. The height is 2.",
            "There S_xx = 2, S_yy = 2 and S_xy = 1, so D = 3 > 0: a **minimum**.",
            "The box is 4 by 4 by 2 dm and needs 48 square decimeters.",
        ], 21),
    ], section=secs[3], notes="""
[11:00–12:20] A box without a lid must hold 32 liters. Which size needs the least cardboard? The base is x by y, so the height is 32 over x y. The area is the base plus the four sides, and that simplifies to x y plus 64 over x plus 64 over y.
Set both partial derivatives to 0. You get x squared y equals 64, and x y squared equals 64. Divide one by the other: x equals y. So x cubed is 64, and x is 4. The height is 2.
D is 3 and S x x is 2, so it's a minimum. A box twice as wide as it is high.""")

    pts = [(0, 1), (1, 2), (2, 6)]
    d.frame("AI connection: fitting a line to data", [
        ("cols", [
            ("text", "Model p = wx + b, data (0, 1), (1, 2), (2, 6). Make the total squared error small:", 19),
            ("eq", "E = (b - 1)^2 + (w + b - 2)^2 + (2w + b - 6)^2", "sum of three squared errors", 19),
            ("eq", "E_w = 10w + 6b - 28 = 0", "10w + 6b = 28", 23),
            ("eq", "E_b = 6w + 6b - 18 = 0", "6w + 6b = 18", 23),
            ("bullets", [
                "Subtract: 4w = 10. So **w = 2.5** and **b = 0.5**.",
                "D = 60 − 36 = 24 > 0: a minimum, with E = 1.5.",
            ], 20),
        ], [
            ("plot", 4.2, dict(x=(-0.6, 3), y=(-0.8, 7.2), curves=[(lambda x: 2.5 * x + 0.5, -0.5, 2.65, MAROON)],
                               paths=[([(x, y), (x, 2.5 * x + 0.5)], ORANGE_INK, 3) for x, y in pts],
                               points=[(x, y, f"({x}, {y})", "right" if x == 1 else "left") for x, y in pts], aspect=1.15)),
        ]),
    ], notes="""
[12:20–14:00] And now a real machine learning task. We have three data points, and we want the line that fits them best. No line goes through all three. So for each point, take the gap between the line and the point, the short orange lines, and square it. Add the squares. That's the error, and it depends on two numbers, w and b.
Set both partial derivatives to 0. They're linear, so we get a small system, like in Week 5. Subtract the second equation from the first: 4 w is 10, so w is 2.5. Then b is 0.5.
D is 24 and E w w is 10, so it's a minimum. The best line is 2.5 x plus 0.5. This method is called least squares, and you just did it by hand. With many weights, it's the same idea: find the point where the whole gradient is zero.""")

    d.frame("Critical points in Python", [
        ("cols", [
            ("bullets", [
                "When the partial derivatives are linear, the critical point solves a **linear system**.",
                "**np.linalg.solve** finds it.",
                "Here: the best line for the three points.",
            ], 21),
        ], [
            ("code", "import numpy as np\n\n# 10w + 6b = 28\n#  6w + 6b = 18\nA = np.array([[10, 6], [6, 6]])\nr = np.array([28, 18])\nw, b = np.linalg.solve(A, r)\nprint(round(w, 4), round(b, 4))\nprint(round(np.linalg.det(A), 4))", "2.5 0.5\n24.0"),
        ]),
    ], notes="""
[14:00–14:40] In Python, write the two equations as a matrix and a right side, and let solve do the work. We get 2.5 and 0.5. And look at the matrix: 10, 6, 6, 6. Those are the second partial derivatives. So its determinant is D, 24.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: find and classify a critical point.",
        ], 20),
        ("bullets", [
            "Set both partial derivatives to 0 and solve.",
            "D < 0 means a saddle point. D > 0 with f_xx > 0 means a minimum, and with f_xx < 0 a maximum.",
            "Fitting a line to data is a minimum problem.",
            "Then take the **Week 7 practice quiz**. Next week: the area under a curve.",
        ], 20),
    ], notes="""
[14:40–15:20] Your turn. Do the check questions and the tutorial, and classify a critical point on your own.
Remember: set the gradient to zero, solve, and test with D. Look at D first.
Then take the Week 7 practice quiz. Next week, we finish calculus with a different question: how large is the area under a curve? See you there.""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]  # for example 7-2, to rebuild one deck
    for key, build, name in [("7-1", lesson_7_1, "week07-lesson7-1-partial-derivatives.pptx"),
                             ("7-2", lesson_7_2, "week07-lesson7-2-the-gradient.pptx"),
                             ("7-3", lesson_7_3, "week07-lesson7-3-maxima-and-minima.pptx"),
                             ("7-4", lesson_7_4, "week07-lesson7-4-maxima-and-minima-with-two-inputs.pptx")]:
        if only and key not in only:
            continue
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
