"""Build the four Week 11 lesson decks (Topic 5, part 2: random variables, expected value and variance, distributions).

    python tools/slides/build_week11.py

Writes weeks/week-11/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 13-17 minutes.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pptx.dml.color import RGBColor  # noqa: E402

from beamer_theme import GOLD, INK, MAROON, MUTED, ORANGE_INK, Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-11" / "slides"
TOPIC = "Week 11 · Probability"
GOLD_FILL = RGBColor(0xEB, 0xDD, 0xB0)
ORANGE_FILL = RGBColor(0xF3, 0xCF, 0xB2)
MAROON_FILL = RGBColor(0xD9, 0xB8, 0xBC)
PLAIN_FILL = RGBColor(0xF8, 0xF2, 0xE7)


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def bars(p, names=None, tops=None, hot=(), start=0, aspect=1.4, marks=(), fill=ORANGE_FILL):
    """Bar chart for a "plot" element. p: heights, names: text under the bars, tops: text above them,
    hot: positions of the dark bars, marks: (position, text) of triangles under the axis."""
    n, top = len(p), max(p)
    h = [v / top for v in p]
    labels = [(i + 0.5, -0.09, str(names[i] if names else i + start), INK) for i in range(n) if not names or names[i] != ""]
    labels += [(i + 0.5, h[i] + 0.08, tops[i], MAROON) for i in range(n) if tops and tops[i]]
    polys = [(box(i + 0.1, 0, i + 0.9, h[i]), MAROON if i in hot else fill) for i in range(n) if h[i] > 0]
    polys += [([(x, -0.17), (x - n * 0.025, -0.27), (x + n * 0.025, -0.27)], GOLD) for x, _ in marks]
    labels += [(x, -0.35, t, ORANGE_INK) for x, t in marks]
    return dict(x=(-0.2, n + 0.2), y=(-0.44 if marks else -0.2, 1.2), axes=False, polys=polys,
                paths=[([(0, 0), (n, 0)], MUTED, 1.5)], labels=labels, aspect=aspect)


def region(f, a, b, n=80):
    """Points of the area under f from a to b."""
    return [(a, 0)] + [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)] + [(b, 0)]


def bell(m=0.0, s=1.0):
    return lambda x: math.exp(-(x - m) ** 2 / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


# ------------------------------------------------------------------ Lesson 11.1
def lesson_11_1():
    d = Deck(COURSE, "Random variables", "Week 11 · Lesson 11.1")
    secs = ["From outcomes to numbers", "Discrete", "Add up from the left", "Continuous"]

    d.title_slide("Random variables", TOPIC, notes="""
[0:00–0:35] Welcome to Week 11. Last week, we found the probabilities of events. This week, we give numbers to outcomes. How many messages will I get? How long will I wait? How many answers will the model get right? All of these are numbers that depend on chance, and they have a name: random variables.""")

    d.outline(secs, notes="""
[0:35–0:50] Four parts: from outcomes to numbers, discrete variables, the running sum, and continuous variables.""")

    d.frame("Three coin flips, one number", [
        ("cols", [
            ("block", "block", "Random variable", [
                "A **random variable** X gives a number to every outcome in the sample space.",
            ], 21),
            ("bullets", [
                "Here, X = number of heads.",
                "HTH has the number 2.",
                "**X** is the variable, **x** is one of its values.",
            ], 21),
        ], [
            ("table", ["x", "Outcomes", "P(X = x)"], [
                ["0", "TTT", "1/8"],
                ["1", "HTT, THT, TTH", "3/8"],
                ["2", "HHT, HTH, THH", "3/8"],
                ["3", "HHH", "1/8"],
            ], [0.9, 3.2, 1.7]),
        ]),
    ], section=secs[0], notes="""
[0:50–2:20] Flip a coin three times. There are eight outcomes, for example heads, tails, heads. Often, you only want to know how many heads there were. So give each outcome a number.
That's a random variable. It's really a function: an outcome goes in, and a number comes out. We use a capital X for the variable, and a small x for one of its values.
Now sort the eight outcomes by their number. Only one has no heads. Three have one head, three have two, and one has three. All eight are equally likely, so the probabilities are 1 eighth, 3 eighths, 3 eighths and 1 eighth.""")

    d.frame("Count or measure?", [
        ("table", ["Discrete: you count", "Continuous: you measure"], [
            ["number of messages today", "time until the next message"],
            ["number of wrong answers", "weight of a package"],
            ["label of a model, as a number", "temperature of a chip"],
        ], [6, 6]),
        ("bullets", [
            "**Discrete:** separate values that you can list, such as 0, 1, 2, 3.",
            "**Continuous:** every value in an interval is possible.",
        ], 23),
    ], section=secs[0], notes="""
[2:20–3:20] There are two kinds of random variables. A discrete one has separate values. You usually get it by counting: 0 messages, 1 message, 2 messages. There's nothing between 1 and 2.
A continuous one can take every value in an interval. You usually get it by measuring: a time, a weight, a temperature. Ask yourself: do I count it, or do I measure it?""")

    d.frame("The probability function", [
        ("block", "block", "For a discrete random variable", [
            ("eq", r"p(x) = P(X = x)", "p(x) = P(X = x)"),
            "All values with their probabilities are the **distribution** of X.",
        ], 21),
        ("block", "block", "Theorem: a table is a distribution exactly when", [
            ("eq", r"p(x) \ge 0 \text{ for every } x \qquad \text{and} \qquad \sum_{x} p(x) = 1", "p(x) ≥ 0 and Σ p(x) = 1"),
            "**Why:** the events “X = x” are disjoint, and one of them must happen.",
        ], 21),
    ], section=secs[1], notes="""
[3:20–4:25] For a discrete variable, the probability function p of x tells you how likely each value is. The whole table is called the distribution.
Which tables are allowed? No number may be negative, and all of them must add up to 1. That's because X takes exactly one of its values. You know this from the basic rules in Lesson 10.2.""")

    d.frame("How many days does a delivery take?", [
        ("cols", [
            ("table", ["x (days)", "p(x)"], [["1", "0.10"], ["2", "0.30"], ["3", "?"], ["4", "0.20"], ["5", "0.05"]], [2.9, 2.9]),
        ], [
            ("text", "The numbers must add up to 1:", 21),
            ("eq", r"p(3) = 1 - 0.65 = 0.35", "p(3) = 0.35", 25),
            ("text", "At most 2 days? The values are disjoint, so add:", 21),
            ("eq", r"P(X \le 2) = 0.10 + 0.30 = 0.40", "0.40", 25),
        ]),
    ], section=secs[1], notes="""
[4:25–5:25] A shop counts how long its deliveries take. One number in the table is missing. Can you find it? The others add up to 0.65. So the missing one is 0.35.
And how likely is a delivery within 2 days? One day or two days. These can't both happen, so add: 0.4.""")

    d.frame("The cumulative distribution function", [
        ("block", "block", "Add up all probabilities up to x", [
            ("eq", r"F(x) = P(X \le x)", "F(x) = P(X ≤ x)"),
        ], 21),
        ("table", ["x (days)", "1", "2", "3", "4", "5"], [
            ["p(x)", "0.10", "0.30", "0.35", "0.20", "0.05"],
            ["F(x)", "0.10", "0.40", "0.75", "0.95", "1"],
        ], [2.6, 1.9, 1.9, 1.9, 1.9, 1.9]),
        ("text", "F never goes down, and it climbs from 0 to 1.", 22),
    ], section=secs[2], notes="""
[5:25–6:30] Questions like "at most 2 days" come up all the time. So there's a function for them: capital F of x, the cumulative distribution function. It's a running sum.
Start at the left: 0.1. Add 0.3, that's 0.4. Add 0.35, that's 0.75. Then 0.95, and at the end always 1. Now you can read that a delivery takes at most 3 days with the probability 0.75.""")

    d.frame("Theorem: probabilities from F", [
        ("eq", r"P(a < X \le b) = F(b) - F(a) \qquad P(X > a) = 1 - F(a)", "F(b) − F(a) and 1 − F(a)", 27),
        ("block", "example", "Deliveries", [
            ("eq", r"P(X > 3) = 1 - F(3) = 1 - 0.75 = 0.25", "0.25"),
            ("eq", r"P(2 \le X \le 4) = F(4) - F(1) = 0.95 - 0.10 = 0.85", "0.85"),
        ], 21),
        ("text", "The 2 must stay **in**, so subtract F(1) and not F(2).", 22),
    ], section=secs[2], notes="""
[6:30–7:45] With F, every question becomes a subtraction. More than a: that's 1 minus F of a. Between a and b: F of b minus F of a.
More than 3 days: 1 minus 0.75 is 0.25. From 2 to 4 days: here you have to be careful. F of 4 has everything up to 4. You want to remove only day 1, because day 2 should stay in. So subtract F of 1: 0.95 minus 0.1 is 0.85.""")

    d.frame("Waiting for a bus", [
        ("cols", [
            ("bullets", [
                "A bus comes every 10 minutes. You arrive at a random moment.",
                "3 minutes, 3.7, 3.7128 … There are too many values for a table.",
                "So use an **area** (Week 8). The total area is 1, so the height is 1/10.",
            ], 21),
            ("eq", r"P(3 \le X \le 7) = 4 \cdot \frac{1}{10} = 0.4", "0.4", 25),
        ], [
            ("plot", 3.4, dict(x=(-1.2, 11.4), y=(-0.035, 0.16), axes=False,
                               polys=[(box(0, 0, 10, 0.1), PLAIN_FILL), (box(3, 0, 7, 0.1), ORANGE_FILL)],
                               paths=[([(-0.6, 0), (10.9, 0)], MUTED, 1.5), ([(0, 0), (0, 0.1), (10, 0.1), (10, 0)], MAROON, 3)],
                               labels=[(5, 0.05, "0.4", INK), (0, -0.016, "0", MUTED), (3, -0.016, "3", ORANGE_INK), (7, -0.016, "7", ORANGE_INK), (10, -0.016, "10", MUTED), (-0.65, 0.1, "0.1", MUTED), (5, 0.125, "f(x) = 0.1", MAROON)], aspect=1.6)),
        ]),
    ], section=secs[3], notes="""
[7:45–9:00] Now a continuous variable. A bus comes every 10 minutes, and you arrive at a random moment. How long do you wait? 3 minutes, 3.7 minutes, 3.7128 minutes. You can't put all these values in a table.
So we draw a curve, and use the area under it. No waiting time is more likely than another, so the curve is flat. The total area must be 1. The width is 10, so the height is one tenth.
How likely is a wait from 3 to 7 minutes? That's a rectangle with the width 4 and the height one tenth: 0.4.""")

    d.frame("Definition: density", [
        ("block", "block", "A continuous random variable X has a density f with", [
            "f(x) ≥ 0 for every x, and a total area of 1 under the graph.",
            ("eq", r"P(a \le X \le b) = \int_{a}^{b} f(x)\,dx", "P(a ≤ X ≤ b) = area under f from a to b"),
        ], 21),
        ("block", "block", "Theorem: a single value has the probability 0", [
            ("eq", r"P(X = a) = \int_{a}^{a} f(x)\,dx = 0", "P(X = a) = 0"),
            "One point has no width. So for a continuous X, ≤ and < give the same answer.",
        ], 21),
    ], section=secs[3], notes="""
[9:00–10:15] This curve is called a density. It's never negative, and the total area is 1. The probability of an interval is the integral over it.
And here's something strange. The probability of one exact value is 0. You will never wait exactly 3 minutes, down to the last digit. The area above a single point has no width. That's why it doesn't matter if you write "less than" or "at most" for a continuous variable. For a discrete one, it does matter.""")

    d.frame("A density that rises", [
        ("cols", [
            ("text", "f(x) = 2x from 0 to 1. The total area:", 21),
            ("eq", r"\int_{0}^{1} 2x\,dx = 1^2 - 0^2 = 1", "1", 24),
            ("text", "So F(x) = x², and", 21),
            ("eq", r"P(0.5 \le X \le 0.8) = 0.64 - 0.25 = 0.39", "0.39", 23),
            ("block", "alert", "A density is not a probability", [
                "Here f(1) = 2. Only the **area** is a probability.",
            ], 19),
        ], [
            ("plot", 4.0, dict(x=(-0.15, 1.15), y=(-0.28, 2.3), axes=False, polys=[(region(lambda x: 2 * x, 0.5, 0.8), ORANGE_FILL)],
                               curves=[(lambda x: 2 * x, 0, 1, MAROON)], paths=[([(-0.05, 0), (1.1, 0)], MUTED, 1.5), ([(0, 0), (0, 2.2)], MUTED, 1.5)], dashes=[((1, 0), (1, 2))],
                               labels=[(0.65, 0.45, "0.39", INK), (0.5, -0.14, "0.5", ORANGE_INK), (0.8, -0.14, "0.8", ORANGE_INK), (1, -0.14, "1", MUTED), (0.45, 1.45, "f(x) = 2x", MAROON), (-0.08, 2, "2", MUTED)], aspect=1.4)),
        ]),
    ], section=secs[3], notes="""
[10:15–12:00] A density doesn't have to be flat. Take f of x equals 2x, from 0 to 1. Is it a density? It's not negative, and by the fundamental theorem, the area is 1 squared minus 0 squared, so 1. Yes.
The area up to x is x squared, so that's our F. From 0.5 to 0.8: 0.64 minus 0.25 is 0.39.
Look at the right end. The height there is 2. Can a probability be 2? No! But a density can. The height only tells you where the values are packed closely. Only the area is a probability.
On the lesson page, you can move both ends of the interval.""")

    d.frame("Side by side", [
        ("table", ["", "Discrete", "Continuous"], [
            ["described by", "probability function p(x)", "density f(x)"],
            ["total", "all p(x) add up to 1", "area under f is 1"],
            ["probability", "add the values of p", "find the area under f"],
            ["P(X = a)", "p(a)", "0"],
            ["F(x)", "sum up to x", "area up to x"],
        ], [2.6, 4.7, 4.7]),
    ], section=secs[3], notes="""
[12:00–12:50] Here are the two kinds side by side. For a discrete variable, you add. For a continuous one, you find an area. The idea is always the same: the total is 1, and F of x collects everything up to x.""")

    d.frame("AI connection: how a chatbot picks a word", [
        ("table", ["Next word", "tea", "coffee", "water"], [["p", "0.5", "0.3", "0.2"], ["F", "0.5", "0.8", "1"]], [3, 2.9, 2.9, 2.9]),
        ("bullets", [
            "Draw a number U between 0 and 1 with a flat density.",
            "Take the first word whose F is at least U. For U = 0.62 this is **coffee**.",
            "“Coffee” covers the interval from 0.5 to 0.8. Its length is 0.3, so its probability is 0.3.",
        ], 22),
    ], notes="""
[12:50–14:10] A language model gives a probability to every possible next word. But how does it pick one? With both kinds of random variables.
Compute the running sum F. Then draw a random number between 0 and 1, all equally likely. Say it's 0.62. Go along F and take the first word that reaches 0.62. That's "coffee".
Why does it work? "Coffee" owns the interval from 0.5 to 0.8. Its length is 0.3, so the random number lands there with the probability 0.3. Exactly what we wanted.""")

    d.frame("Random variables in Python", [
        ("cols", [
            ("bullets", [
                "Values and probabilities are two lists.",
                "**cumsum** makes the running sum F.",
                "Python counts positions from 0, so F[2] belongs to x = 3.",
            ], 22),
        ], [
            ("code", "import numpy as np\n\nx = np.array([1, 2, 3, 4, 5])\np = np.array([0.1, 0.3, 0.35, 0.2, 0.05])\nF = np.cumsum(p)\nprint(F.round(2))\nprint(round(1 - F[2], 2))", "[0.1  0.4  0.75 0.95 1.  ]\n0.25"),
        ]),
    ], notes="""
[14:10–14:45] In Python, a distribution is just two lists. The function cumsum gives you the running sum. The last line finds the probability of more than 3 days: 0.25, as before.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: the larger number of two dice.",
        ], 20),
        ("bullets", [
            "A random variable gives a number to every outcome.",
            "Discrete: a table that adds up to 1. Continuous: a curve with the area 1.",
            "F(x) = P(X ≤ x) works for both.",
        ], 20),
    ], notes="""
[14:45–15:20] Your turn. Do the check questions, run the tutorial, and find the distribution of the larger number of two dice.
Remember: a random variable turns outcomes into numbers. Discrete means a table, continuous means a curve with an area. In the next lesson, we describe a whole distribution with only two numbers.""")
    return d


# ------------------------------------------------------------------ Lesson 11.2
def lesson_11_2():
    d = Deck(COURSE, "Expected value and variance", "Week 11 · Lesson 11.2")
    secs = ["The expected value", "Rules for the mean", "The variance", "Rules for the variance"]

    d.title_slide("Expected value and variance", TOPIC, notes="""
[0:00–0:30] A distribution can be a long table or a whole curve. Often you want something shorter: Where is the center? And how far do the values spread? In this lesson, you'll learn two numbers that answer these questions.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: the expected value, its rules, the variance, and its rules.""")

    d.frame("The average you expect", [
        ("text", "A game pays 10 points with the probability 0.1, 5 points with 0.3, and nothing with 0.6. Think of 100 rounds:", 21),
        ("eq", r"\frac{10 \cdot 10 + 30 \cdot 5 + 60 \cdot 0}{100} = 10 \cdot 0.1 + 5 \cdot 0.3 + 0 \cdot 0.6 = 2.5", "2.5", 25),
        ("block", "block", "Expected value (mean)", [
            ("eq", r"E(X) = \mu = \sum_{x} x \cdot p(x)", "E(X) = Σ x · p(x)"),
            "In words: each value times its probability, all added up.",
        ], 21),
    ], section=secs[0], notes="""
[0:45–2:15] A game pays 10 points with the probability 0.1, 5 points with 0.3, and otherwise nothing. What do you get per round, on average?
Imagine 100 rounds. In the long run, about 10 of them pay 10 points, 30 pay 5 points, and 60 pay nothing. Add it all up and divide by 100: 2.5 points per round.
Now look at the right side. The 100 is gone. What's left is each value times its probability. That's the expected value. We write E of X, or the Greek letter mu.""")

    d.frame("One die, and a balance", [
        ("cols", [
            ("eq", r"E(X) = \frac{1 + 2 + 3 + 4 + 5 + 6}{6} = 3.5", "3.5", 25),
            ("bullets", [
                "Put the probabilities on a beam as weights. It **balances** at the expected value.",
                "A die never shows 3.5. The expected value is an average, not the most likely value.",
            ], 21),
        ], [
            ("plot", 3.4, dict(x=(0, 7), y=(-1.3, 2.4), axes=False, polys=[(box(k - 0.3, 0.08, k + 0.3, 1.1), ORANGE_FILL) for k in range(1, 7)] + [([(3.5, -0.08), (3.15, -0.8), (3.85, -0.8)], GOLD)],
                               paths=[([(0.4, 0), (6.6, 0)], MAROON, 6)], labels=[(k, 0.55, str(k), INK) for k in range(1, 7)] + [(3.5, 1.65, "each 1/6", MUTED), (3.5, -1.05, "3.5", MAROON)], aspect=1.65)),
        ]),
    ], section=secs[0], notes="""
[2:15–3:35] Roll one die. All six numbers have the probability one sixth. Add them up and divide by 6: 3.5.
Here's a picture. Put the probabilities as weights on a beam. The point where the beam balances is the expected value. On the lesson page, you can move the support and try it.
And don't be confused by the word "expected". A die never shows 3.5. It's the average over many rolls. So don't round it.""")

    d.frame("Is the ticket worth it?", [
        ("block", "example", "It costs 2 pesos, wins 10 with 0.1 and 3 with 0.2", [
            ("eq", r"10 \cdot 0.1 + 3 \cdot 0.2 + 0 \cdot 0.7 = 1.60", "1.60"),
            "You pay 2.00, so you expect to **lose 0.40 pesos** per ticket.",
        ], 21),
        ("block", "block", "For a continuous variable, the sum becomes an integral", [
            ("eq", r"E(X) = \int x \cdot f(x)\,dx \qquad f(x) = 2x: \; \int_{0}^{1} 2x^2\,dx = \frac{2}{3}", "E(X) = 2/3 for f(x) = 2x"),
        ], 21),
    ], section=secs[0], notes="""
[3:35–5:00] A lottery ticket costs 2 pesos. It wins 10 pesos with the probability 0.1, and 3 pesos with 0.2. Is it worth it? The expected prize is 1 plus 0.6, so 1.60 pesos. You pay 2 pesos. On average, you lose 0.40 pesos. You can be lucky once, but the seller wins in the long run.
For a continuous variable, the idea is the same. Only the sum becomes an integral. For our density 2x, that's the integral of 2 x squared, so two thirds. It's more than one half, because large values are more likely.""")

    d.frame("Theorem: linearity", [
        ("block", "block", "For any random variables X and Y", [
            ("eq", r"E(aX + b) = a \cdot E(X) + b \qquad E(X + Y) = E(X) + E(Y)", "E(aX + b) = aE(X) + b, E(X + Y) = E(X) + E(Y)"),
            "The second rule is always true, even if X and Y depend on each other.",
        ], 21),
        ("block", "example", "40 pesos per day plus 15 per delivery, and 12 deliveries expected", [
            ("eq", r"E(15X + 40) = 15 \cdot 12 + 40 = 220", "220"),
        ], 21),
        ("text", "The sum of two dice: 3.5 + 3.5 = **7**. No table with 36 outcomes needed.", 22),
    ], section=secs[1], notes="""
[5:00–6:25] The expected value has two very friendly rules. If you multiply by a and add b, the mean does the same. And the mean of a sum is the sum of the means. Always. Even if the two variables depend on each other.
A driver gets 40 pesos per day and 15 pesos per delivery. With 12 expected deliveries, that's 15 times 12 plus 40: 220 pesos.
And the sum of two dice? 3.5 plus 3.5 is 7. You don't need the big table.""")

    d.frame("Same mean, different spread", [
        ("cols", [
            ("plot", 3.0, bars([0, 0.2, 0.6, 0.2, 0], start=1, tops=["", "0.2", "0.6", "0.2", ""], aspect=1.75)),
            ("text", "**Service A:** 3 days on average. You can plan.", 21),
        ], [
            ("plot", 3.0, bars([0.4, 0, 0.2, 0, 0.4], start=1, tops=["0.4", "", "0.2", "", "0.4"], aspect=1.75, fill=MAROON_FILL)),
            ("text", "**Service B:** also 3 days on average. You cannot plan.", 21),
        ]),
        ("text", "We need a second number: how far are the values from the mean?", 22),
    ], section=secs[2], notes="""
[6:25–7:20] Here are two delivery services. Both need 3 days on average. With service A, it's nearly always 2, 3 or 4 days. With service B, it's often 1 day and often 5.
If you have to plan, you want A. But the mean doesn't tell you that. We need a second number, one that measures how far the values are from the mean.""")

    d.frame("Definition: variance and standard deviation", [
        ("block", "block", "The expected squared distance from the mean", [
            ("eq", r"\text{Var}(X) = \sum_{x} (x - \mu)^2 \cdot p(x) \qquad \sigma = \sqrt{\text{Var}(X)}", "Var(X) = Σ (x − μ)² p(x), σ = √Var(X)"),
            "If X is in days, the variance is in days squared, and σ is in days again.",
        ], 21),
        ("block", "example", "The two services, both with the mean 3", [
            ("eq", r"\text{A: } 1^2 \cdot 0.2 + 0 + 1^2 \cdot 0.2 = 0.4 \qquad \sigma \approx 0.63", "A: 0.4, σ ≈ 0.63"),
            ("eq", r"\text{B: } 2^2 \cdot 0.4 + 0 + 2^2 \cdot 0.4 = 3.2 \qquad \sigma \approx 1.79", "B: 3.2, σ ≈ 1.79"),
        ], 21),
    ], section=secs[2], notes="""
[7:20–9:00] Take each value and subtract the mean. That's the distance. Values below the mean give a negative number, so square it. Then take the expected value of these squares. That's the variance.
There's one problem: if X is in days, the variance is in days squared. So take the square root. That's the standard deviation, sigma, and it's in days again.
Service A: the values 2 and 4 have the distance 1. So the variance is 0.4, and sigma is about 0.63 days. Service B: the distance is 2, squared that's 4. The variance is 3.2, and sigma is about 1.8 days. Almost three times as much.""")

    d.frame("Theorem: a shorter way", [
        ("eq", r"\text{Var}(X) = E(X^2) - \mu^2", "Var(X) = E(X²) − μ²", 30),
        ("text", "The mean of the squares minus the square of the mean.", 22),
        ("block", "example", "One die, with μ = 3.5", [
            ("eq", r"E(X^2) = \frac{1 + 4 + 9 + 16 + 25 + 36}{6} = \frac{91}{6} \approx 15.17", "91/6 ≈ 15.17"),
            ("eq", r"\text{Var}(X) = \frac{91}{6} - 12.25 = \frac{35}{12} \approx 2.92 \qquad \sigma \approx 1.71", "35/12 ≈ 2.92, σ ≈ 1.71"),
        ], 21),
    ], section=secs[2], notes="""
[9:00–10:25] By hand, this way is faster. Find the mean of the squares, and subtract the square of the mean.
For a die: the squares are 1, 4, 9, 16, 25 and 36. Their mean is 91 over 6, about 15.17. The square of 3.5 is 12.25. The difference is about 2.92. So sigma is about 1.71.
And a good check: a variance is never negative. If yours is, you subtracted in the wrong order.""")

    d.frame("Theorem: rules for the variance", [
        ("block", "block", "Scaling, shifting and adding", [
            ("eq", r"\text{Var}(aX + b) = a^2 \cdot \text{Var}(X)", "Var(aX + b) = a² Var(X)"),
            ("eq", r"\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) \quad \text{if X and Y are independent}", "Var(X + Y) = Var(X) + Var(Y) if independent"),
        ], 21),
        ("block", "example", "Temperature: mean 28 °C, σ = 2 °C. In Fahrenheit it is 1.8X + 32.", [
            "Mean: 1.8 · 28 + 32 = **82.4 °F**. Standard deviation: 1.8 · 2 = **3.6 °F**.",
        ], 21),
        ("text", "A shift moves all values together, so no distance changes.", 22),
    ], section=secs[3], notes="""
[10:25–11:50] The variance has rules, too. Adding a number b changes nothing, because all values and the mean move together. Multiplying by a makes every distance a times as large, so the variance gets a squared.
And if two variables are independent, their variances add up. This one needs independence. The rule for the mean didn't.
Example: the temperature has a mean of 28 degrees Celsius and a sigma of 2. In Fahrenheit, multiply by 1.8 and add 32. The mean becomes 82.4. Sigma is only multiplied: 3.6. The 32 doesn't matter.""")

    d.frame("Add variances, not standard deviations", [
        ("block", "example", "The sum of two independent dice", [
            ("eq", r"\text{Var}(X + Y) = \frac{35}{12} + \frac{35}{12} = \frac{35}{6} \approx 5.83 \qquad \sigma \approx 2.42", "35/6 ≈ 5.83, σ ≈ 2.42"),
        ], 21),
        ("block", "alert", "A common mistake", [
            "1.71 + 1.71 = 3.42 is **wrong**. With two dice, a high roll and a low roll can even out, so the sum spreads less.",
        ], 21),
        ("text", "Standard deviations 3 and 4? Then the sum has √(3² + 4²) = **5**.", 22),
    ], section=secs[3], notes="""
[11:50–12:50] Two dice again. They're independent, so add the variances: 35 over 6, about 5.83. Then take the square root: about 2.42.
Don't add the standard deviations. That would give 3.42, and it's wrong. Think about it: if one die is high and the other one is low, they even out.
It looks like Pythagoras: 3 and 4 give 5, not 7.""")

    d.frame("AI connection: which mistake costs less?", [
        ("text", "An email is spam with the probability p = 0.8. Hiding a normal email costs 10, showing a spam email costs 1.", 21),
        ("table", ["Action", "Expected cost", "For p = 0.8"], [
            ["hide the email", "10 · (1 − p)", "10 · 0.2 = 2"],
            ["show the email", "1 · p", "**0.8**"],
        ], [4, 4, 4]),
        ("bullets", [
            "So show it, although it is probably spam.",
            "Hiding is better only if 10(1 − p) < p, so if p > 10/11 ≈ 0.91.",
        ], 22),
    ], notes="""
[12:50–14:20] A spam filter thinks that an email is spam with the probability 0.8. Should it hide the email? Not so fast. The two mistakes are not equally bad. If you never see an important email, that's terrible. Say it costs 10. One spam email in your inbox costs only 1.
Compute the expected cost. Hiding: 10 times 0.2 is 2. Showing: 1 times 0.8 is 0.8. So show it, even though it's probably spam. Hiding only pays off above 91%.
This is how many AI systems decide: the model gives the probabilities, and the expected value turns them into an action.""")

    d.frame("Mean and variance in Python", [
        ("cols", [
            ("bullets", [
                "The mean is a **dot product** (Lesson 4.2).",
                "The variance is the dot product of the squared distances and p.",
            ], 22),
        ], [
            ("code", "import numpy as np\n\nx = np.array([1, 2, 3, 4, 5, 6])\np = np.full(6, 1/6)\nmu = x @ p\nvar = (x - mu)**2 @ p\nprint(round(mu, 2), round(var, 2))\nprint(round(np.sqrt(var), 2))", "3.5 2.92\n1.71"),
        ]),
    ], notes="""
[14:20–14:50] In Python, the mean is a dot product: values times probabilities, added up. The variance is another one. Three short lines, and you have everything.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: the repair costs of a machine.",
        ], 20),
        ("bullets", [
            "E(X): each value times its probability. Means always add up.",
            "Var(X) = E(X²) − μ², and σ is its square root.",
            "Variances add up only for independent variables.",
        ], 20),
    ], notes="""
[14:50–15:25] Your turn. Do the check questions, run the tutorial, and find the mean and the spread of a repair bill.
Remember: the mean is the balance point, and sigma tells you how far the values spread around it. In the next lesson, we count successes, and these two rules give us the answer in one line.""")
    return d


# ------------------------------------------------------------------ Lesson 11.3
def lesson_11_3():
    d = Deck(COURSE, "Bernoulli and Binomial", "Week 11 · Lesson 11.3")
    secs = ["One try", "Several tries", "Is it Binomial?", "Mean and variance"]
    b = lambda n, k, p: math.comb(n, k) * p ** k * (1 - p) ** (n - k)  # noqa: E731

    d.title_slide("Bernoulli and Binomial", TOPIC, notes="""
[0:00–0:30] Right or wrong. Spam or not spam. Works or fails. Many questions in AI have only two answers. In this lesson, we start with one such try, and then we count the successes in many tries.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: one try, several tries, how to recognize a Binomial variable, and its mean and variance.""")

    d.frame("One try: the Bernoulli distribution", [
        ("block", "block", "X is 1 for a success and 0 for a failure", [
            ("eq", r"P(X = 1) = p \qquad P(X = 0) = 1 - p", "P(X = 1) = p, P(X = 0) = 1 − p"),
        ], 21),
        ("block", "block", "Theorem: mean and variance", [
            ("eq", r"E(X) = p \qquad \text{Var}(X) = p(1 - p)", "E(X) = p, Var(X) = p(1 − p)"),
            "**Why:** 1² = 1 and 0² = 0, so E(X²) = p too, and p − p² = p(1 − p).",
        ], 21),
        ("text", "“Success” is just the result you count. It can be a faulty chip.", 22),
    ], section=secs[0], notes="""
[0:45–2:10] One try, two results. We call one of them "success" and give it the number 1. The other one gets 0. This is a Bernoulli variable. The only thing you need to know is p, the probability of a success. And success doesn't have to be good. If you count faulty chips, then a faulty chip is a success.
The mean is 1 times p plus 0 times the rest, so p. For the variance, use the short formula. The squares of 1 and 0 are again 1 and 0. So the mean of the squares is p as well. p minus p squared is p times 1 minus p.""")

    d.frame("How uncertain is one try?", [
        ("cols", [
            ("table", ["p", "p(1 − p)"], [["0.5", "0.25"], ["0.8", "0.16"], ["0.99", "0.0099"]], [2.9, 2.9]),
            ("text", "The variance is largest for p = 0.5. There you know the least about the result.", 21),
        ], [
            ("plot", 3.5, dict(x=(-0.12, 1.1), y=(-0.05, 0.31), axes=False, curves=[(lambda x: x * (1 - x), 0, 1, MAROON)],
                               paths=[([(-0.03, 0), (1.05, 0)], MUTED, 1.5), ([(0, 0), (0, 0.29)], MUTED, 1.5)], dashes=[((0.5, 0), (0.5, 0.25))],
                               points=[(0.5, 0.25, "", "above"), (0.8, 0.16, "", "above")], labels=[(0.5, -0.026, "0.5", INK), (1, -0.026, "p = 1", INK), (0.5, 0.28, "0.25", MAROON), (0.9, 0.175, "0.16", MAROON)], aspect=1.5)),
        ]),
    ], section=secs[0], notes="""
[2:10–2:55] Look at the variance for different p. The curve is highest in the middle, at one half. That's a fair coin: you know nothing about the result. If p is 0.99, you're almost sure, and the variance is close to 0.""")

    d.frame("Four guesses, exactly two right", [
        ("text", "Each guess is right with p = 0.25. S is a success, F a failure. One list:", 21),
        ("eq", r"P(\text{SSFF}) = 0.25 \cdot 0.25 \cdot 0.75 \cdot 0.75 = 0.25^2 \cdot 0.75^2", "0.25² · 0.75²", 25),
        ("table", ["All lists with two S", "", ""], [["SSFF", "SFSF", "SFFS"], ["FSSF", "FSFS", "FFSS"]], [4, 4, 4]),
        ("eq", r"P(X = 2) = \binom{4}{2} \cdot 0.25^2 \cdot 0.75^2 = 6 \cdot 0.25^2 \cdot 0.75^2 \approx 0.211", "≈ 0.211", 25),
    ], section=secs[1], notes="""
[2:55–4:35] Now several tries. A student guesses 4 questions, and each guess is right with the probability one quarter. How likely are exactly 2 right answers?
Write S for success and F for failure. One way is S, S, F, F. The guesses are independent, so multiply: 0.25 squared times 0.75 squared.
But there are other ways: S, F, S, F, and so on. Each has the same factors in another order, so the same probability. How many ways are there? Choose 2 places for the S out of 4. That's 4 choose 2, so 6. Here they are. So multiply by 6: about 0.21.""")

    d.frame("Theorem: the Binomial formula", [
        ("block", "block", "k successes in n independent tries, each with the probability p", [
            ("eq", r"P(X = k) = \binom{n}{k} \cdot p^k \cdot (1 - p)^{n - k}", "P(X = k) = C(n, k) · pᵏ · (1 − p)ⁿ⁻ᵏ"),
        ], 21),
        ("bullets", [
            "**pᵏ**: all k successes happen.",
            "**(1 − p)ⁿ⁻ᵏ**: all other tries fail.",
            "**C(n, k)**, “n choose k”: the number of ways to place the successes.",
        ], 22),
        ("text", "X has a **Binomial distribution** with the parameters n and p.", 22),
    ], section=secs[1], notes="""
[4:35–5:40] That's already the general formula. You have n tries. You want k successes: p to the k. The other tries must fail: 1 minus p, to the n minus k. And there are n choose k ways to place the successes.
Don't learn it as a string of symbols. Read it as a sentence: number of ways, times successes, times failures. We say that X has a Binomial distribution.""")

    d.frame("Guessing five questions", [
        ("cols", [
            ("text", "n = 5, p = 0.25", 21),
            ("eq", r"P(X = 2) = 10 \cdot 0.25^2 \cdot 0.75^3 \approx 0.264", "≈ 0.264", 21),
            ("text", "**At most 1:** add two values.", 21),
            ("eq", r"0.75^5 + 5 \cdot 0.25 \cdot 0.75^4 \approx 0.633", "≈ 0.633", 23),
            ("text", "**At least 2:** use the opposite.", 21),
            ("eq", r"1 - 0.633 = 0.367", "0.367", 23),
        ], [
            ("plot", 4.1, bars([b(5, k, 0.25) for k in range(6)], tops=["0.237", "0.396", "0.264", "0.088", "0.015", "0.001"], hot=(2,), aspect=1.42)),
        ]),
    ], section=secs[1], notes="""
[5:40–7:10] A quiz has 5 questions with 4 options each, and you guess everything. Exactly 2 right: 5 choose 2 is 10. Times 0.25 squared, times 0.75 to the third. That's about 0.264, the dark bar.
At most 1 right: that means 0 or 1. Add the first two bars: 0.633.
At least 2 right: that would be four bars. Or use the opposite, "at most 1", and subtract from 1: 0.367. So you will probably not pass by guessing.""")

    d.frame("Is it really Binomial?", [
        ("table", ["Condition", "Situation that breaks it"], [
            ["The number of tries n is fixed", "roll until the first six"],
            ["Only two results per try", "a rating from 1 to 5"],
            ["The same p in every try", "2 drives taken from a box of 10"],
            ["The tries are independent", "rainy days in a week"],
        ], [5.8, 6.2]),
        ("text", "The number of sixes in 10 rolls passes all four tests. It **is** Binomial.", 22),
    ], section=secs[2], notes="""
[7:10–8:35] Before you use the formula, check four conditions. One: you know the number of tries before you start. If you roll until the first six, you don't. Two: each try has only two results. Three: p is always the same. If you take two drives out of a small box, the second probability is different. Four: the tries are independent. Rain today makes rain tomorrow more likely.
If one condition fails, the formula gives a wrong answer.""")

    d.frame("Theorem: mean and variance", [
        ("block", "block", "For a Binomial variable with n and p", [
            ("eq", r"E(X) = np \qquad \text{Var}(X) = np(1 - p) \qquad \sigma = \sqrt{np(1 - p)}", "np, np(1 − p), √(np(1 − p))"),
            "**Why:** X is a sum of n independent Bernoulli variables. Means and variances add up.",
        ], 21),
        ("block", "example", "100 chips, each faulty with p = 0.02", [
            ("eq", r"E(X) = 100 \cdot 0.02 = 2 \qquad \sigma = \sqrt{100 \cdot 0.02 \cdot 0.98} = \sqrt{1.96} = 1.4", "2 and 1.4"),
            "No faulty chip at all: 0.98¹⁰⁰ ≈ 0.133.",
        ], 21),
    ], section=secs[3], notes="""
[8:35–10:10] Now the mean and the variance. You could use the long formula with the sum. But there's a better way. X is the number of successes. So it's a sum: 1 for each success and 0 for each failure. That's n Bernoulli variables. Each has the mean p, so together n times p. Each has the variance p times 1 minus p, and because they're independent, the variances add up, too.
Take a box of 100 chips. Each is faulty with 2%. You expect 2 faulty chips, with a sigma of 1.4. And a perfect box, with no faulty chip at all, has a probability of about 13%.""")

    d.frame("A model that is right 90% of the time", [
        ("cols", [
            ("text", "Test it with 20 questions:", 21),
            ("bullets", [
                "Expected: 20 · 0.9 = **18** right answers.",
                "Standard deviation: √1.8 ≈ **1.34**.",
                "All 20 right: 0.9²⁰ ≈ **0.122**.",
                "At least 18 right: ≈ **0.677**.",
            ], 21),
            ("text", "A score of 17 in one test does not prove that the model is worse than 90%.", 21),
        ], [
            ("plot", 4.0, bars([b(20, k, 0.9) for k in range(11, 21)], names=[str(k) if k % 2 == 0 else "" for k in range(11, 21)], hot=(7, 8, 9), aspect=1.42, marks=[(7.5, "mean 18")])),
        ]),
    ], section=secs[3], notes="""
[10:10–11:40] A model is right 90% of the time. You test it with 20 questions. You expect 18 right answers, with a sigma of about 1.3.
How likely is a perfect score? Only about 12%. At least 18? That's the three dark bars: about 68%.
So in about a third of all tests, this good model gets 17 or less. Only by chance. One small test tells you less than you think. We'll come back to this when we talk about statistics.""")

    d.frame("AI connection: let the models vote", [
        ("text", "Three independent models, each right with 0.8. The majority needs at least 2 right votes:", 21),
        ("eq", r"\binom{3}{2} \cdot 0.8^2 \cdot 0.2 + 0.8^3 = 0.384 + 0.512 = 0.896", "0.896", 25),
        ("table", ["Each model is right", "1 model", "3 models", "5 models"], [["0.8", "0.800", "0.896", "0.942"], ["0.4", "0.400", "0.352", "0.317"]], [4.2, 2.6, 2.6, 2.6]),
        ("text", "Voting makes good models better and bad models **worse**. And real models often make the same mistakes, so they are not independent.", 21),
    ], notes="""
[11:40–13:20] Here's a clever use in AI. Ask three models the same question, and take the answer with the most votes. Each model is right with 0.8. The majority is right if 2 or 3 of them are right. That's a Binomial variable: 0.384 plus 0.512 is 0.896. The group is better than each member! With five models, it's 0.94.
But look at the second row. If each model is right only 40% of the time, voting makes it worse.
And there's a second problem. We assumed that the models are independent. In reality, they often learned from the same data, and make the same mistakes. Then voting helps much less.""")

    d.frame("The Binomial formula in Python", [
        ("cols", [
            ("bullets", [
                "Write the formula once, as a function.",
                "For “at least 18”, add three values.",
                "**range(18, 21)** gives 18, 19 and 20.",
            ], 22),
        ], [
            ("code", "from math import comb\n\ndef binom(k, n, p):\n    return comb(n, k) * p**k * (1-p)**(n-k)\n\nprint(round(binom(2, 5, 0.25), 3))\nq = sum(binom(k, 20, 0.9) for k in range(18, 21))\nprint(round(q, 3))", "0.264\n0.677"),
        ]),
    ], notes="""
[13:20–13:55] In Python, write the formula once as a function. Then every question is a sum of a few values. "At least 18" of 20 means 18, 19 and 20. On the lesson page, you'll also simulate 100,000 tests.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: a bus with more tickets than seats.",
        ], 20),
        ("bullets", [
            "Bernoulli: one try, 1 or 0, with the mean p.",
            "Binomial: number of ways, times successes, times failures.",
            "Mean np, variance np(1 − p). Check the four conditions first.",
        ], 20),
    ], notes="""
[13:55–14:30] Your turn. Do the check questions, run the tutorial, and help a bus company that sells more tickets than it has seats.
Remember the sentence: number of ways, times successes, times failures. In the last lesson of this topic, we meet the most famous curve of all: the bell.""")
    return d


# ------------------------------------------------------------------ Lesson 11.4
def lesson_11_4():
    d = Deck(COURSE, "The Normal and other distributions", "Week 11 · Lesson 11.4")
    secs = ["The bell curve", "z-scores", "More distributions", "Which one fits?"]

    d.title_slide("The Normal and other distributions", TOPIC, notes="""
[0:00–0:35] Heights of people, weights of packages, errors of a sensor. Draw a chart, and you often see the same shape: a bell. In this lesson, you'll learn to work with this curve. And you'll meet four more distributions that appear again and again in AI.""")

    d.outline(secs, notes="""
[0:35–0:50] Four parts: the bell curve, z-scores, more distributions, and how to choose the one that fits.""")

    d.frame("The Normal distribution", [
        ("cols", [
            ("eq", r"f(x) = \frac{1}{\sigma\sqrt{2\pi}} \cdot e^{-\frac{(x - \mu)^2}{2\sigma^2}}", "Normal density", 25),
            ("bullets", [
                "**μ** is the center. The curve is symmetric around it.",
                "**σ** is the width. A wide bell must be low, because the area is 1.",
                "Write X ~ N(μ, σ²). The second number is the **variance**.",
            ], 21),
        ], [
            ("plot", 3.9, dict(x=(-5.2, 6.6), y=(-0.06, 0.46), axes=False, curves=[(bell(), -5, 6.4, MAROON), (bell(0, 2), -5, 6.4, ORANGE_INK), (bell(3, 1), -5, 6.4, GOLD)],
                               paths=[([(-5, 0), (6.4, 0)], MUTED, 1.5)], labels=[(-1.9, 0.36, "μ = 0, σ = 1", MAROON), (-3.7, 0.13, "σ = 2", ORANGE_INK), (4.9, 0.36, "μ = 3, σ = 1", INK), (0, -0.03, "0", INK), (3, -0.03, "3", INK)], aspect=1.45)),
        ]),
    ], section=secs[0], notes="""
[0:50–2:30] This is the Normal distribution. The formula looks scary, but you don't have to learn it by heart. Read it from the inside. x minus mu, squared: the distance from the center. It's the same on both sides, so the curve is symmetric. The minus sign makes the curve fall when you go away from the center. And the fraction in front makes the area 1.
Mu moves the bell to the left or right. Sigma makes it wide or narrow. A wide bell must be low, because the area stays 1.
We write X, then a wavy line, N of mu and sigma squared. Careful: the second number is the variance.""")

    f = bell()
    d.frame("Theorem: the 68-95-99.7 rule", [
        ("cols", [
            ("table", ["Interval", "Probability"], [["μ ± σ", "about 0.68"], ["μ ± 2σ", "about 0.95"], ["μ ± 3σ", "about 0.997"]], [2.9, 2.9]),
            ("text", "These areas are the same for **every** Normal distribution.", 22),
        ], [
            ("plot", 3.9, dict(x=(-3.8, 3.8), y=(-0.06, 0.45), axes=False,
                               polys=[(region(f, -3, 3), GOLD_FILL), (region(f, -2, 2), ORANGE_FILL), (region(f, -1, 1), MAROON_FILL)], curves=[(f, -3.6, 3.6, MAROON)], paths=[([(-3.6, 0), (3.6, 0)], MUTED, 1.5)],
                               labels=[(0, 0.17, "68%", INK), (0, -0.03, "μ", MAROON)] + [(k, -0.03, ("−" if k < 0 else "+") + (str(abs(k)) if abs(k) > 1 else "") + "σ", INK) for k in (-3, -2, -1, 1, 2, 3)], aspect=1.45)),
        ]),
    ], section=secs[0], notes="""
[2:30–3:35] Three numbers to remember: 68, 95, 99.7. About 68% of all values are within one standard deviation of the mean. About 95% are within two. And almost all, 99.7%, are within three.
This works for every Normal distribution, for heights and for sensor errors. In a minute, you'll see why.""")

    d.frame("Test scores", [
        ("text", "The scores of a large test are Normal with μ = 70 and σ = 8.", 22),
        ("bullets", [
            "Between 62 and 78 (μ ± σ): about **68%** of the students.",
            "Between 54 and 86 (μ ± 2σ): about **95%**.",
            "**Above** 86: about 5% are outside. Half of them are above, so about **2.5%**.",
        ], 23),
        ("block", "alert", "Not everything is Normal", [
            "Incomes and waiting times are not symmetric. Look at a chart of your data first.",
        ], 21),
    ], section=secs[0], notes="""
[3:35–4:50] An example. Test scores with the mean 70 and sigma 8. One sigma down and up: 62 to 78. So about 68% of the students are there. Two sigmas: 54 to 86, about 95%.
How many have more than 86? 5% are outside of the interval, but on two sides. The curve is symmetric, so half of them are above: 2.5%.
One warning. Not everything is Normal. Incomes are not: many people earn little, and a few earn a lot. So look at a chart before you use the bell.""")

    d.frame("Theorem: z-scores", [
        ("block", "block", "Distance from the mean, in standard deviations", [
            ("eq", r"z = \frac{x - \mu}{\sigma}", "z = (x − μ)/σ"),
            "If X is Normal, then Z has the **standard Normal** distribution N(0, 1).",
        ], 21),
        ("block", "example", "Who did better?", [
            ("eq", r"z_{\text{Ana}} = \frac{82 - 70}{8} = 1.5 \qquad z_{\text{Ben}} = \frac{78 - 60}{10} = 1.8", "Ana 1.5, Ben 1.8"),
            "Ben has fewer points, but 78 is further above the mean of that test.",
        ], 21),
    ], section=secs[1], notes="""
[4:50–6:25] Ana has 82 points in one test. Ben has 78 points in another test. Who did better? You can't compare the points, because the tests are different. So ask: how many standard deviations above the mean?
That's the z-score. Subtract the mean, and divide by sigma. In Ana's test, the mean is 70 and sigma is 8. So Ana has z equal to 1.5. In Ben's test, the mean is 60 and sigma is 10. So Ben has 1.8. Compared to the group, Ben did better.
And here's the theorem. If you do this with all values, the new mean is 0 and the new variance is 1. You know why from the rules in Lesson 11.2. So every bell becomes the same bell. That's why the 68-95-99.7 rule works everywhere.""")

    d.frame("From a score to a probability", [
        ("text", "Φ(z) is the area to the left of z under N(0, 1). Tables and Python know it:", 21),
        ("table", ["z", "0", "0.5", "1", "1.5", "2", "2.5"], [["Φ(z)", "0.5", "0.6915", "0.8413", "0.9332", "0.9772", "0.9938"]], [1.8, 1.7, 1.7, 1.7, 1.7, 1.7, 1.7]),
        ("block", "example", "Test scores with μ = 70 and σ = 8", [
            ("eq", r"P(X \le 82) = \Phi(1.5) \approx 0.933 \qquad P(X > 82) \approx 0.067", "0.933 and 0.067"),
            ("eq", r"P(66 \le X \le 78) = \Phi(1) - \Phi(-0.5) = 0.8413 - 0.3085 \approx 0.533", "0.533"),
        ], 21),
        ("text", "For negative values use the symmetry: Φ(−z) = 1 − Φ(z).", 21),
    ], section=secs[1], notes="""
[6:25–8:05] What about values that are not exactly 1, 2 or 3 sigmas away? The bell has no antiderivative that you can write down. So people computed the areas once, for the standard bell, and put them in a table. This function is called phi. Phi of z is the area to the left of z.
At most 82 points: z is 1.5, and the table says 0.933. So more than 82 points: 0.067.
From 66 to 78: the z-scores are minus 0.5 and 1. Subtract the two areas. For the negative one, use the symmetry: 1 minus 0.6915. The result is about 0.53.
In practice, Python does this for you.""")

    d.frame("Uniform and Exponential", [
        ("cols", [
            ("block", "block", "Uniform from a to b", [
                "All values are equally likely.",
                ("eq", r"E(X) = \frac{a + b}{2}", "(a + b)/2"),
            ], 20),
            ("plot", 1.9, dict(x=(-1.5, 12), y=(-0.05, 0.15), axes=False, polys=[(box(0, 0, 10, 0.1), ORANGE_FILL)], paths=[([(-1, 0), (11.5, 0)], MUTED, 1.5), ([(0, 0), (0, 0.1), (10, 0.1), (10, 0)], MAROON, 3)], labels=[(0, -0.027, "0", INK), (10, -0.027, "10", INK), (5, 0.05, "waiting for a bus", INK)], aspect=2.7)),
        ], [
            ("block", "block", "Exponential with the rate λ", [
                "Time until the next event.",
                ("eq", r"P(X \le x) = 1 - e^{-\lambda x} \quad E(X) = \frac{1}{\lambda}", "1 − e^(−λx), mean 1/λ"),
            ], 20),
            ("plot", 1.9, dict(x=(-0.5, 5.2), y=(-0.33, 1.15), axes=False, polys=[(region(lambda x: math.exp(-x), 0, 5), ORANGE_FILL)], curves=[(lambda x: math.exp(-x), 0, 5, MAROON)], paths=[([(-0.2, 0), (5.1, 0)], MUTED, 1.5)], labels=[(0, -0.18, "0", INK), (5, -0.18, "5", INK), (2.9, 0.6, "short waits are common", INK)], aspect=2.7)),
        ]),
        ("text", "A server gets 3 requests per minute. More than 1 minute without one: e⁻³ ≈ **0.050**.", 21),
    ], section=secs[2], notes="""
[8:05–9:40] Four more distributions. The first one you know: the bus. All values between a and b are equally likely. That's the Uniform distribution, and its mean is in the middle.
The second one is the Exponential distribution. It describes the time until the next event, if events come at a steady rate lambda. Short waits are common, long waits are rare. The mean is 1 over lambda.
A server gets 3 requests per minute. So the mean waiting time is one third of a minute. How likely is a wait of more than one minute? e to the minus 3, about 5%.""")

    pois = [math.exp(-3) * 3 ** k / math.factorial(k) for k in range(9)]
    d.frame("Poisson: how many events in a fixed time?", [
        ("cols", [
            ("eq", r"P(X = k) = e^{-\lambda} \cdot \frac{\lambda^k}{k!}", "P(X = k) = e^(−λ) λ^k / k!", 25),
            ("text", "Mean and variance are both **λ**.", 21),
            ("text", "3 requests per minute, so λ = 3:", 21),
            ("eq", r"P(X = 0) = e^{-3} \approx 0.050", "≈ 0.050", 23),
            ("eq", r"P(X = 2) = e^{-3} \cdot \frac{3^2}{2!} \approx 0.224", "≈ 0.224", 23),
        ], [
            ("plot", 4.0, bars(pois, tops=[f"{v:.2f}" for v in pois], hot=(0, 2), aspect=1.42, marks=[(3.5, "mean 3")])),
        ]),
    ], section=secs[2], notes="""
[9:40–11:10] The same server, another question: how many requests come in one minute? That's a count, so it's discrete. If the requests come independently at a steady rate, this count has a Poisson distribution. Here, lambda is the expected number. And a special fact: the variance is also lambda.
With 3 requests per minute, no request has the probability e to the minus 3, about 5%. Did you notice? That's the same number as before. "No request in a minute" and "wait more than a minute" are the same event.
Exactly 2 requests: e to the minus 3, times 3 squared, over 2 factorial. About 22%.""")

    d.frame("Categorical: one of several labels", [
        ("cols", [
            ("bullets", [
                "One of K labels, with probabilities that add up to 1.",
                "With two labels it is a Bernoulli variable.",
                "An image classifier (Lesson 10.2) and the next word of a chatbot (Lesson 11.1) are categorical.",
                "Labels are not numbers, so there is no mean.",
            ], 21),
        ], [
            ("plot", 3.7, bars([0.62, 0.25, 0.08, 0.05], names=["cat", "dog", "rabbit", "other"], tops=["0.62", "0.25", "0.08", "0.05"], aspect=1.5)),
        ]),
    ], section=secs[2], notes="""
[11:10–11:55] The last one is simple. A categorical variable takes one of several labels, and each label has a probability. You've seen it twice: the image classifier with cat, dog and rabbit, and the next word of a chatbot. With only two labels, it's a Bernoulli variable. Note that labels are not numbers. The mean of cat and dog makes no sense.""")

    d.frame("Which one fits?", [
        ("table", ["Question", "Distribution", "Where in AI"], [
            ["One try: yes or no?", "Bernoulli", "spam or not"],
            ["One of several labels?", "Categorical", "image classes, next word"],
            ["How many successes in n tries?", "Binomial", "right answers in a test"],
            ["How many events in a fixed time?", "Poisson", "chatbot requests per minute"],
            ["How long until the next event?", "Exponential", "time between two requests"],
            ["Any value in a range, equally likely?", "Uniform", "random draws"],
            ["A measured value around a mean?", "Normal", "sensor noise"],
        ], [5, 2.7, 4.4]),
    ], section=secs[3], notes="""
[11:55–13:10] Here are all seven. When you have a new problem, don't start with a formula. Start with the question on the left.
Do you count, or do you measure? If you count: is the number of tries fixed? Then it's Binomial. Do you count events in a fixed time? Then it's Poisson. If you measure a waiting time, think of Exponential. If you measure something that varies around a mean, think of Normal, and check with a chart.""")

    d.frame("AI connection: find what is unusual", [
        ("text", "The temperature of a healthy server is Normal with μ = 60 °C and σ = 2 °C. Warn if |z| > 3.", 21),
        ("eq", r"\text{Reading 67 °C: } \; z = \frac{67 - 60}{2} = 3.5 \quad \Rightarrow \quad \text{warning}", "z = 3.5, warning", 25),
        ("bullets", [
            "But a healthy server also passes 3σ sometimes, with 1 − 0.9973 = 0.0027.",
            "1,000 readings a day: np = 1000 · 0.0027 = **2.7 false alarms** every day.",
            "A stricter rule gives fewer false alarms, but misses more real problems.",
        ], 22),
    ], notes="""
[13:10–14:35] One application puts the whole week together. A program watches the temperature of a server. Normally, it's 60 degrees, with a sigma of 2. The program warns you if the z-score is above 3 or below minus 3. 67 degrees: z is 3.5. Warning!
But how many false alarms will you get? A healthy server is outside of three sigmas with the probability 0.0027. That sounds tiny. But with 1,000 readings a day, it's a Binomial variable with the mean n times p: 2.7 false alarms, every single day.
You can use a stricter rule. Then you get fewer false alarms, but you miss more real problems. There's always a price.""")

    d.frame("The bell in Python", [
        ("cols", [
            ("bullets", [
                "**NormalDist** is built into Python.",
                "**cdf** gives the area to the left.",
                "**inv_cdf** goes back from an area to a value: 90% of the scores are below 80.25.",
            ], 22),
        ], [
            ("code", "from statistics import NormalDist\n\nX = NormalDist(mu=70, sigma=8)\nprint(round(X.cdf(82), 3))\np = X.cdf(78) - X.cdf(66)\nprint(round(p, 3))\nprint(round(X.inv_cdf(0.9), 2))", "0.933\n0.533\n80.25"),
        ]),
    ], notes="""
[14:35–15:10] In Python, you don't need a table. NormalDist knows all the areas. cdf gives the area to the left of a value. And inv_cdf goes the other way: which score is higher than 90% of all scores? 80.25.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: a delivery time that you can promise.",
        ], 20),
        ("bullets", [
            "Normal: 68%, 95% and 99.7% within one, two and three σ.",
            "z = (x − μ)/σ puts every value on the same scale.",
            "Start with the question, then choose the distribution.",
        ], 20),
    ], notes="""
[15:10–15:50] Your turn. Do the check questions, run the tutorial, and find a delivery time that a shop can promise.
Remember 68, 95 and 99.7. Use z-scores to compare. And start with the question, not with the formula.
That's Week 11, and the end of our topic on probability. Take the practice quiz. Next week we turn it around: we have data, and we want to learn about the distribution behind it. That's statistics. See you then!""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]  # for example 11-2, to rebuild one deck
    for key, build, name in [("11-1", lesson_11_1, "week11-lesson11-1-random-variables.pptx"),
                             ("11-2", lesson_11_2, "week11-lesson11-2-expected-value-and-variance.pptx"),
                             ("11-3", lesson_11_3, "week11-lesson11-3-bernoulli-and-binomial.pptx"),
                             ("11-4", lesson_11_4, "week11-lesson11-4-normal-and-other-distributions.pptx")]:
        if only and key not in only:
            continue
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
