"""Build the three Week 3 lesson decks (Topic 2, part 2: algebra and functions).

    python tools/slides/build_week03.py

Writes weeks/week-03/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 11-13 minutes.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from beamer_theme import MAROON, ORANGE_INK, Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-03" / "slides"
TOPIC = "Week 3 · Discrete and Algebraic Foundations"


# ------------------------------------------------------------------ Lesson 3.1
def lesson_3_1():
    d = Deck(COURSE, "Equations and inequalities", "Week 3 · Lesson 3.1")
    secs = ["Linear equations", "Linear inequalities", "Quadratic equations", "Quadratic inequalities"]

    d.title_slide("Equations and Inequalities", TOPIC, notes="""
[0:00–0:30] Welcome to Week 3. We're finishing Topic 2 with algebra, the language that AI formulas are written in.
In this lesson we solve equations and inequalities, both linear and quadratic. By the end you should be able to solve them by hand and show the answer on a number line.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: linear equations, linear inequalities, quadratic equations, and quadratic inequalities. Each one uses the ideas of the part before it.""")

    d.frame("Linear equations", [
        ("bullets", [
            "To **solve** an equation is to find every value of x that makes it true.",
            "Do the same thing to both sides, and the solutions stay the same.",
        ], 21),
        ("block", "example", "Worked example: 5x − 4 = 2x + 11", [
            "Subtract 2x from both sides:   3x − 4 = 11",
            "Add 4 to both sides:   3x = 15",
            "Divide both sides by 3:   **x = 5**",
            "Check:   5(5) − 4 = 21   and   2(5) + 11 = 21  ✓",
        ], 20),
    ], section=secs[0], notes="""
[0:45–2:15] Last week we said that x plus 3 equals 7 is not a proposition, because its truth depends on x. To solve an equation is to find every value of x that makes it true.
Think of a balance scale. If you do the same thing to both sides, it stays level.
Let's solve 5x minus 4 equals 2x plus 11. The variable is on both sides, so first subtract 2x from both sides: 3x minus 4 equals 11. Add 4: 3x equals 15. Divide by 3: x equals 5.
Always check in the original equation. On the left, 5 times 5 minus 4 is 21. On the right, 2 times 5 plus 11 is 21. They agree.""")

    d.frame("One solution, none, or all", [
        ("table", ["Equation", "What is left", "Solutions"], [
            ["5x − 4 = 2x + 11", "x = 5", "exactly one"],
            ["2x + 1 = 2x + 5", "1 = 5, which is false", "none"],
            ["2(x + 1) = 2x + 2", "2 = 2, always true", "every real number"],
        ], [4.2, 4.4, 3.5]),
        ("text", "If the variable disappears, look at what is left: is it true or false?", 20),
    ], section=secs[0], notes="""
[2:15–3:00] Sometimes the variable disappears while you're solving. Don't panic. Look at what is left.
In 2x plus 1 equals 2x plus 5, subtracting 2x leaves 1 equals 5. That's false for every x, so there is no solution.
In 2 times x plus 1 equals 2x plus 2, you get 2 equals 2. That's always true, so every real number is a solution.""")

    d.frame("Linear inequalities", [
        ("block", "alert", "The extra rule", [
            "Multiply or divide by a **negative** number → **flip** the inequality sign.   2 < 5, but −2 > −5.",
        ], 20),
        ("block", "example", "Worked example: 7 − 2x ≤ 1", [
            "Subtract 7 from both sides:   −2x ≤ −6",
            "Divide both sides by −2 and flip:   **x ≥ 3**",
        ], 20),
        ("numline", -1, 8, [(3, None)], [(3, True)]),
    ], section=secs[1], notes="""
[3:00–4:30] An inequality compares two expressions with less than, less than or equal, greater than, or greater than or equal. You solve it like an equation, with one extra rule.
When you multiply or divide both sides by a negative number, flip the sign. Here's why: 2 is less than 5. Multiply both by negative 1. Now negative 2 is greater than negative 5. The order reversed.
Let's solve 7 minus 2x is at most 1. Subtract 7: negative 2x is at most negative 6. Divide by negative 2, and flip: x is at least 3.
On the number line, we shade everything from 3 to the right. The filled dot means 3 is included.""")

    d.frame("Interval notation", [
        ("table", ["Inequality", "Interval", "In words"], [
            ["a < x < b", "(a, b)", "between a and b, endpoints left out"],
            ["a ≤ x ≤ b", "[a, b]", "between a and b, endpoints included"],
            ["x ≥ a", "[a, ∞)", "a and everything greater"],
            ["x < b", "(−∞, b)", "everything less than b"],
        ], [3.0, 2.6, 6.5]),
        ("text", "Example: −1 ≤ 2x + 3 < 9.  Subtract 3, then divide by 2, in all three parts:  −2 ≤ x < 3, or [−2, 3).", 19),
        ("numline", -4, 5, [(-2, 3)], [(-2, True), (3, False)]),
    ], section=secs[1], notes="""
[4:30–6:00] Interval notation is a short way to write a range of numbers. A square bracket includes the endpoint. A parenthesis leaves it out. Infinity always gets a parenthesis, because you never reach it.
Now a compound inequality: negative 1 is at most 2x plus 3, which is less than 9. Do each step to all three parts. Subtract 3: negative 4 is at most 2x, less than 6. Divide by 2: negative 2 is at most x, less than 3.
So the interval has a square bracket at negative 2 and a parenthesis at 3. On the number line, that's a filled dot and an open dot.""")

    d.frame("Quadratic equations by factoring", [
        ("eq", r"ax^2 + bx + c = 0, \qquad a \neq 0", "ax² + bx + c = 0, a ≠ 0", 28),
        ("bullets", ["If a product is zero, at least one of its factors is zero."], 21),
        ("block", "example", "Worked example: x² − 5x + 6 = 0", [
            "Find two numbers that multiply to 6 and add to −5:  −2 and −3.",
            ("eq", r"(x - 2)(x - 3) = 0", "(x − 2)(x − 3) = 0"),
            "So **x = 2** or **x = 3**.",
        ], 20),
    ], section=secs[2], notes="""
[6:00–7:15] A quadratic equation has an x squared term. Its standard form is a x squared plus b x plus c equals 0, where a is not 0.
When it factors nicely, use this fact: if a product is zero, at least one of the factors is zero.
Take x squared minus 5x plus 6 equals 0. We need two numbers that multiply to 6 and add to negative 5. That's negative 2 and negative 3. So it factors as x minus 2 times x minus 3.
Either x minus 2 is zero, so x is 2, or x minus 3 is zero, so x is 3. Two solutions, also called roots.""")

    d.frame("The quadratic formula", [
        ("cols", [
            ("eq", r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}", "x = (−b ± √(b² − 4ac)) / 2a", 28),
            ("text", "Discriminant: D = b² − 4ac", 20),
            ("table", ["D", "Real solutions"], [["D > 0", "two"], ["D = 0", "one"], ["D < 0", "none"]], [2.4, 3.4]),
        ], [
            ("block", "example", "2x² − 4x − 1 = 0", [
                "a = 2, b = −4, c = −1",
                "D = 16 + 8 = 24, so two solutions",
                ("eq", r"x = \frac{4 \pm \sqrt{24}}{4}", "x = (4 ± √24) / 4"),
                "**x ≈ 2.22** or **x ≈ −0.22**",
            ], 20),
        ]),
    ], section=secs[2], notes="""
[7:15–9:00] Not every quadratic factors nicely. The quadratic formula always works. x equals negative b, plus or minus the square root of b squared minus 4 a c, all over 2a.
The part under the root is the discriminant, D. It tells you how many real solutions to expect. Positive: two. Zero: one. Negative: none, because there's no real square root of a negative number.
Example: 2x squared minus 4x minus 1 equals 0. So a is 2, b is negative 4, c is negative 1. Careful with the signs: b squared is 16, and minus 4 times 2 times negative 1 is plus 8. D is 24, so there are two solutions.
x is 4 plus or minus root 24, over 4. That's about 2.22, or about negative 0.22.""")

    d.frame("Quadratic inequalities", [
        ("cols", [
            ("text", "Solve x² − 5x + 6 < 0.", 21),
            ("bullets", ["Roots 2 and 3 cut the line into three parts.", "Test one point in each part:"], 19),
            ("table", ["Part", "Test", "Value", "< 0?"], [
                ["x < 2", "0", "6", "No"], ["2 < x < 3", "2.5", "−0.25", "**Yes**"], ["x > 3", "4", "2", "No"],
            ], [1.8, 1.1, 1.5, 1.4]),
            ("text", "Solution: **(2, 3)**", 21),
        ], [
            ("plot", 4.0, dict(x=(-1, 6), y=(-1.5, 7), curves=[(lambda x: x * x - 5 * x + 6, -1, 6, MAROON),
                                                              (lambda x: x * x - 5 * x + 6, 2, 3, ORANGE_INK)],
                               points=[(2, 0, "", "left"), (3, 0, "", "right")], aspect=1.35)),
        ]),
    ], section=secs[3], notes="""
[9:00–10:30] For a quadratic inequality, start with the equation. We just found that x squared minus 5x plus 6 has roots 2 and 3.
The roots cut the number line into three parts, and the expression can only change sign at a root. So we test one point in each part.
At 0 the value is 6, not less than 0. At 2.5 it's negative 0.25. Yes. At 4 it's 2. No.
So the solution is the interval from 2 to 3, without the endpoints. On the graph, that's exactly where the curve dips below the x-axis.
If the question were greater than 0 instead, the solution would be the two outer parts, joined with a union, just like the unions from last week.""")

    d.frame("AI connection: decision rules", [
        ("text", "A simple spam filter scores a message with n suspicious words, and flags it when the score is positive:", 20),
        ("eq", r"s = 0.5n - 2", "s = 0.5n − 2", 30),
        ("bullets", [
            "**Equation** 0.5n − 2 = 0 → n = 4, the boundary between the two decisions.",
            "**Inequality** 0.5n − 2 > 0 → n > 4, so 5 or more suspicious words are flagged.",
        ], 21),
        ("text", "The numbers are made up, but many AI systems do compare a score with a limit.", 18),
    ], notes="""
[10:30–11:30] Where does this appear in AI? Many systems compute a score and act when it passes a limit.
Suppose a simple spam filter gives a message with n suspicious words the score 0.5 n minus 2, and flags it when the score is positive.
Setting the score to zero gives n equals 4. That's the boundary, where the system changes its mind. Solving the inequality gives n greater than 4, so 5 or more suspicious words get flagged.
I made up these numbers, but the idea is real: the equation finds the boundary, and the inequality tells you which side is which.""")

    d.frame("Solving quadratics in Python", [
        ("code", "import math\n\ndef solve_quadratic(a, b, c):\n    D = b**2 - 4*a*c\n    if D < 0:\n        return []\n    if D == 0:\n        return [-b / (2*a)]\n    root = math.sqrt(D)\n    return [(-b - root) / (2*a), (-b + root) / (2*a)]\n\nprint(solve_quadratic(1, -5, 6))", "[2.0, 3.0]"),
    ], notes="""
[11:30–12:15] On the lesson page, you'll run this in Python. The function computes the discriminant D, and then follows the three cases from our table: no solutions, one solution, or two.
For x squared minus 5x plus 6, it returns 2 and 3, the same roots we found by factoring.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: how many messages fit in 200 milliseconds?",
        ], 20),
        ("bullets", [
            "Same step on both sides; flip the sign when you multiply or divide by a negative.",
            "Quadratics: factor, or use the formula. The discriminant counts the solutions.",
            "Quadratic inequalities: find the roots, then test each part.",
            "Next: **Lesson 3.2**, exponents, logarithms and summation.",
        ], 20),
    ], notes="""
[12:15–13:00] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and finish the Your turn exercise, where you find the largest batch of messages that fits in 200 milliseconds.
To sum up: do the same step on both sides, and flip the sign when you multiply or divide by a negative. For quadratics, factor or use the formula. For quadratic inequalities, find the roots and test each part.
Next, Lesson 3.2: exponents, logarithms and summation.""")
    return d


# ------------------------------------------------------------------ Lesson 3.2
def lesson_3_2():
    d = Deck(COURSE, "Exponents, logarithms and summation", "Week 3 · Lesson 3.2")
    secs = ["Exponents", "Logarithms", "Solving with logarithms", "Summation notation"]

    d.title_slide("Exponents, Logarithms and Summation", TOPIC, notes="""
[0:00–0:30] Welcome to Lesson 3.2. Three tools today: exponents, logarithms, and summation notation.
You'll see all three in almost every AI formula. By the end you should be able to simplify powers, use logarithms, and read a sum written with the Greek letter sigma.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: exponents, logarithms, solving equations with logarithms, and summation notation.""")

    d.frame("Laws of exponents", [
        ("cols", [
            ("table", ["Law", "Example"], [
                ["aᵐ · aⁿ = aᵐ⁺ⁿ", "2³ · 2⁴ = 2⁷ = 128"],
                ["aᵐ / aⁿ = aᵐ⁻ⁿ", "5⁶ / 5⁴ = 5² = 25"],
                ["(aᵐ)ⁿ = aᵐⁿ", "(3²)² = 3⁴ = 81"],
                ["(ab)ⁿ = aⁿbⁿ", "(2x)³ = 8x³"],
                ["a⁰ = 1  (a ≠ 0)", "7⁰ = 1"],
            ], [2.8, 3.05]),
        ], [
            ("eq", r"a^{-n} = \frac{1}{a^n} \qquad 2^{-3} = \frac{1}{8}", "a⁻ⁿ = 1/aⁿ   2⁻³ = 1/8", 26),
            ("eq", r"a^{1/n} = \sqrt[n]{a} \qquad 8^{1/3} = 2", "a^(1/n) = ⁿ√a   8^(1/3) = 2", 26),
            ("block", "alert", "Watch out", ["A negative exponent makes a **fraction**, not a negative number."], 19),
        ]),
    ], section=secs[0], notes="""
[0:45–2:45] a to the n means a multiplied by itself n times. a is the base and n is the exponent. When the base is the same, a few laws save a lot of work.
Multiply powers: add the exponents. 2 cubed times 2 to the 4 is 2 to the 7. Divide: subtract the exponents. A power of a power: multiply them. A power of a product: give the exponent to each factor. And anything except 0 to the power 0 is 1.
Two more on the right. A negative exponent means one over the power: 2 to the negative 3 is 1 over 8. It is not a negative number.
And a fractional exponent is a root: 8 to the one third is the cube root of 8, which is 2.""")

    d.frame("Exponents: worked examples", [
        ("eq", r"\frac{2^3 \cdot 2^5}{2^6} = 2^{3+5-6} = 2^2 = 4", "(2³ · 2⁵) / 2⁶ = 2² = 4", 30),
        ("eq", r"8^{2/3} = \left(8^{1/3}\right)^2 = 2^2 = 4", "8^(2/3) = (8^(1/3))² = 2² = 4", 30),
        ("block", "block", "A special base", [
            "e ≈ 2.718. The power eˣ appears so often in AI and statistics that Python gives it a function: `exp`.",
        ], 20),
    ], section=secs[0], notes="""
[2:45–3:45] Let's use the laws. 2 cubed times 2 to the 5, over 2 to the 6. Add 3 and 5, subtract 6: that's 2 squared, 4. No big multiplication needed.
8 to the two thirds: take the cube root first, which is 2, then square it: 4.
One base has its own letter: e, about 2.718. You'll see e to the x again and again, in probability and in AI models. Python even gives it its own function, exp.""")

    d.frame("What is a logarithm?", [
        ("text", "A logarithm answers: **what exponent do I need?**", 22),
        ("block", "block", "Definition (b > 0, b ≠ 1, x > 0)", [
            ("eq", r"\log_b x = y \iff b^y = x", "log_b x = y ⇔ bʸ = x"),
        ]),
        ("table", ["Logarithm", "Because", "Name"], [
            ["log₂ 32 = 5", "2⁵ = 32", "base-2 logarithm"],
            ["log₁₀ 1000 = 3", "10³ = 1000", "common logarithm"],
            ["ln e⁴ = 4", "base e, exponent 4", "natural logarithm"],
        ], [3.8, 4.0, 4.3]),
    ], section=secs[1], notes="""
[3:45–5:15] A logarithm answers one question: what exponent do I need? To get 32 from the base 2, I need the exponent 5. So log base 2 of 32 is 5.
Formally, log base b of x equals y means exactly the same thing as b to the y equals x. They're two ways to write one fact.
The number inside the logarithm must be positive. There's no real logarithm of 0 or of a negative number.
Base 10 is called the common logarithm. Base e is the natural logarithm, written l n. That's the one AI uses most.""")

    d.frame("Laws of logarithms", [
        ("eq", r"\log_b(xy) = \log_b x + \log_b y", "log_b(xy) = log_b x + log_b y", 26),
        ("eq", r"\log_b \frac{x}{y} = \log_b x - \log_b y", "log_b(x/y) = log_b x − log_b y", 26),
        ("eq", r"\log_b x^r = r \log_b x \qquad \log_b x = \frac{\ln x}{\ln b}", "log_b xʳ = r log_b x   log_b x = ln x / ln b", 26),
        ("block", "alert", "Watch out: log(x + y) is not log x + log y", [
            "log₂(4 + 4) = log₂ 8 = 3,   but   log₂ 4 + log₂ 4 = 2 + 2 = 4.",
        ], 20),
    ], section=secs[1], notes="""
[5:15–6:45] Each exponent law has a matching logarithm law. The log of a product is the sum of the logs. The log of a quotient is the difference of the logs. And an exponent inside comes out to the front.
The first one is the big idea: a logarithm turns multiplication into addition.
The last formula changes the base: divide two natural logarithms. That's how you get any base on a calculator.
One common mistake: the log of a sum is not the sum of the logs. Log base 2 of 4 plus 4 is log base 2 of 8, which is 3. But log 4 plus log 4 is 2 plus 2, which is 4. Not the same.""")

    d.frame("Solving with logarithms", [
        ("cols", [
            ("block", "example", "x in the exponent: 3ˣ = 20", [
                "Take ln of both sides:",
                ("eq", r"x \ln 3 = \ln 20", "x ln 3 = ln 20"),
                ("eq", r"x = \frac{\ln 20}{\ln 3} \approx 2.73", "x = ln 20 / ln 3 ≈ 2.73"),
            ], 20),
        ], [
            ("block", "example", "x in a logarithm: log₂(x − 1) = 4", [
                "Rewrite it as a power:",
                ("eq", r"x - 1 = 2^4 = 16", "x − 1 = 2⁴ = 16"),
                "**x = 17**.  Check: 17 − 1 = 16 is positive ✓",
            ], 20),
        ]),
    ], section=secs[2], notes="""
[6:45–8:00] Logarithms solve equations where x is in the exponent. 3 to the x equals 20. Take the natural log of both sides. By the power law, x comes down to the front: x times ln 3 equals ln 20. Divide, and x is about 2.73. That makes sense: 3 squared is 9 and 3 cubed is 27, so x should be between 2 and 3.
If x is inside a logarithm, go the other way and rewrite it as a power. Log base 2 of x minus 1 equals 4 means x minus 1 equals 2 to the 4, which is 16. So x is 17.
Then check that the inside is positive. 16 is, so we're done.""")

    d.frame("Summation notation", [
        ("eq", r"\sum_{i=1}^{n} x_i = x_1 + x_2 + x_3 + \cdots + x_n", "Σ (i = 1 to n) xᵢ = x₁ + x₂ + … + xₙ", 30),
        ("bullets", ["Start the index i at the bottom number, stop at the top number, add every term."], 20),
        ("table", ["Term", "Index", "Expanded", "Value"], [
            ["i²", "i = 1 to 4", "1 + 4 + 9 + 16", "30"],
            ["2ᵏ", "k = 0 to 3", "1 + 2 + 4 + 8", "15"],
            ["3", "i = 1 to 5", "3 + 3 + 3 + 3 + 3", "15"],
        ], [1.8, 3.0, 4.9, 2.4]),
    ], section=secs[3], notes="""
[8:00–9:30] AI adds up long lists of numbers, so we need a short way to write a sum. This is the Greek capital letter sigma.
Read it as: the sum of x sub i, from i equals 1 to n. The number at the bottom is where the index starts. The number on top is where it stops. What's on the right is the term we add each time.
Let's expand three sums. i squared, for i from 1 to 4: 1 plus 4 plus 9 plus 16, which is 30.
2 to the k, for k from 0 to 3: 1 plus 2 plus 4 plus 8, 15. Notice that this one starts at 0.
And the constant 3, for i from 1 to 5: five 3s, 15.""")

    d.frame("Rules for sums, and the mean", [
        ("eq", r"\sum c\,x_i = c \sum x_i \qquad \sum (x_i + y_i) = \sum x_i + \sum y_i \qquad \sum_{i=1}^{n} c = nc", "Σ c xᵢ = c Σ xᵢ   Σ (xᵢ + yᵢ) = Σ xᵢ + Σ yᵢ   Σ c = nc", 24),
        ("block", "example", "The mean of x = (4, 7, 1, 8)", [
            ("eq", r"\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i = \frac{20}{4} = 5", "x̄ = (1/n) Σ xᵢ = 20/4 = 5"),
        ], 20),
        ("text", "Order matters:  Σ xᵢ² = 16 + 49 + 1 + 64 = **130**,   but   (Σ xᵢ)² = 20² = **400**.", 20),
    ], section=secs[3], notes="""
[9:30–10:45] Three rules. A constant factor can move outside the sum. A sum of two lists can be split into two sums. And adding a constant c, n times, gives n times c.
The sum you already know best is the mean: add all the numbers and divide by how many there are. For 4, 7, 1, 8, the sum is 20, and 20 over 4 is 5. We write the mean as x bar.
Watch the order. The sum of the squares means square first, then add: 130. The square of the sum means add first, then square: 400. The parentheses tell you which one.""")

    d.frame("AI connection: sums everywhere", [
        ("bullets", [
            "A language model scores a sentence by **multiplying** many numbers between 0 and 1.",
            "0.1 multiplied 400 times is 10⁻⁴⁰⁰, too small to store: the computer gives 0.",
            "With logarithms it is a **sum**: 400 · log₁₀ 0.1 = −400. Easy to store and compare.",
        ], 20),
        ("text", "Average squared error of a model (true yᵢ, predicted ŷᵢ):", 20),
        ("eq", r"\frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2", "(1/n) Σ (yᵢ − ŷᵢ)²", 28),
    ], notes="""
[10:45–12:00] Two places where AI uses all of this. First, a language model scores a sentence by multiplying many numbers between 0 and 1, one for each word. Multiply 0.1 by itself 400 times and you get 10 to the negative 400. A computer can't store a number that small, so it becomes 0.
Take logarithms, and the product turns into a sum: 400 times negative 1, negative 400. No problem at all.
Second, to measure how wrong a model is, we often average its squared errors. Read the formula: for each example, subtract the prediction from the true value, square it, add them all up, and divide by n. You can read this now, and you'll compute it in the Python tutorial.""")

    d.frame("Powers, logs and sums in Python", [
        ("cols", [
            ("bullets", [
                "`**` is a power: `2**5`.",
                "`math.log` is **ln**, not base 10.",
                "`math.log2` and `math.log10` for the other bases.",
                "`range(1, 5)` stops **before** 5.",
            ], 20),
        ], [
            ("code", "import math\n\nprint(2**5)\nprint(math.log2(32))\nprint(math.log(20) / math.log(3))\nprint(sum(i**2 for i in range(1, 5)))", "32\n5.0\n2.7268330278608417\n30"),
        ]),
    ], notes="""
[12:00–12:45] In Python, two stars make a power. The function math dot log is the natural logarithm, not base 10, and that surprises many people. For the other bases there are log2 and log10.
The last line is our sum of i squared from 1 to 4. The range goes to 5, because Python stops before the last number. The result is 30, as expected.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: the mean squared error of four predictions.",
        ], 20),
        ("bullets", [
            "Multiply powers → add exponents. A negative exponent makes a fraction.",
            "log₂ 8 = 3 means 2³ = 8. Logs turn products into sums.",
            "Σ: start at the bottom, stop at the top, add every term.",
            "Next: **Lesson 3.3**, functions and their graphs.",
        ], 20),
    ], notes="""
[12:45–13:30] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and compute a mean squared error in the Your turn exercise.
To sum up: when you multiply powers, add the exponents. A logarithm finds the exponent, and it turns products into sums. And sigma means start at the bottom, stop at the top, and add every term.
Next, Lesson 3.3: functions and their graphs.""")
    return d


# ------------------------------------------------------------------ Lesson 3.3
def lesson_3_3():
    d = Deck(COURSE, "Functions and their graphs", "Week 3 · Lesson 3.3")
    secs = ["What is a function?", "Domain and range", "Linear and quadratic", "Exponential and logarithmic"]
    square = lambda x: x * x - 4 * x + 3  # noqa: E731
    log2 = lambda x: math.log2(x)  # noqa: E731

    d.title_slide("Functions and Their Graphs", TOPIC, notes="""
[0:00–0:30] Welcome to Lesson 3.3, the last lesson of Topic 2. Functions connect everything: they take the expressions from the last two lessons and turn inputs into outputs.
By the end you should be able to find a domain and range, and recognize four families of graphs.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: what a function is, domain and range, linear and quadratic functions, and exponential and logarithmic functions.""")

    d.frame("What is a function?", [
        ("text", "A **function** is a rule that gives **exactly one output** for each input.", 22),
        ("flow", [("Input", "3", "x"), ("Rule", "f(x) = 2x + 1", "2(3) + 1"), ("Output", "7", "f(3)")]),
        ("block", "example", "Evaluate f(x) = x² − 3x at x = −2", [
            "f(−2) = (−2)² − 3(−2) = 4 + 6 = **10**.   Put negative inputs in parentheses.",
        ], 20),
    ], section=secs[0], notes="""
[0:45–2:00] A function is a rule that gives exactly one output for each input. Think of a machine. Put in 3, the rule says double it and add 1, and out comes 7. Put in 3 again and you get 7 again, every time.
We write f of x for the output when the input is x. To evaluate, replace every x with the input.
For example, f of x is x squared minus 3x. At negative 2: negative 2 squared is 4, and minus 3 times negative 2 is plus 6. So f of negative 2 is 10. Put negative inputs in parentheses, and the signs will come out right.""")

    d.frame("The vertical line test", [
        ("cols", [
            ("plot", 3.3, dict(x=(-3, 3), y=(-1, 5), curves=[(lambda x: x * x, -3, 3, MAROON)],
                               points=[(1.5, 2.25, "one point", "right")], dashes=[((1.5, -1), (1.5, 5))])),
            ("text", "**A function**: every vertical line meets the graph at most once.", 19),
        ], [
            ("plot", 3.3, dict(x=(-1, 5), y=(-3, 3), curves=[(lambda x: math.sqrt(x), 0, 5, MAROON), (lambda x: -math.sqrt(x), 0, 5, MAROON)],
                               points=[(2.25, 1.5, "", "right"), (2.25, -1.5, "", "right")], dashes=[((2.25, -3), (2.25, 3))],
                               labels=[(3.4, -0.85, "two points", ORANGE_INK)])),
            ("text", "**Not a function**: one input has two outputs.", 19),
        ]),
    ], section=secs[0], notes="""
[2:00–3:00] On a graph, one output per input becomes the vertical line test. Imagine sliding a vertical line across the graph.
On the left, the line always meets the curve at one point at most. Each x has one y, so this is a function.
On the right, the line meets the curve at two points. The same x has two different y values, so this is not a function of x.
Two different inputs may share an output. That's fine. What's not allowed is one input with two outputs.""")

    d.frame("Domain and range", [
        ("bullets", [
            "**Domain**: the set of all allowed inputs. **Range**: the set of all outputs it gives.",
            "f(x) = 2x + 1 on the domain {0, 1, 2, 3} has the range {1, 3, 5, 7}.",
        ], 20),
        ("table", ["Watch for", "Rule", "Example", "Domain"], [
            ["a denominator", "cannot be 0", "1 / (x − 2)", "x ≠ 2"],
            ["a square root", "inside ≥ 0", "√(x − 3)", "[3, ∞)"],
            ["a logarithm", "inside > 0", "ln(x + 1)", "(−1, ∞)"],
        ], [3.2, 3.0, 3.1, 2.8]),
        ("text", "Range: which outputs are possible? x² is never negative, so x² + 3 has the range [3, ∞).", 20),
    ], section=secs[1], notes="""
[3:00–4:45] Two sets come with every function. The domain is the set of allowed inputs. The range is the set of outputs the function actually gives. If the domain of 2x plus 1 is 0, 1, 2, 3, then the range is 1, 3, 5, 7.
If no domain is given, use every real number that makes sense in the formula. Three things to watch for.
A denominator can't be 0, so 1 over x minus 2 needs x different from 2. Under a square root, the inside must be at least 0: x is at least 3. Inside a logarithm, it must be strictly positive: x greater than negative 1. These are the inequalities from Lesson 3.1.
For the range, ask which outputs are possible. A square is never negative, so x squared plus 3 is never less than 3. Its range starts at 3 and goes to infinity.""")

    d.frame("Linear functions", [
        ("cols", [
            ("eq", r"f(x) = mx + b", "f(x) = mx + b", 28),
            ("bullets", ["**Slope** m: change in output per 1 step in x.", "**y-intercept** b: the output at x = 0."], 19),
            ("eq", r"m = \frac{y_2 - y_1}{x_2 - x_1} = \frac{7 - 3}{3 - 1} = 2", "m = (y₂ − y₁)/(x₂ − x₁) = (7 − 3)/(3 − 1) = 2", 24),
            ("text", "3 = 2(1) + b, so b = 1:   **y = 2x + 1**", 20),
        ], [
            ("plot", 4.1, dict(x=(-2, 5), y=(-2, 8), curves=[(lambda x: 2 * x + 1, -2, 5, MAROON)],
                               points=[(0, 1, "(0, 1)", "right"), (1, 3, "(1, 3)", "right"), (3, 7, "(3, 7)", "right")], aspect=1.25)),
        ]),
    ], section=secs[2], notes="""
[4:45–6:15] A linear function is m x plus b, and its graph is a straight line. The slope m tells you how much the output changes when x goes up by 1. Positive slope, the line rises. Negative slope, it falls. The y-intercept b is the output at x equals 0, where the line crosses the y-axis.
Two points are enough to find a line. Take 1, 3 and 3, 7. The slope is the change in y over the change in x: 7 minus 3, over 3 minus 1, which is 2.
Now put one point into y equals 2x plus b. 3 equals 2 times 1 plus b, so b is 1. The line is y equals 2x plus 1.""")

    d.frame("Quadratic functions", [
        ("cols", [
            ("text", "f(x) = ax² + bx + c is a **parabola**. It opens up if a > 0 and down if a < 0.", 19),
            ("eq", r"\text{vertex at } x = -\frac{b}{2a}", "vertex at x = −b / 2a", 25),
            ("text", "Example: f(x) = x² − 4x + 3", 20),
            ("bullets", ["Vertex: x = 2, f(2) = −1", "x-intercepts: (x − 1)(x − 3) = 0", "y-intercept: f(0) = 3", "Range: [−1, ∞)"], 18),
        ], [
            ("plot", 4.3, dict(x=(-2, 6), y=(-2, 6), curves=[(square, -2, 6, MAROON)], dashes=[((2, -2), (2, 6))],
                               points=[(2, -1, "", "right"), (1, 0, "", "left"), (3, 0, "", "right"), (0, 3, "(0, 3)", "right")],
                               labels=[(3.3, -1.5, "(2, −1)", MAROON)], aspect=1.25)),
        ]),
    ], section=secs[2], notes="""
[6:15–8:00] A quadratic function makes a parabola. It opens up when a is positive, and down when a is negative. Its turning point is the vertex, and the x-coordinate is negative b over 2a.
Take x squared minus 4x plus 3. The vertex is at x equals 4 over 2, which is 2. f of 2 is 4 minus 8 plus 3, negative 1. That's the lowest point.
For the x-intercepts, set the function equal to 0. That's the quadratic equation from Lesson 3.1. It factors as x minus 1 times x minus 3, so the curve crosses at 1 and 3. At x equals 0, the output is 3.
Because the lowest value is negative 1, the range is negative 1 to infinity. And the dashed line through the vertex is the axis of symmetry: the two halves match.""")

    d.frame("Exponential and logarithmic functions", [
        ("cols", [
            ("table", ["", "y = 2ˣ", "y = log₂ x"], [
                ["Domain", "ℝ", "(0, ∞)"], ["Range", "(0, ∞)", "ℝ"], ["Passes through", "(0, 1)", "(1, 0)"],
            ], [2.25, 1.75, 1.85]),
            ("bullets", ["b > 1: bˣ **grows**. 0 < b < 1: it **decays** toward 0.",
                         "bˣ gets close to the x-axis but never touches it.",
                         "They undo each other: mirror images across y = x."], 19),
        ], [
            ("plot", 4.5, dict(x=(-3, 6), y=(-3, 6), curves=[(lambda x: 2 ** x, -3, 2.584, MAROON), (log2, 0.126, 6, ORANGE_INK)],
                               dashes=[((-3, -3), (6, 6))], points=[(0, 1, "", "left"), (1, 0, "", "below")],
                               labels=[(-0.9, 1.6, "(0, 1)", MAROON), (1.9, -0.75, "(1, 0)", ORANGE_INK), (1.0, 5.2, "y = 2ˣ", MAROON), (4.7, 1.45, "y = log₂ x", ORANGE_INK)], aspect=1.0)),
        ]),
    ], section=secs[3], notes="""
[8:00–9:45] Now two families that go together. In an exponential function, x is in the exponent. With base 2, each step of 1 in x doubles the output, so it starts slowly and then shoots up. If the base is between 0 and 1, like one half, it decays toward 0 instead.
Either way it passes through 0, 1, because any base to the power 0 is 1. It gets very close to the x-axis but never touches it, so the range is all positive numbers.
The logarithm undoes the exponential. Inputs and outputs trade places, so the domain and range trade places too. Look at the table. The logarithm accepts only positive inputs, and it passes through 1, 0.
On the graph, the two curves are mirror images across the dashed line y equals x.""")

    pl = lambda **k: ("plot", 1.95, dict(tick=2, aspect=1.5, **k))  # noqa: E731
    d.frame("Four families at a glance", [
        ("cols", [
            pl(x=(-4, 4), y=(-3, 5), curves=[(lambda x: 2 * x + 1, -4, 4, MAROON)]),
            ("text", "**Linear**: a straight line", 18),
            pl(x=(-4, 4), y=(-1, 7), curves=[(lambda x: 2 ** x, -4, 2.8, MAROON)]),
            ("text", "**Exponential**: flat, then steep; always positive", 18),
        ], [
            pl(x=(-2, 6), y=(-3, 5), curves=[(square, -2, 6, MAROON)]),
            ("text", "**Quadratic**: one turning point", 18),
            pl(x=(-1, 7), y=(-4, 4), curves=[(log2, 0.0626, 7, MAROON)]),
            ("text", "**Logarithmic**: steep, then flat; only x > 0", 18),
        ]),
    ], notes="""
[9:45–10:30] Here are all four together. To recognize a graph, ask a few questions.
Is it straight? Linear. Does it turn around once? Quadratic. Is it flat and then steep, and always above the x-axis? Exponential. Is it steep and then flat, and only to the right of the y-axis? Logarithmic.
You'll match graphs like these in the check on the lesson page.""")

    d.frame("AI connection: a model is a function", [
        ("eq", r"\hat{y} = wx + b", "ŷ = wx + b", 30),
        ("bullets", [
            "A trained model takes an input and gives one output. The simplest is **linear**, with w and b learned from data.",
            "**Domain**: use a model only on the kind of inputs it learned from. Houses of 40 to 200 square meters say nothing about 5,000.",
            "**Range**: if the output must be positive, a model often ends with eˣ, whose range is (0, ∞).",
        ], 20),
    ], notes="""
[10:30–11:45] So what does this have to do with AI? A trained model is a function. An input goes in, a photo or a row of data, and one output comes out, a label or a number.
The simplest model is a linear function. y hat, the prediction, is w x plus b. It's the same line as before. The difference is that w and b are learned from data.
Domain matters too. If a model learned from houses between 40 and 200 square meters, it has no basis for a price at 5,000.
And range matters. If the output must be positive, a model often finishes with e to the x, because an exponential can only give positive numbers.""")

    d.frame("Functions and graphs in Python", [
        ("cols", [
            ("bullets", [
                "`def` names a function; `return` gives its output.",
                "`np.linspace` makes many inputs.",
                "`plt.plot` draws the graph.",
                "The graph appears right under the cell on the lesson page.",
            ], 20),
        ], [
            ("code", "import numpy as np\nimport matplotlib.pyplot as plt\n\ndef f(x):\n    return x**2 - 4*x + 3\n\nx = np.linspace(-2, 6, 200)\nplt.plot(x, f(x))\nplt.show()\nprint(f(2))", "-1"),
        ]),
    ], notes="""
[11:45–12:30] Python functions work like mathematical ones. def names the function, and return gives the output. f of 2 is negative 1, the vertex we found.
To draw a graph, linspace makes 200 inputs from negative 2 to 6, and plot draws the outputs. On the lesson page the graph appears right under the cell, so change the formula and see what happens.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding** (match the graphs), run the **Python tutorial**, and finish **Your turn**: a linear model for quiz scores.",
        ], 20),
        ("bullets", [
            "A function gives exactly one output for each input. Domain: inputs. Range: outputs.",
            "Four families: linear, quadratic, exponential, logarithmic.",
            "Then take the **Week 3 practice quiz**. Next topic: linear algebra, where data becomes vectors and matrices.",
        ], 20),
    ], notes="""
[12:30–13:15] Your turn. On the lesson page, match the graphs, run the Python tutorial, and build a small linear model that predicts quiz scores.
To sum up: a function gives exactly one output for each input. The domain is the set of inputs and the range is the set of outputs. And you now know four families of graphs.
Then take the Week 3 practice quiz. That completes Topic 2. Next we start linear algebra, where data becomes vectors and matrices. See you there.""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for build, name in [(lesson_3_1, "week03-lesson3-1-equations-and-inequalities.pptx"),
                        (lesson_3_2, "week03-lesson3-2-exponents-logarithms-and-summation.pptx"),
                        (lesson_3_3, "week03-lesson3-3-functions-and-their-graphs.pptx")]:
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
