"""Build the four Week 14 lesson decks (Topic 7, part 1: floating point, errors, bisection, Newton-Raphson).

    python tools/slides/build_week14.py

Writes weeks/week-14/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 13-16 minutes.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pptx.dml.color import RGBColor  # noqa: E402

from beamer_theme import GOLD, INK, MAROON, MUTED, ORANGE_INK, Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-14" / "slides"
TOPIC = "Week 14 · Numerical Methods"
GOLD_FILL = RGBColor(0xEB, 0xDD, 0xB0)
ORANGE_FILL = RGBColor(0xF3, 0xCF, 0xB2)
PLAIN_FILL = RGBColor(0xF8, 0xF2, 0xE7)


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def cubic(x):
    return x ** 3 - x - 2


def newton_paths(f, df, x, steps):
    """Dashed verticals, tangent lines and guesses of the Newton-Raphson method."""
    dashes, paths, points = [], [], [(x, 0)]
    for _ in range(steps):
        new = x - f(x) / df(x)
        dashes.append(((x, 0), (x, f(x))))
        paths.append(([(x, f(x)), (new, 0)], ORANGE_INK, 3))
        points.append((new, 0))
        x = new
    return dashes, paths, points


# ------------------------------------------------------------------ Lesson 14.1
def lesson_14_1():
    d = Deck(COURSE, "Floating-point numbers", "Week 14 · Lesson 14.1")
    secs = ["Binary fractions", "What the computer keeps", "Gaps", "Limits and rules"]

    d.title_slide("Floating-point numbers", TOPIC, notes="""
[0:00–0:40] Welcome to Week 14 and to a new topic: numerical methods. So far, we did mathematics with perfect numbers. But a computer doesn't have perfect numbers. It has a limited number of digits. This week, you learn what that means, and how to solve equations with a computer anyway.""")

    d.outline(secs, notes="""
[0:40–0:55] Four parts: how to write fractions with zeros and ones, what the computer keeps, the gaps between the numbers, and the limits.""")

    d.frame("A strange answer", [
        ("code", "print(0.1 + 0.2)\nprint(0.1 + 0.2 == 0.3)", "0.30000000000000004\nFalse"),
        ("bullets", [
            "Python is not broken. Almost every language gives this answer.",
            "There are infinitely many real numbers, but only limited space for each one.",
            "So most numbers are stored with a **tiny error**.",
        ], 23),
    ], notes="""
[0:55–1:50] You saw this in Week 1. 0.1 plus 0.2 is not 0.3. And Python even says "False" when you ask if they're equal. Is it broken? No. Almost every programming language does the same.
There are infinitely many real numbers. A computer has a small box for each number, and most numbers don't fit. So it stores the nearest one that fits. Let's see how that works.""")

    d.frame("The point can float", [
        ("eq", r"299{,}792{,}458 \approx 2.998 \times 10^{8} \qquad 0.0000613 = 6.13 \times 10^{-5}", "2.998 × 10⁸, 6.13 × 10⁻⁵", 27),
        ("table", ["Part", "Example", "What it says"], [
            ["significant digits", "6.13", "what the number looks like"],
            ["exponent", "−5", "where the point is"],
        ], [4, 3, 5]),
        ("text", "When the exponent changes, the point “floats”. A computer does the same with powers of **2**.", 23),
    ], section=secs[0], notes="""
[1:50–2:45] You know scientific notation: a few digits, and a power of 10. The digits tell you what the number looks like. The exponent tells you where the point is. If you change the exponent, the point moves. It floats. That's why we say floating-point numbers, or floats.
A computer does exactly this. But it uses powers of 2, because it only has zeros and ones.""")

    d.frame("Places after the point in binary", [
        ("table", ["Place", "1st", "2nd", "3rd", "4th"], [["decimal", "1/10", "1/100", "1/1000", "1/10000"], ["binary", "1/2", "1/4", "1/8", "1/16"]], [3, 2.2, 2.2, 2.2, 2.4]),
        ("block", "example", "From binary to decimal", [
            ("eq", r"0.101_2 = 1 \cdot \frac{1}{2} + 0 \cdot \frac{1}{4} + 1 \cdot \frac{1}{8} = 0.625", "0.101₂ = 1/2 + 1/8 = 0.625"),
        ], 21),
        ("text", "The small 2 says: this number is written in binary.", 22),
    ], section=secs[0], notes="""
[2:45–3:45] In the decimal system, the places after the point are worth one tenth, one hundredth, and so on. In binary, they're worth one half, one quarter, one eighth.
So 0.101 in binary is one half, plus no quarter, plus one eighth. That's 0.5 plus 0.125, so 0.625.""")

    d.frame("From decimal to binary: double it", [
        ("cols", [
            ("text", "**0.625** ends after 3 digits:", 21),
            ("table", ["Double", "Digit"], [["2 · 0.625 = 1.25", "1"], ["2 · 0.25 = 0.5", "0"], ["2 · 0.5 = 1", "1"]], [4, 1.4]),
        ], [
            ("text", "**0.1** never ends:", 21),
            ("table", ["Double", "Digit"], [["2 · 0.1 = 0.2", "0"], ["2 · 0.2 = 0.4", "0"], ["2 · 0.4 = 0.8", "0"], ["2 · 0.8 = 1.6", "1"], ["2 · 0.6 = 1.2", "1"], ["2 · 0.2 = 0.4", "0"]], [4, 1.4]),
        ]),
        ("eq", r"0.1 = 0.0\,0011\,0011\,0011\ldots_2", "0.1 = 0.0 0011 0011 0011…₂", 25),
    ], section=secs[0], notes="""
[3:45–5:20] How do you find the binary digits of a fraction? Double it. The digit in front of the point is your next binary digit. Then continue with the rest.
Take 0.625. Double it: 1.25, so the first digit is 1. Continue with 0.25: that gives 0.5, digit 0. Then 0.5 gives exactly 1, digit 1. Done.
Now 0.1. Digits 0, 0, 0, 1, 1, and then we're back at 0.2. We've been there before! So the digits repeat forever: 0011, 0011, 0011. The number 0.1 has infinitely many binary digits.""")

    d.frame("Which fractions end?", [
        ("block", "block", "Theorem", [
            "A fraction a/b in lowest terms ends in binary exactly when b is a **power of 2**.",
        ], 22),
        ("table", ["Number", "Fraction", "Power of 2?", "Stored"], [
            ["0.375", "3/8", "yes, 8 = 2³", "exactly"],
            ["0.1", "1/10", "no", "rounded"],
            ["0.2", "1/5", "no", "rounded"],
        ], [2.4, 2.4, 3.8, 3.4]),
        ("text", "It is the same problem as 1/3 = 0.333… in the decimal system.", 22),
    ], section=secs[0], notes="""
[5:20–6:20] Is there a rule? Yes. If you have k binary places, your number is a whole number divided by 2 to the k. So the denominator must be a power of 2.
0.375 is three eighths, so it's stored exactly. 0.1 is one tenth. Ten is not a power of 2, so it can't be exact. You know this problem from decimal numbers: one third is 0.333 and so on, and it never ends.""")

    d.frame("The float64 format", [
        ("eq", r"\pm\, 1.d_1 d_2 d_3 \ldots d_{52} \times 2^{e}", "± 1.d₁d₂d₃…d₅₂ × 2ᵉ", 30),
        ("table", ["Part", "Bits", "What it does"], [
            ["sign", "1", "plus or minus"],
            ["exponent e", "11", "moves the point"],
            ["digits d₁ to d₅₂", "52", "the significant digits"],
        ], [4, 2, 6]),
        ("text", "53 significant binary digits are about **16 significant decimal digits**.", 23),
    ], section=secs[1], notes="""
[6:20–7:35] A normal Python number has 64 bits. A bit is one binary digit. One bit is for the sign. 11 bits are for the exponent. And 52 bits are for the digits after the point. The 1 in front is always there, so nobody needs to store it.
Together, that's 53 significant binary digits. In our decimal world, that's about 16 digits. Remember this number: 16 digits.""")

    d.frame("What is really stored for 0.1", [
        ("eq", r"0.1000000000000000055511151231\ldots", "0.1000000000000000055511151231…", 29),
        ("bullets", [
            "The digits of 0.1 never end, so the computer **rounds** after 53 of them.",
            "0.2 and 0.3 are rounded, too.",
            "The errors of 0.1 and 0.2 add up. The sum lands on the float just above the one for 0.3.",
        ], 23),
    ], section=secs[1], notes="""
[7:35–8:30] So what does the computer store for 0.1? This number. It's a tiny bit too large. 0.2 is also a tiny bit too large. When you add them, both errors come together, and you land on the next float, just above the one that stands for 0.3. And that's the whole secret of 0.30000000000000004.""")

    marks = []
    for e in range(-2, 3):
        for i in range(4):
            v = 2.0 ** e * (1 + i / 4)
            marks.append(([(v, 0), (v, 0.5 if i else 0.9)], ORANGE_INK if i else MAROON, 2 if i else 4))
    d.frame("Gaps on the number line", [
        ("plot", 2.0, dict(x=(-0.3, 8.3), y=(-0.6, 1.35), axes=False, polys=[(box(1, 0, 2, 0.95), PLAIN_FILL), (box(2, 0, 4, 0.95), ORANGE_FILL), (box(4, 0, 8, 0.95), PLAIN_FILL)], paths=[([(0, 0), (8, 0)], MUTED, 1.5)] + marks,
                           labels=[(k, -0.3, str(k), INK) for k in (0, 1, 2, 4, 6, 8)] + [(1.5, 1.15, "gap 1/4", INK), (3, 1.15, "gap 1/2", INK), (6, 1.15, "gap 1", INK)], aspect=4.6)),
        ("block", "block", "For numbers from 2ᵉ to 2ᵉ⁺¹, the gap between two float64 numbers is", [
            ("eq", r"2^{e-52}", "2^(e−52)"),
        ], 21),
        ("text", "Every time you pass a power of 2, the gap doubles.", 22),
    ], section=secs[2], notes="""
[8:30–9:50] Here are all numbers of a tiny computer with only 2 digits after the point. Look at the marks. Near zero they're close together. Between 2 and 4, the gap is one half. Between 4 and 8, the gap is 1. Every time you pass a power of 2, the gap doubles.
Your real computer does the same, only much finer. The last digit is worth 2 to the minus 52, and the exponent multiplies it. So the gap is 2 to the e minus 52. On the lesson page, you can move a number along this line and see where it gets rounded.""")

    d.frame("Worked example: three gaps", [
        ("table", ["At", "Power of 2 below", "Gap", "About"], [
            ["1", "1 = 2⁰", "2⁻⁵²", "0.00000000000000022"],
            ["1,000", "512 = 2⁹", "2⁻⁴³", "0.00000000000011"],
            ["10¹⁶", "2⁵³", "2¹", "2"],
        ], [2, 3.6, 2, 4.4]),
        ("bullets", [
            "The gap at 1 has a name: **machine epsilon**.",
            "At 10¹⁶, even whole numbers get lost: 10¹⁶ + 1 gives 10¹⁶.",
            "The rounding error is at most half a gap. That is about 10⁻¹⁶ times the number.",
        ], 22),
    ], section=secs[2], notes="""
[9:50–11:10] Let's compute three gaps. At 1, the exponent is 0, so the gap is 2 to the minus 52. This number is so important that it has a name: machine epsilon.
At 1,000, look for the power of 2 below it. That's 512, 2 to the 9. So the gap is 2 to the minus 43. Still tiny.
At 10 to the 16, the gap is 2. So if you add 1, nothing happens! The number is simply not there.
When you round, you go to the nearest mark. So the error is at most half a gap. Compared to the number itself, it's always about 10 to the minus 16.""")

    d.frame("Too large, too small, no meaning", [
        ("table", ["Situation", "Example", "Python says"], [
            ["overflow: above 1.8 · 10³⁰⁸", "1e308 * 10", "inf"],
            ["underflow: too close to 0", "1e-200 * 1e-200", "0.0"],
            ["no meaningful answer", "inf - inf", "nan (not a number)"],
        ], [5, 3.6, 3.4]),
        ("block", "alert", "Do not compare floats with ==", [
            "Ask if two numbers are **close**: math.isclose(0.1 + 0.2, 0.3) is True.",
            "For money, count whole centavos.",
        ], 22),
    ], section=secs[3], notes="""
[11:10–12:30] The exponent has limits, too. If a number gets too large, you get "inf", infinity. If it gets too close to zero, it becomes zero. And if there's no meaningful answer, like infinity minus infinity, you get "nan", not a number.
And now the most important rule for programmers: never compare two computed floats with double equals. Ask if they're close. Python has a function for that: isclose. And for money, don't use floats at all. Count whole centavos.""")

    d.frame("AI connection: smaller numbers for large models", [
        ("table", ["Format", "Bytes", "Decimal digits", "7 billion weights"], [
            ["float64", "8", "about 16", "56 GB"],
            ["float32", "4", "about 7", "28 GB"],
            ["float16", "2", "about 3", "14 GB"],
        ], [3, 2, 3.4, 3.6]),
        ("bullets", [
            "Less memory and faster answers, but larger rounding errors.",
            "The largest float16 number is only **65,504**. Above it: inf, and soon nan.",
        ], 23),
    ], notes="""
[12:30–13:50] Why should you care? Think of a language model with 7 billion weights. With normal 64-bit numbers, the weights alone need 56 gigabytes. With 16 bits, only 14 gigabytes. Then the model fits on a much smaller computer, and it's faster.
The price: only about 3 decimal digits per weight. For many models, that's enough. But there's a trap. The largest 16-bit number is 65,504. If a sum gets larger, it becomes infinity. Then nan. And then the whole model answers nonsense.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: a binary number, a gap and a safe test.",
        ], 20),
        ("bullets", [
            "A fraction ends in binary only if the denominator is a power of 2.",
            "float64 keeps about 16 digits. The gap doubles at every power of 2.",
            "Never use == for computed floats.",
        ], 20),
    ], notes="""
[13:50–14:30] Your turn. Do the check questions, run the tutorial, and look inside the numbers yourself.
One tiny error is harmless. But what if a program makes a million of them? That's the next lesson.""")
    return d


# ------------------------------------------------------------------ Lesson 14.2
def lesson_14_2():
    d = Deck(COURSE, "Round-off and truncation errors", "Week 14 · Lesson 14.2")
    secs = ["Measure the error", "Truncation", "Round-off adds up", "Lost digits"]

    d.title_slide("Round-off and truncation errors", TOPIC, notes="""
[0:00–0:35] In school, an error is something bad. You made a mistake. In numerical methods, an error is normal. Every result has one. The question is only: how large is it, and where does it come from?""")

    d.outline(secs, notes="""
[0:35–0:50] Four parts: how to measure an error, truncation errors, round-off errors that add up, and a dangerous subtraction.""")

    d.frame("Absolute and relative error", [
        ("block", "block", "True value x, approximation a", [
            ("eq", r"\text{absolute error} = \lvert a - x \rvert \qquad \text{relative error} = \frac{\lvert a - x \rvert}{\lvert x \rvert}", "|a − x| and |a − x|/|x|"),
        ], 21),
        ("table", ["Wrong by 1 meter", "Absolute", "Relative"], [
            ["a pool of 50 m", "1 m", "2%"],
            ["a road of 400 km", "1 m", "0.00025%"],
        ], [5, 3, 4]),
        ("text", "The relative error compares the error with the size of the number.", 22),
    ], section=secs[0], notes="""
[0:50–2:05] There are two ways to measure an error. The absolute error is the distance between your answer and the true value. The relative error divides this by the true value.
Why do we need both? Imagine that you're wrong by 1 meter. For a swimming pool of 50 meters, that's 2 percent. That's bad. For a road of 400 kilometers, it's almost nothing. The absolute error is the same, but the relative error shows the difference.""")

    d.frame("Worked example: 22/7 for π", [
        ("eq", r"\left\lvert \frac{22}{7} - \pi \right\rvert \approx \lvert 3.142857 - 3.141593 \rvert = 0.001264", "≈ 0.001264", 26),
        ("eq", r"\frac{0.001264}{3.141593} \approx 0.0004", "≈ 0.0004", 26),
        ("text", "The relative error is about 0.04%.", 23),
        ("block", "block", "Rule of thumb", [
            "A relative error of about 10⁻ᵏ means about **k correct significant digits**. Here: 3.14",
        ], 22),
    ], section=secs[0], notes="""
[2:05–3:05] Many people use 22 over 7 for pi. How good is that? The absolute error is about 0.0013. Divide by pi, and you get 0.0004, or 0.04 percent.
Here's a useful rule. If the relative error is about 10 to the minus 3, you have about 3 correct digits. And yes: 3.14 is right, and then it goes wrong.""")

    d.frame("Two sources of error", [
        ("table", ["", "Round-off", "Truncation"], [
            ["Why?", "the number does not fit", "you stop an infinite process"],
            ["Comes from", "the computer", "the method"],
            ["Example", "0.1 is stored with an error", "only 6 terms of an infinite sum"],
            ["On a perfect computer", "gone", "still there"],
        ], [3.2, 4.2, 4.6]),
        ("text", "“To truncate” means “to cut off”.", 23),
    ], section=secs[0], notes="""
[3:05–4:10] Where do errors come from? There are two sources. Round-off errors come from the computer. The number doesn't fit, so it's rounded. You know this from the last lesson.
Truncation errors come from the method. The exact way would need infinitely many steps, and you stop early. You cut it off. Even a perfect computer would have this error.""")

    d.frame("Stop an infinite sum", [
        ("eq", r"e = 1 + \frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} + \frac{1}{4!} + \ldots", "e = 1 + 1/1! + 1/2! + 1/3! + …", 28),
        ("table", ["Last term", "Sum", "Truncation error"], [
            ["1/2!", "2.5", "0.218"],
            ["1/3!", "2.666667", "0.0516"],
            ["1/4!", "2.708333", "0.00995"],
            ["1/5!", "2.716667", "0.00162"],
            ["1/6!", "2.718056", "0.000226"],
        ], [3, 4, 4]),
    ], section=secs[1], notes="""
[4:10–5:20] An example. The number e can be written as a sum that never ends: 1, plus 1 over 1 factorial, plus 1 over 2 factorial, and so on. Nobody can add infinitely many terms. So we stop.
After 1 over 2 factorial, we have 2.5. After 1 over 6 factorial, we have 2.718056. What we left out is the truncation error. It gets smaller very quickly, because the factorials grow so fast.""")

    d.frame("How much is missing?", [
        ("block", "block", "Theorem: stop after 1/n!, and the truncation error is less than", [
            ("eq", r"\frac{1}{n \cdot n!}", "1/(n · n!)"),
        ], 21),
        ("text", "**Why?** Each missing term is at most 1/(n + 1) times the term before it.", 22),
        ("eq", r"n = 6\text{:} \quad \frac{1}{6 \cdot 720} \approx 0.00023", "n = 6: ≈ 0.00023", 26),
        ("text", "So without knowing e, you know that it is between 2.71805 and 2.71829.", 22),
    ], section=secs[1], notes="""
[5:20–6:35] Now you may ask: how can I know the error if I don't know e? Good question! In numerical methods, you often don't know the exact answer. But you know a limit for the error.
Here, the missing part is less than 1 over n times n factorial. For n equal to 6, that's 0.00023. So we can say for sure: e lies between 2.71805 and 2.71829. The proof is on the lesson page. The idea is that each missing term is much smaller than the one before.""")

    d.frame("A million small errors", [
        ("table", ["Add 0.1", "Exact", "Computer"], [
            ["10 times", "1", "0.9999999999999999"],
            ["100,000 times", "10,000", "10000.000000018848"],
            ["1,000,000 times", "100,000", "100000.00000133288"],
        ], [4, 3, 5]),
        ("bullets", [
            "One rounding error is tiny. Many errors **add up**.",
            "Add small numbers first, or use **math.fsum**.",
        ], 23),
    ], section=secs[2], notes="""
[6:35–7:35] Now round-off. Start with 0 and add 0.1 ten times. You should get 1, but you get 0.9999 and so on. Add it a million times, and the error is about 0.0000013. That still looks harmless. But it's billions of times larger than the error of a single 0.1.""")

    d.frame("The stock index that lost half its value", [
        ("text", "Vancouver, Canada, 1982: a new stock index starts at 1000. A computer updates it about 3,000 times a day.", 22),
        ("bullets", [
            "It keeps only three decimals and **drops** all other digits.",
            "So each update loses about 0.0005 points on average.",
        ], 22),
        ("eq", r"3000 \cdot 0.0005 = 1.5 \text{ points per day}", "1.5 points per day", 27),
        ("table", ["November 1983", "Index"], [["on the screen", "524.811"], ["computed again, with rounding", "1098.892"]], [6, 4]),
    ], section=secs[2], notes="""
[7:35–8:50] Here's a true story. In 1982, the stock exchange in Vancouver, Canada, started a new index. It began at 1000. A computer updated it about 3,000 times a day, and it kept three decimals. But it didn't round. It simply dropped the other digits. So the index was always a tiny bit too small, never too large.
How much is that? About 0.0005 points each time. That's nothing! But 3,000 times a day, it's one and a half points per day. After almost two years, the index stood at about 525. It looked as if the market was doing badly.
Then they computed it again, with proper rounding. The right value was almost 1,099. The companies were fine. Only the arithmetic was losing.
So small errors matter when there are many of them, and when they all go in the same direction.""")

    d.frame("Subtracting almost equal numbers", [
        ("text", "Compute √40001 − √40000 with 6 significant digits:", 22),
        ("eq", r"200.002 - 200.000 = 0.002", "200.002 − 200.000 = 0.002", 27),
        ("text", "True value: 0.0024999844. The relative error is about **20%**.", 22),
        ("block", "alert", "Cancellation", [
            "The equal digits at the front cancel. Only the last, rounded digit is left.",
        ], 22),
    ], section=secs[3], notes="""
[8:50–10:05] Now the most dangerous operation of all. It looks so harmless: a subtraction. The square root of 40,001 minus the square root of 40,000, with 6 digits.
200.002 minus 200.000 is 0.002. But the true answer is almost 0.0025. We're wrong by 20 percent! And we did nothing wrong. Both roots were right to 6 digits.
What happened? The first five digits are equal, and they cancel. Only the last digit is left, and that one was rounded. This is called cancellation.""")

    d.frame("Rewrite the formula", [
        ("block", "block", "The same value, without a subtraction", [
            ("eq", r"\sqrt{x+1} - \sqrt{x} = \frac{1}{\sqrt{x+1} + \sqrt{x}}", "√(x+1) − √x = 1/(√(x+1) + √x)"),
        ], 21),
        ("eq", r"\frac{1}{200.002 + 200.000} = \frac{1}{400.002} \approx 0.00249999", "≈ 0.00249999", 26),
        ("table", ["6 digits", "Result", "Relative error"], [
            ["difference", "0.002", "about 20%"],
            ["new formula", "0.00249999", "less than 0.001%"],
        ], [4, 4, 4]),
    ], section=secs[3], notes="""
[10:05–11:05] The solution is mathematics. Multiply and divide by the sum of the two roots, and you get a new formula. On paper, both are exactly equal. On a computer, they're not!
With the same 6 digits, the new formula gives 0.00249999. Almost perfect. There's no subtraction, so nothing cancels. On the lesson page, you can watch the digits disappear when x grows.""")

    d.frame("AI connection: add logarithms", [
        ("text", "The probability of a text is a product. Take 200 words with a probability of 0.01 each:", 22),
        ("eq", r"0.01^{200} = 10^{-400} \quad \to \quad \text{the computer stores } 0", "10⁻⁴⁰⁰ → 0", 26),
        ("text", "The logarithm of a product is the sum of the logarithms:", 22),
        ("eq", r"\ln\left(0.01^{200}\right) = 200 \cdot \ln 0.01 \approx -921", "≈ −921", 26),
        ("text", "That is why AI programs work with **log-probabilities**.", 23),
    ], notes="""
[11:05–12:25] A language model gives every word a probability. For a whole text, you multiply all of them. 200 words with 0.01 each: that's 10 to the minus 400. The smallest float is about 10 to the minus 324. So the computer says 0. For every long text! You can't compare two texts if both are 0.
The solution is in Lesson 3.2: the logarithm turns a product into a sum. 200 times the logarithm of 0.01 is minus 921. That's a normal number. That's why all these programs work with log-probabilities.""")

    d.frame("Lost digits in Python", [
        ("cols", [
            ("bullets", [
                "Python has 16 digits, so the problem comes later.",
                "But it comes: at 10¹⁶, the difference is **0**.",
                "The second formula stays right.",
            ], 22),
        ], [
            ("code", "from math import sqrt\n\nfor x in [1e4, 1e12, 1e16]:\n    bad = sqrt(x + 1) - sqrt(x)\n    good = 1 / (sqrt(x+1) + sqrt(x))\n    print(f\"{bad:.4e}  {good:.4e}\")", "4.9999e-03  4.9999e-03\n5.0000e-07  5.0000e-07\n0.0000e+00  5.0000e-09"),
        ]),
    ], notes="""
[12:25–13:10] In Python, you have 16 digits and not 6. So the problem appears later, but it does appear. For x equal to 10 to the 16, the difference is simply 0. The new formula still gives the right answer.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: approximate e and check the theorem.",
        ], 20),
        ("bullets", [
            "Relative error: compare the error with the size of the number.",
            "Round-off comes from the computer, truncation from the method.",
            "Avoid the difference of two almost equal numbers.",
        ], 20),
    ], notes="""
[13:10–13:50] Your turn. Do the check questions, run the tutorial, and find the point where truncation and round-off meet.
Now you know what can go wrong. In the next lesson, something goes right: we solve an equation that has no simple formula.""")
    return d


# ------------------------------------------------------------------ Lesson 14.3
def lesson_14_3():
    d = Deck(COURSE, "The bisection method", "Week 14 · Lesson 14.3")
    secs = ["Trap the root", "Cut it in half", "How many steps?", "When it fails"]

    d.title_slide("The bisection method", TOPIC, notes="""
[0:00–0:35] I'm thinking of a number between 1 and 100. What's your first guess? If you're smart, you say 50. Then I say "higher" or "lower", and half of the numbers are gone. In this lesson, you use this game to solve equations.""")

    d.outline(secs, notes="""
[0:35–0:50] Four parts: how to trap a root, how to cut the interval in half, how many steps you need, and when the method fails.""")

    d.frame("An equation without a formula", [
        ("eq", r"x^3 = x + 2", "x³ = x + 2", 32),
        ("bullets", [
            "For quadratic equations, you have a formula. Here you have no simple one.",
            "So ask for less: a number that is **as close as you want**.",
        ], 23),
        ("block", "block", "First step: write it as f(x) = 0", [
            ("eq", r"f(x) = x^3 - x - 2", "f(x) = x³ − x − 2"),
            "A number r with f(r) = 0 is called a **root** of f.",
        ], 21),
    ], section=secs[0], notes="""
[0:50–1:55] Look at this equation: x cubed equals x plus 2. For quadratic equations, you know a formula. For this one, there's nothing simple. And for most equations in real life, there's no formula at all.
So we ask for less. We don't need the exact solution. We need a number that's close enough, and we decide what "close enough" means.
First, bring everything to one side. Now we look for a root of f: a number where f is zero.""")

    d.frame("A change of sign traps a root", [
        ("cols", [
            ("bullets", [
                "f(1) = −2 is negative, and f(2) = 4 is positive.",
                "You can draw the curve without lifting your pen.",
                "So it must cross the axis between 1 and 2.",
            ], 22),
            ("block", "block", "Theorem", [
                "f is continuous on [a, b], and f(a) and f(b) have opposite signs: there is a root between a and b.",
            ], 19),
        ], [
            ("plot", 4.2, dict(x=(0.6, 2.4), y=(-3.6, 5.6), axes=False, polys=[(box(1, -3.4, 2, 5.4), GOLD_FILL)], paths=[([(0.65, 0), (2.35, 0)], MUTED, 1.5)], curves=[(cubic, 0.65, 2.15, MAROON)], points=[(1, -2, "−2", "below"), (2, 4, "4", "left")],
                               labels=[(1, 0.55, "1", INK), (2, -0.55, "2", INK), (1.42, 0.6, "root", ORANGE_INK)], aspect=1.25)),
        ]),
    ], section=secs[0], notes="""
[1:55–3:15] Try two numbers. f of 1 is minus 2. That's below the axis. f of 2 is 4. That's above. The curve has no jumps, so you can draw it without lifting your pen. How do you get from below to above? You must cross the axis!
So there's a root somewhere between 1 and 2. This is the intermediate value theorem. It needs two things: a continuous function, and opposite signs at the two ends.""")

    d.frame("The bisection method", [
        ("block", "block", "Start with a and b, where f(a) and f(b) have opposite signs", [
            ("eq", r"m = \frac{a + b}{2}", "m = (a + b)/2"),
        ], 21),
        ("bullets", [
            "**f(m) = 0:** you have found the root.",
            "**f(a) and f(m) have opposite signs:** keep the left half, b = m.",
            "**Otherwise:** keep the right half, a = m.",
            "Repeat until the interval is short enough.",
        ], 23),
    ], section=secs[1], notes="""
[3:15–4:25] Now play the game. Take the midpoint m of the interval, and compute f of m. If you're very lucky, it's zero, and you're done.
Otherwise, look at the signs. If f of a and f of m have opposite signs, the root is in the left half. Then m becomes the new b. If not, the root is in the right half, and m becomes the new a. Then you do it again, and again.
"To bisect" means to cut into two equal parts.""")

    d.frame("Worked example: four steps", [
        ("table", ["Step", "a", "b", "m", "f(m)", "Keep"], [
            ["1", "1", "2", "1.5", "−0.125", "right half"],
            ["2", "1.5", "2", "1.75", "1.609", "left half"],
            ["3", "1.5", "1.75", "1.625", "0.666", "left half"],
            ["4", "1.5", "1.625", "1.5625", "0.252", "left half"],
        ], [1.3, 1.8, 1.8, 2, 2.3, 2.8]),
        ("text", "f(a) is always negative, and f(b) is always positive.", 22),
        ("text", "After four steps: the root is between **1.5** and **1.5625**. (True value: 1.52137970…)", 22),
    ], section=secs[1], notes="""
[4:25–6:10] Let's do it for x cubed minus x minus 2. Step 1: the midpoint is 1.5. f of 1.5 is minus 0.125. That's negative, like f of a. So the root is on the right. Keep 1.5 to 2.
Step 2: the midpoint is 1.75, and f is 1.609. Positive! So the change of sign is on the left. Keep 1.5 to 1.75.
Step 3: 1.625, positive, left half. Step 4: 1.5625, positive, left half.
Now the root is between 1.5 and 1.5625. We don't know it exactly. But we know where it is, and that's a guarantee.""")

    a, b, paths, labels = 1.0, 2.0, [([(1.5213797, 0.2), (1.5213797, 6.4)], ORANGE_INK, 2)], [(1.5213797, 6.85, "root", ORANGE_INK)]
    for i in range(6):
        y = 6 - i
        paths.append(([(a, y), (b, y)], MAROON if i % 2 == 0 else GOLD, 9))
        labels.append((0.86, y, f"{i}", INK))
        m = (a + b) / 2
        a, b = (a, m) if cubic(a) * cubic(m) < 0 else (m, b)
    d.frame("The interval shrinks quickly", [
        ("cols", [
            ("bullets", [
                "Each step keeps the half with the change of sign.",
                "The root has no way out.",
                "On the lesson page, you can do this with three functions. Decide which half to keep before you move the slider.",
            ], 22),
        ], [
            ("plot", 4.4, dict(x=(0.75, 2.1), y=(-0.5, 7.4), axes=False, paths=paths, labels=labels + [(1, 0.05, "1", INK), (2, 0.05, "2", INK)], aspect=1.3)),
        ]),
    ], section=secs[1], notes="""
[6:10–7:05] Here you see the intervals. At the top, the whole interval from 1 to 2. Then half of it, then half of the half. The root is always inside. It has no way out.
Open the lesson page and try it with another function. Decide first which half you'd keep, and then move the slider.""")

    d.frame("How many steps do you need?", [
        ("block", "block", "After n steps, the length is (b − a)/2ⁿ. It is shorter than E as soon as", [
            ("eq", r"n > \log_2 \frac{b - a}{E}", "n > log₂((b − a)/E)"),
        ], 21),
        ("block", "example", "Length 1, and you want less than 0.001", [
            ("eq", r"n > \log_2 1000 = \frac{\ln 1000}{\ln 2} \approx 9.97 \quad \to \quad n = 10", "n = 10"),
        ], 21),
        ("text", "Every new decimal digit costs about **3.3 steps**, for every function.", 23),
    ], section=secs[2], notes="""
[7:05–8:35] And now the best part. You know the number of steps before you start! Every step halves the interval. After n steps, the length is b minus a, divided by 2 to the n.
How many steps until it's shorter than E? Solve for n with a logarithm. For three decimals, you need log 2 of 1,000. That's 9.97, so 10 steps.
For six decimals, 20 steps. Every new digit costs about 3.3 steps. And look: the function f is not in this formula. Easy or terrible, it's always the same number of steps.""")

    d.frame("Check the conditions first", [
        ("table", ["Problem", "Example", "What happens"], [
            ["no change of sign", "x², root at 0", "bisection cannot start"],
            ["a jump", "1/x from −1 to 1", "it finds a “root” that is not there"],
            ["several roots", "a wave", "it finds one of them"],
        ], [3.6, 3.9, 4.5]),
        ("block", "alert", "When to stop", [
            "Stop when b − a is small enough, or after a fixed number of steps. Do **not** wait for f(m) = 0: with floats, that may never happen.",
        ], 21),
    ], section=secs[3], notes="""
[8:35–10:05] The method never fails if the conditions are true. So check them! 
x squared has a root at 0, but it only touches the axis. There's no change of sign, so you can't even start.
1 over x is negative on the left and positive on the right. But it jumps at 0. There's no root. Bisection doesn't notice and walks straight into the hole.
And if there are several roots, you find only one of them. So draw the graph first.
When should you stop? When the interval is short enough. Don't wait for f of m to be exactly zero. You know from Lesson 14.1 that floats are not exact.""")

    d.frame("AI connection: the limit of an alarm", [
        ("text", "A healthy chatbot: mean 2 seconds, SE = 0.15. Which limit c gives exactly 1% false alarms?", 22),
        ("eq", r"f(c) = 1 - \Phi\left(\frac{c - 2}{0.15}\right) - 0.01", "f(c) = 1 − Φ((c − 2)/0.15) − 0.01", 27),
        ("table", ["c", "f(c)", "Sign"], [["2", "0.49", "positive"], ["3", "about −0.01", "negative"]], [3, 4, 4]),
        ("text", "20 steps later: **c ≈ 2.349 seconds**.", 23),
    ], notes="""
[10:05–11:40] Do you remember the alarm from Lesson 13.4? We chose a limit, and then we computed the false alarm rate. Now we go the other way. We want exactly 1 percent false alarms. Which limit do we need?
Write it as f of c equals 0. At c equal to 2, f is 0.49. At 3, it's about minus 0.01. There's a change of sign, so we can start. After 20 steps, we have 2.349 seconds.
You can use this for many settings. How strict should a spam filter be? You don't need a formula. You only need to test a value and see if it's too high or too low.""")

    d.frame("Bisection in Python", [
        ("cols", [
            ("bullets", [
                "Opposite signs: the product is **negative**.",
                "20 steps give about 6 decimals.",
                "Change f, a and b, and you can solve another equation.",
            ], 22),
        ], [
            ("code", "def f(x):\n    return x**3 - x - 2\n\na, b = 1, 2\nfor step in range(20):\n    m = (a + b) / 2\n    if f(a) * f(m) < 0:\n        b = m\n    else:\n        a = m\nprint(round(a, 6), round(b, 6))", "1.521379 1.52138"),
        ]),
    ], notes="""
[11:40–12:30] In Python, the whole method is one short loop. There's a nice trick: two numbers have opposite signs exactly when their product is negative. After 20 steps, the root is between 1.521379 and 1.521380.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: the first step for x³ + x − 5 = 0.",
        ], 20),
        ("bullets", [
            "Write the equation as f(x) = 0 and find a change of sign.",
            "Keep the half where the signs are different.",
            "It is safe, and you know the number of steps: about 3.3 per digit.",
        ], 20),
    ], notes="""
[12:30–13:10] Your turn. Do the check questions, run the tutorial, and make the first step for a new equation.
Bisection is safe, but a little slow. In the next lesson, you meet a method that needs only 4 steps where bisection needs 40.""")
    return d


# ------------------------------------------------------------------ Lesson 14.4
def lesson_14_4():
    d = Deck(COURSE, "The Newton–Raphson method", "Week 14 · Lesson 14.4")
    secs = ["Follow the tangent line", "Why it is fast", "When it fails", "Which method?"]

    d.title_slide("The Newton–Raphson method", TOPIC, notes="""
[0:00–0:35] Bisection asks only one question: is it positive or negative? It doesn't care if you're very close or very far away. In this lesson, we also use the slope. And that makes the method unbelievably fast.""")

    d.outline(secs, notes="""
[0:35–0:50] Four parts: the idea with the tangent line, why it's so fast, when it fails, and which method you should choose.""")

    def sq(x):
        return x * x - 2

    dashes, paths, points = newton_paths(sq, lambda x: 2 * x, 3.5, 2)
    d.frame("Replace the curve by its tangent line", [
        ("cols", [
            ("bullets", [
                "Near a point, a smooth curve looks like its tangent line.",
                "The zero of a **line** is easy to find.",
                "Take this zero as your next guess, and repeat.",
            ], 23),
        ], [
            ("plot", 4.4, dict(x=(-0.2, 4.2), y=(-3.4, 14.5), axes=False, curves=[(sq, 0, 4, MAROON)], paths=[([(0, 0), (4.1, 0)], MUTED, 1.5)] + paths, dashes=dashes, points=[(px, py, "", "above") for px, py in points],
                               labels=[(3.5, -1.2, "x₀", INK), (points[1][0], -1.2, "x₁", INK), (1.44, -1.2, "x₂", INK), (2.55, 9.5, "f(x) = x² − 2", MAROON)], aspect=1.3)),
        ]),
    ], section=secs[0], notes="""
[0:50–2:15] Here's the idea. You have a guess, x zero. Go up to the curve. Now, the curve is complicated, but near this point, it looks almost like its tangent line. And a line is easy! Follow the tangent line down to the x-axis. That's your next guess, x one.
It's not the root, because the line is not the curve. But it's much closer. So do it again: up to the curve, down the tangent line. Two steps, and we're almost there.""")

    d.frame("The formula", [
        ("block", "block", "Newton–Raphson method", [
            ("eq", r"x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}", "xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ)"),
        ], 22),
        ("text", "**Why?** The tangent line at xₙ is", 22),
        ("eq", r"y = f(x_n) + f'(x_n)(x - x_n)", "y = f(xₙ) + f′(xₙ)(x − xₙ)", 26),
        ("text", "Put y = 0 and solve for x. This works only if the slope is not 0.", 22),
    ], section=secs[0], notes="""
[2:15–3:25] Let's turn the picture into a formula. The tangent line goes through the point on the curve, and its slope is the derivative. Put y equal to zero and solve for x. You get this: the new guess is the old guess, minus f divided by f prime.
Of course, the slope must not be zero, because we divide by it.""")

    d.frame("Worked example: the square root of 2", [
        ("text", "√2 is a root of f(x) = x² − 2, with f′(x) = 2x. Start at x₀ = 1.", 22),
        ("eq", r"x_1 = 1 - \frac{1^2 - 2}{2 \cdot 1} = 1.5", "x₁ = 1.5", 25),
        ("eq", r"x_2 = 1.5 - \frac{1.5^2 - 2}{2 \cdot 1.5} = 1.5 - \frac{0.25}{3} \approx 1.416667", "x₂ ≈ 1.416667", 25),
        ("eq", r"x_3 \approx 1.416667 - \frac{0.006944}{2.833333} \approx 1.414216", "x₃ ≈ 1.414216", 25),
        ("text", "True value: 1.41421356… Three steps give **five correct decimals**.", 22),
    ], section=secs[0], notes="""
[3:25–4:55] How does a calculator find the square root of 2? It's a root of x squared minus 2, and the derivative is 2x. Start at 1.
First step: 1 minus, 1 squared minus 2, divided by 2. That's 1 plus one half: 1.5.
Second step: f of 1.5 is 0.25, and the slope is 3. So 1.5 minus 0.0833 is 1.416667.
Third step: 1.414216. The true value is 1.414213. Three steps, and five decimals are right.""")

    d.frame("The equation from the last lesson", [
        ("text", "f(x) = x³ − x − 2, with f′(x) = 3x² − 1. Start at x₀ = 1.5.", 22),
        ("eq", r"x_1 = 1.5 - \frac{-0.125}{5.75} \approx 1.521739 \qquad x_2 \approx 1.521380", "x₁ ≈ 1.521739, x₂ ≈ 1.521380", 26),
        ("table", ["Method", "Steps", "Error"], [
            ["Newton–Raphson", "2", "about 0.0000001"],
            ["bisection", "more than 20", "about 0.0000001"],
        ], [4.4, 3.4, 4.2]),
    ], section=secs[0], notes="""
[4:55–5:50] Now the equation from the last lesson: x cubed minus x minus 2. The derivative is 3 x squared minus 1. Start at 1.5. f of 1.5 is minus 0.125, and the slope is 5.75. Careful with the signs: minus times minus is plus. You get 1.521739. One more step: 1.521380.
After two steps, the error is about one ten-millionth. Bisection needs more than 20 steps for that.""")

    d.frame("The error is squared", [
        ("cols", [
            ("table", ["Step", "Error for √2"], [["0", "0.41"], ["1", "0.086"], ["2", "0.0025"], ["3", "0.0000021"], ["4", "0.0000000000016"]], [1.4, 4]),
        ], [
            ("block", "block", "For f(x) = x² − c", [
                ("eq", r"x_{n+1} - \sqrt{c} = \frac{(x_n - \sqrt{c})^2}{2x_n}", "xₙ₊₁ − √c = (xₙ − √c)²/(2xₙ)"),
            ], 20),
            ("text", "Near a root, the new error is about a constant times the **square** of the old one.", 21),
        ]),
        ("text", "0.001² = 0.000001. So the number of correct digits roughly **doubles** in each step.", 22),
    ], section=secs[1], notes="""
[5:50–7:25] Look at the errors. 0.4, then 0.09, then 0.0025, then 0.000002, and then a number with 11 zeros. How is that possible?
The new error is the square of the old error, divided by 2x. And if you square a small number, it gets very small. 0.001 squared is 0.000001. Three digits become six, and six become twelve.
For the square root, you can prove this with a little algebra. It's on the lesson page. For almost every other function, something similar is true when you're close to the root. We call it quadratic convergence.""")

    slow, a, b = [], 1.0, 2.0
    for i in range(1, 16):
        m = (a + b) / 2
        slow.append((i, math.log10(abs(m - math.sqrt(2)))))
        a, b = (a, m) if sq(a) * sq(m) < 0 else (m, b)
    fast, x = [(0, math.log10(math.sqrt(2) - 1))], 1.0
    for i in range(1, 5):
        x -= sq(x) / (2 * x)
        fast.append((i, math.log10(abs(x - math.sqrt(2)))))
    d.frame("The race", [
        ("cols", [
            ("bullets", [
                "Each line is **1,000 times** smaller than the one above.",
                "Bisection: about 3.3 steps per digit.",
                "Newton–Raphson: after about 5 steps, a float cannot be more exact.",
            ], 22),
        ], [
            ("plot", 4.4, dict(x=(-2.2, 15.8), y=(-14, 1.4), axes=False, paths=[([(0, k), (15.4, k)], RGBColor(0xE7, 0xDE, 0xD0), 1) for k in (0, -3, -6, -9, -12)] + [([(0, -13), (15.4, -13)], MUTED, 1.5), (slow, GOLD, 3), (fast, MAROON, 3)], points=[(px, py, "", "above") for px, py in slow + fast],
                               labels=[(-1.1, 0, "1", INK), (-1.1, -3, "10⁻³", INK), (-1.1, -6, "10⁻⁶", INK), (-1.1, -9, "10⁻⁹", INK), (-1.1, -12, "10⁻¹²", INK), (11, -1.6, "bisection", ORANGE_INK), (7.7, -10.3, "Newton–Raphson", MAROON)], aspect=1.3)),
        ]),
    ], section=secs[1], notes="""
[7:25–8:25] Here's the race. On this scale, each line is a thousand times smaller than the one above. The gold curve is bisection. It goes down slowly, with some luck here and there. The dark curve is Newton. It bends down like a waterfall. After 5 steps, the computer can't show a better number.""")

    d.frame("Three ways to fail", [
        ("table", ["Problem", "Example", "What happens"], [
            ["flat tangent line", "x² − 2 from x₀ = 0.1", "x₁ = 10.05, very far away"],
            ["a circle", "x³ − 2x + 2 from x₀ = 0", "0, 1, 0, 1, … forever"],
            ["the wrong root", "several roots", "the start decides which one"],
        ], [3.2, 4.4, 4.4]),
        ("block", "alert", "Always set a largest number of steps", [
            "Stop when two guesses are almost equal, or after 50 steps. Then try another start.",
        ], 21),
    ], section=secs[2], notes="""
[8:25–9:50] So why do we need bisection at all? Because Newton can fail.
First, if the tangent line is almost flat, it hits the axis very far away. If you look for the square root of 2 and start at 0.1, your next guess is 10.
Second, it can go around in a circle: 0, 1, 0, 1, forever.
Third, if there are several roots, you may find one that you didn't want.
So always give your program a largest number of steps. Otherwise, it may run until next year.""")

    def loop(x):
        return x ** 3 - 2 * x + 2

    dashes, paths, _ = newton_paths(loop, lambda x: 3 * x * x - 2, 0.0, 2)
    d.frame("Going around in a circle", [
        ("cols", [
            ("text", "f(x) = x³ − 2x + 2 and f′(x) = 3x² − 2", 21),
            ("eq", r"x_1 = 0 - \frac{2}{-2} = 1", "x₁ = 1", 25),
            ("eq", r"x_2 = 1 - \frac{1}{1} = 0", "x₂ = 0", 25),
            ("text", "The root is near −1.77. From x₀ = −2, the method finds it in a few steps.", 21),
        ], [
            ("plot", 4.3, dict(x=(-2.5, 2.1), y=(-4.5, 5.6), axes=False, curves=[(loop, -2.2, 1.85, MAROON)], paths=[([(-2.4, 0), (2, 0)], MUTED, 1.5)] + paths, dashes=dashes, points=[(0, 0, "", "above"), (1, 0, "", "above")],
                               labels=[(0, -0.6, "0", INK), (1, -0.6, "1", INK), (-2.2, 0.7, "root", ORANGE_INK)], aspect=1.25)),
        ]),
    ], section=secs[2], notes="""
[9:50–10:50] Let's look at the circle. Start at 0. f is 2, and the slope is minus 2. So the next guess is 1. At 1, f is 1, and the slope is 1. So the next guess is 0. And we're back where we started.
The root is on the other side, near minus 1.77. If you start at minus 2, you find it quickly. So a good start is everything. Draw the graph first.""")

    d.frame("Which method should you take?", [
        ("table", ["", "Bisection", "Newton–Raphson"], [
            ["Needs", "a change of sign", "one start and the derivative"],
            ["Safe?", "yes, always", "only with a good start"],
            ["Speed", "1 digit in about 3 steps", "digits double in each step"],
            ["10 digits", "34 steps", "about 4 to 6 steps"],
        ], [2.4, 4.6, 5]),
        ("text", "You can have both: a few bisection steps to come close, and then Newton–Raphson.", 22),
        ("text", "To find a maximum or minimum of g, solve **g′(x) = 0** with f = g′ (Lesson 7.3).", 22),
    ], section=secs[3], notes="""
[10:50–12:10] So which one? Bisection is safe. It needs only a change of sign, but it's slow. Newton-Raphson is fast. But it needs the derivative and a good start.
In practice, you mix them. A few bisection steps bring you close, and then Newton finishes. The functions in SciPy use mixtures like that.
And one more use: in Lesson 7.3, you looked for maxima and minima by solving g prime equals zero. If you can't solve that by hand, let Newton do it.""")

    d.frame("AI connection: two steps for every vector", [
        ("text", "To compare vectors, AI programs divide each one by its length. They need 1/√c billions of times.", 21),
        ("eq", r"f(y) = \frac{1}{y^2} - c \quad \to \quad y_{n+1} = \frac{y_n (3 - c \cdot y_n^2)}{2}", "yₙ₊₁ = yₙ(3 − c yₙ²)/2", 25),
        ("text", "No square root, and no division except by 2. A chip can do this very fast.", 21),
        ("block", "example", "Length 5, so c = 25, with the rough guess 0.19", [
            ("eq", r"0.19 \;\to\; 0.19926 \;\to\; 0.199996 \qquad \text{exact: } 0.2", "0.19 → 0.19926 → 0.199996"),
        ], 21),
    ], notes="""
[12:10–13:40] Newton's method is about 350 years old, and it runs in modern computer chips. Search programs and language models compare vectors all day. First, they divide each vector by its length. So they need 1 over the square root of c, billions of times.
Write it as a root, do the algebra, and you get this formula. Look closely: there's no square root in it! Only multiplications, and a division by 2. That's very easy for a chip.
Take a vector with length 5. The rough guess is 0.19. One step: 0.19926. Two steps: 0.199996. The exact answer is 0.2. Done.""")

    d.frame("Newton–Raphson in Python", [
        ("cols", [
            ("bullets", [
                "One line makes one step.",
                "Watch the zeros in the error: 1, 2, 5, 11.",
                "SciPy has **newton**, **bisect** and the mixture **brentq**.",
            ], 22),
        ], [
            ("code", "from math import sqrt\n\nx = 1.0\nfor step in range(4):\n    x = x - (x**2 - 2) / (2 * x)\n    print(f\"{x:.10f}  {abs(x - sqrt(2)):.13f}\")", "1.5000000000  0.0857864376269\n1.4166666667  0.0024531042936\n1.4142156863  0.0000021239014\n1.4142135624  0.0000000000016"),
        ]),
    ], notes="""
[13:40–14:20] In Python, one step is one line. Look at the zeros after the point in the error: 1, 2, 5, 11. And for real projects, use SciPy. It has both methods, and brentq, which combines safety and speed.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: solve x³ + x − 5 = 0 in two steps.",
        ], 20),
        ("bullets", [
            "Next guess: the zero of the tangent line.",
            "Near a root, the error is squared in each step.",
            "It needs a good start. Always set a largest number of steps.",
        ], 20),
    ], notes="""
[14:20–15:05] Your turn. Do the check questions, run the tutorial, and break the method on purpose. Then take the practice quiz.
You can now solve equations without a formula. Next week, we do the same for derivatives and integrals, and we let chance do the calculation. See you then!""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]  # for example 14-2, to rebuild one deck
    for key, build, name in [("14-1", lesson_14_1, "week14-lesson14-1-floating-point-numbers.pptx"),
                             ("14-2", lesson_14_2, "week14-lesson14-2-round-off-and-truncation.pptx"),
                             ("14-3", lesson_14_3, "week14-lesson14-3-bisection-method.pptx"),
                             ("14-4", lesson_14_4, "week14-lesson14-4-newton-raphson-method.pptx")]:
        if only and key not in only:
            continue
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
