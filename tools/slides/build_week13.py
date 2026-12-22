"""Build the four Week 13 lesson decks (Topic 6, part 2: confidence intervals, hypothesis tests, p-values, errors and power).

    python tools/slides/build_week13.py

Writes weeks/week-13/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 13-17 minutes.
"""
import math
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pptx.dml.color import RGBColor  # noqa: E402

from beamer_theme import GOLD, INK, MAROON, MUTED, ORANGE_INK, Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-13" / "slides"
TOPIC = "Week 13 · Statistical Inference"
GOLD_FILL = RGBColor(0xEB, 0xDD, 0xB0)
ORANGE_FILL = RGBColor(0xF3, 0xCF, 0xB2)
MAROON_FILL = RGBColor(0xD9, 0xB8, 0xBC)
PLAIN_FILL = RGBColor(0xF8, 0xF2, 0xE7)


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def region(f, a, b, n=80):
    """Points of the area under f from a to b."""
    return [(a, 0)] + [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)] + [(b, 0)]


def bell(m=0.0, s=1.0):
    return lambda x: math.exp(-(x - m) ** 2 / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


def whisker(a, b, y, color, half=0.12, width=4):
    """An interval from a to b at the height y, as paths for a "plot" element."""
    return [([(a, y), (b, y)], color, width), ([(a, y - half), (a, y + half)], color, width), ([(b, y - half), (b, y + half)], color, width)]


# ------------------------------------------------------------------ Lesson 13.1
def lesson_13_1():
    d = Deck(COURSE, "Confidence intervals", "Week 13 · Lesson 13.1")
    secs = ["From a number to a range", "The interval", "What 95% means", "Narrow or safe?"]

    d.title_slide("Confidence intervals", TOPIC, notes="""
[0:00–0:40] Welcome to Week 13. Last week, you learned that every sample gives a different answer. So if somebody asks you for the mean travel time and you say "21.3 minutes", you're almost certainly wrong. Maybe only a little, but wrong. This week, you learn to give an honest answer: a range, and how sure you are.""")

    d.outline(secs, notes="""
[0:40–0:55] Four parts: from one number to a range, the formula, what "95%" really means, and how to choose between a narrow interval and a safe one.""")

    d.frame("One number promises too much", [
        ("text", "You ask 100 random students. Their mean travel time is 21.3 minutes.", 23),
        ("table", ["Answer", "What it says"], [
            ["“The mean is 21.3 minutes.”", "almost certainly not exactly true"],
            ["“The mean is between 18.4 and 24.2 minutes.”", "says how precise you are"],
        ], [6.4, 5.6]),
        ("text", "The second answer is an **interval estimate**. Where do its two ends come from?", 23),
    ], section=secs[0], notes="""
[0:55–1:55] You ask 100 random students, and their mean is 21.3 minutes. Is the mean of all students exactly 21.3? No. Another sample would give another number.
A better answer is a range: between 18.4 and 24.2 minutes. This tells people two things: your result, and how precise it is. But where do 18.4 and 24.2 come from?""")

    f = bell(22, 1.5)
    d.frame("Turn the question around", [
        ("cols", [
            ("bullets", [
                "By the Central Limit Theorem, X̄ is nearly Normal around μ.",
                "In **95%** of all samples, X̄ is at most **1.96 · SE** away from μ.",
                "A distance has no direction. So in the same 95%, μ is at most 1.96 · SE away from X̄.",
            ], 22),
        ], [
            ("plot", 4.0, dict(x=(15.6, 28.4), y=(-0.16, 0.31), axes=False, polys=[(box(19.06, -0.13, 24.94, 0.28), PLAIN_FILL), (region(f, 19.06, 24.94), ORANGE_FILL)], curves=[(f, 16, 28, ORANGE_INK)],
                               paths=[([(16, 0), (28, 0)], MUTED, 1.5)] + whisker(20.2 - 2.94, 20.2 + 2.94, -0.085, MAROON, 0.016), dashes=[((22, -0.13), (22, 0.27))], points=[(20.2, -0.085, "", "above")],
                               labels=[(22, 0.293, "μ", ORANGE_INK), (22.8, 0.1, "95%", INK), (20.2, -0.04, "x̄", MAROON)], aspect=1.45)),
        ]),
        ("text", "The interval around x̄ reaches μ exactly when x̄ lies inside the light zone.", 22),
    ], section=secs[0], notes="""
[1:55–3:45] Here is the idea of the whole lesson. From Week 12, you know that the sample mean is nearly Normal, with its center at mu. In a Normal distribution, 95% of the values are within 1.96 standard deviations. The 2 in the 68-95-99.7 rule is this number, rounded.
So in 95% of all samples, X bar is at most 1.96 standard errors away from mu.
And now we turn it around. If you live 2 kilometers from the school, how far is the school from you? Also 2 kilometers. So if X bar is close to mu, then mu is close to X bar. Draw an interval around your sample mean, 1.96 standard errors to each side. In 95% of all samples, it reaches mu.""")

    d.frame("The confidence interval for a mean", [
        ("block", "block", "Random sample, known σ, and n is large or the population is Normal", [
            ("eq", r"\bar{x} \pm z^{*} \cdot \frac{\sigma}{\sqrt{n}}", "x̄ ± z* · σ/√n"),
        ], 21),
        ("table", ["Confidence level", "90%", "95%", "99%"], [["z∗", "1.645", "1.96", "2.576"]], [4.2, 2.6, 2.6, 2.6]),
        ("bullets", [
            "The part after ± is the **margin of error** E.",
            "For 95%, each tail has 2.5%. So Φ(1.96) = 0.975.",
        ], 22),
    ], section=secs[1], notes="""
[3:45–5:00] So here's the formula. Take the sample mean, plus or minus z star times the standard error. The number z star depends on how sure you want to be. For 95%, it's 1.96. For 90%, 1.645. For 99%, 2.576.
The part after the plus-minus sign is called the margin of error.
Where does 1.96 come from? The middle of the bell has 95%. The other 5% are split into two tails, 2.5% each. So the area to the left of z star is 97.5%.""")

    d.frame("Worked example: travel times", [
        ("text", "n = 100 students, x̄ = 21.3 minutes, and σ = 15 is known. Find the 95% interval.", 22),
        ("eq", r"\text{SE} = \frac{15}{\sqrt{100}} = 1.5", "SE = 1.5", 26),
        ("eq", r"E = 1.96 \cdot 1.5 = 2.94", "E = 2.94", 26),
        ("eq", r"21.3 - 2.94 = 18.36 \qquad 21.3 + 2.94 = 24.24", "18.36 to 24.24", 26),
        ("text", "You are 95% confident that the mean of **all** students is between 18.4 and 24.2 minutes.", 22),
    ], section=secs[1], notes="""
[5:00–6:05] Let's do it in three steps. First, the standard error: 15 divided by the square root of 100, that's 1.5. Second, the margin of error: 1.96 times 1.5 is 2.94. Third, go 2.94 to the left and 2.94 to the right of 21.3.
You get 18.36 to 24.24. You're 95% confident that the mean travel time of all students lies in this range.""")

    r = random.Random(29)
    ms = [r.gauss(22, 1.5) for _ in range(20)]
    d.frame("The method is right 95% of the time", [
        ("cols", [
            ("bullets", [
                "20 people take 20 samples and get 20 intervals.",
                "The intervals move. The mean μ stays where it is.",
                "In the long run, **95%** of the intervals contain μ, and 5% miss it.",
                "You have only one interval, and you cannot see if it is a good one.",
            ], 22),
        ], [
            ("plot", 4.6, dict(x=(14.5, 29.5), y=(-1.9, 21.4), axes=False, paths=[p for i, m in enumerate(ms) for p in whisker(m - 2.94, m + 2.94, i + 0.5, MAROON if abs(m - 22) <= 2.94 else ORANGE_INK, 0.2, 2.5 if abs(m - 22) <= 2.94 else 4)],
                               dashes=[((22, -0.3), (22, 20.3))], labels=[(22, -1.1, "μ = 22", ORANGE_INK)], aspect=1.25)),
        ]),
    ], section=secs[2], notes="""
[6:05–7:35] Now, what does "95% confident" mean? Imagine 20 people. Each one takes a random sample and draws an interval. You see all of them here. The dashed line is the true mean.
The intervals jump around, because the samples are different. The true mean doesn't move. Most intervals catch it. The orange one misses it.
In the long run, 95% of the intervals are good. But in real life, you're only one of these people. You have one interval, and you don't know its color. You only know that the method works 95% of the time.
On the lesson page, you can draw 40 intervals at once.""")

    d.frame("Three wrong ways to read it", [
        ("table", ["Do not say", "Why it is wrong"], [
            ["“95% of the students need 18.4 to 24.2 minutes.”", "The interval is about the mean, not about each student."],
            ["“95% of all sample means are in this interval.”", "Other samples have their own means and intervals."],
            ["“μ is in this interval with a probability of 95%.”", "μ is fixed. It is inside or it is not."],
        ], [5.6, 6.4]),
        ("text", "The 95% belong to the **method**, not to one finished interval.", 23),
    ], section=secs[2], notes="""
[7:35–8:55] Even experienced people get this wrong, so let's look at three mistakes.
First: "95% of the students need between 18 and 24 minutes." No! Many students live next door, and many live far away. The interval is about the mean.
Second: "95% of all sample means are in this interval." No. Every sample has its own interval.
Third, and this one sounds almost right: "the probability that mu is in this interval is 95%." But mu is a fixed number, and your interval is finished. Either it's inside or it isn't. The 95% belong to the method, before you take the sample.""")

    d.frame("Narrow or safe?", [
        ("cols", [
            ("table", ["Level", "E", "Interval"], [["90%", "2.47", "18.83 to 23.77"], ["95%", "2.94", "18.36 to 24.24"], ["99%", "3.86", "17.44 to 25.16"]], [1.5, 1.4, 3]),
            ("text", "The same data with SE = 1.5. If you want to be right more often, you need a wider range.", 21),
        ], [
            ("plot", 3.6, dict(x=(16, 28), y=(-0.8, 3.6), axes=False, paths=[([(16.4, 0), (27.6, 0)], MUTED, 1.5)] + whisker(18.83, 23.77, 2.9, GOLD) + whisker(18.36, 24.24, 1.9, MAROON) + whisker(17.44, 25.16, 0.9, INK), dashes=[((21.3, 0), (21.3, 3.3))],
                               labels=[(24.9, 2.9, "90%", ORANGE_INK), (25.4, 1.9, "95%", MAROON), (26.3, 0.9, "99%", INK), (21.3, -0.4, "21.3", INK), (18, -0.4, "18", INK), (24, -0.4, "24", INK)], aspect=1.45)),
        ]),
        ("text", "“Between 0 and 1,000 minutes” is always right, and useless.", 22),
    ], section=secs[3], notes="""
[8:55–10:05] You'd like a narrow interval, and you'd like to be very sure. But you can't have both for free.
Here are three levels for the same data. With 90%, the interval is narrow, but the method fails in 1 of 10 cases. With 99%, it almost never fails, but the interval is much wider.
You can always be right if you say "between 0 and 1,000 minutes". But nobody can use that.""")

    d.frame("Plan the sample size", [
        ("block", "block", "For a margin of error of at most E", [
            ("eq", r"n \ge \left(\frac{z^{*} \cdot \sigma}{E}\right)^2", "n ≥ (z* σ/E)²"),
        ], 21),
        ("block", "example", "A margin of 2 minutes, σ = 15, 95%", [
            ("eq", r"n \ge \left(\frac{1.96 \cdot 15}{2}\right)^2 = 14.7^2 = 216.09", "216.09"),
            "Round **up**: ask 217 students.",
        ], 21),
        ("text", "Half the margin needs four times the data.", 22),
    ], section=secs[3], notes="""
[10:05–11:15] There is a way to get a narrow and safe interval: more data. How much? Solve the margin of error for n.
You want a margin of 2 minutes. 1.96 times 15, divided by 2, is 14.7. Squared, that's 216.09. You can't ask 0.09 students, so round up: 217.
And remember the square root law from last week. If you want half the margin, you need four times as many students.""")

    d.frame("The interval knows only about chance", [
        ("block", "alert", "A narrow interval can be wrong", [
            "Ask 10,000 students in the dormitory next door. The interval is very narrow, around 10 minutes. The true mean is 22.",
        ], 22),
        ("bullets", [
            "The margin of error measures the error by **chance**.",
            "It knows nothing about **bias**. For that, you need a random sample.",
        ], 23),
    ], section=secs[3], notes="""
[11:15–12:05] One warning. The margin of error only knows about chance. Remember the dormitory from Lesson 12.1? If you ask 10,000 students there, you get a tiny interval around 10 minutes. It looks very precise. And it's completely wrong. No formula can repair a biased sample.""")

    d.frame("AI connection: is the chatbot fast enough?", [
        ("text", "Promise: less than 2.5 seconds on average. You measure x̄ = 2.3 seconds, with σ = 1.5.", 21),
        ("table", ["Answers n", "SE", "95% interval", "Is 2.5 inside?"], [
            ["100", "0.15", "2.01 to 2.59", "yes, so you cannot be sure"],
            ["400", "0.075", "2.15 to 2.45", "no, the promise fits the data"],
        ], [2.2, 1.8, 3.4, 4.6]),
        ("eq", r"2.3 \pm 1.96 \cdot \frac{1.5}{\sqrt{400}} = 2.3 \pm 0.147", "2.3 ± 0.147", 25),
        ("text", "The mean is the same. The interval tells you how much it is worth.", 22),
    ], notes="""
[12:05–13:30] An example from AI. The makers of a chatbot promise answers in less than 2.5 seconds on average. You measure a mean of 2.3 seconds. So the promise is true?
It depends. With 100 answers, the interval goes from 2.01 to 2.59. The number 2.5 is inside. So the true mean could be above 2.5, and you can't be sure.
With 400 answers, the interval goes from 2.15 to 2.45. Now the whole interval is below 2.5. The sample mean is the same in both cases. But the second one is worth much more.""")

    d.frame("An interval in Python", [
        ("cols", [
            ("bullets", [
                "**inv_cdf** goes from an area to a z-value.",
                "For the level 0.95, the area to the left is 0.975.",
                "Change the level, and you get another interval.",
            ], 22),
        ], [
            ("code", "from math import sqrt\nfrom statistics import NormalDist\n\nxbar, sigma, n = 21.3, 15, 100\nlevel = 0.95\nz = NormalDist().inv_cdf((1 + level) / 2)\nE = z * sigma / sqrt(n)\nprint(round(z, 2), round(E, 2))\nprint(round(xbar - E, 2), round(xbar + E, 2))", "1.96 2.94\n18.36 24.24"),
        ]),
    ], notes="""
[13:30–14:05] In Python, inv_cdf gives you z star. It's the opposite of cdf: you put in an area, and you get the z-value. The rest is the same three steps.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: the life of 64 batteries.",
        ], 20),
        ("bullets", [
            "Interval: estimate ± margin of error.",
            "95% of all such intervals contain μ. The 95% belong to the method.",
            "Higher level: wider. More data: narrower. Bias: not included.",
        ], 20),
    ], notes="""
[14:05–14:45] Your turn. Do the check questions, run the tutorial, and find the interval for 64 batteries.
In this lesson, we knew sigma. In real life, you almost never do. In the next lesson, we fix that.""")
    return d


# ------------------------------------------------------------------ Lesson 13.2
def lesson_13_2():
    d = Deck(COURSE, "Intervals for real data", "Week 13 · Lesson 13.2")
    secs = ["You do not know σ", "Small samples", "Proportions", "Compare two groups"]

    d.title_slide("Intervals for real data", TOPIC, notes="""
[0:00–0:35] In the last lesson, we said "sigma is known". But think about it: if you don't know the mean of a population, why would you know its standard deviation? In this lesson, we build intervals from data alone.""")

    d.outline(secs, notes="""
[0:35–0:50] Four parts: an unknown sigma, small samples, proportions, and the comparison of two groups.""")

    d.frame("Use s in the place of σ", [
        ("block", "block", "Mean, large sample (n ≥ 30, not extremely skewed)", [
            ("eq", r"\bar{x} \pm z^{*} \cdot \frac{s}{\sqrt{n}}", "x̄ ± z* · s/√n"),
        ], 21),
        ("block", "example", "144 users spend 35 minutes per day in an app, with s = 18", [
            ("eq", r"\text{SE} \approx \frac{18}{\sqrt{144}} = 1.5 \qquad E = 1.96 \cdot 1.5 = 2.94", "SE ≈ 1.5, E = 2.94"),
            "95% interval: 32.1 to 37.9 minutes",
        ], 21),
        ("text", "Every interval has the same form: **estimate ± z∗ · standard error**.", 22),
    ], section=secs[0], notes="""
[0:50–2:10] The solution is simple. You don't know sigma, so take s, the standard deviation of your sample. If the sample is large, s is close to sigma, and everything works as before.
Example: 144 users spend 35 minutes a day in an app, and s is 18. The standard error is about 1.5, and the margin is 2.94. So the mean of all users is between 32.1 and 37.9 minutes, with 95% confidence.
All intervals in this lesson look the same: an estimate, plus or minus z star times the standard error.""")

    def tden(k):
        c = math.gamma((k + 1) / 2) / math.gamma(k / 2) / math.sqrt(k * math.pi)
        return lambda x: c * (1 + x * x / k) ** (-(k + 1) / 2)

    t4, g = tden(4), bell()
    d.frame("Small samples need a larger number", [
        ("cols", [
            ("bullets", [
                "With 5 values, s is only a rough guess. Often it is too small.",
                "With 1.96, the interval is right in only about **88%** of the samples.",
                "The **t-distribution** has thicker tails. It gives a larger number t∗.",
            ], 22),
        ], [
            ("plot", 3.7, dict(x=(-5.3, 5.3), y=(-0.06, 0.44), axes=False, polys=[(region(t4, -5, -1.96), MAROON_FILL), (region(t4, 1.96, 5), MAROON_FILL)], curves=[(g, -5, 5, GOLD), (t4, -5, 5, MAROON)], paths=[([(-5.1, 0), (5.1, 0)], MUTED, 1.5)],
                               labels=[(-1.96, -0.03, "−1.96", INK), (1.96, -0.03, "1.96", INK), (3.1, 0.16, "t, n = 5", MAROON), (2.1, 0.33, "Normal", ORANGE_INK)], aspect=1.5)),
        ]),
        ("table", ["n", "5", "10", "20", "30", "100", "very large"], [["t∗ for 95%", "2.776", "2.262", "2.093", "2.045", "1.984", "1.96"]], [2.4, 1.5, 1.5, 1.5, 1.5, 1.5, 2.1]),
    ], section=secs[1], notes="""
[2:10–4:00] With small samples, there's a problem. If you have only 5 values, s is a rough guess. Sometimes it's much too small, and then your interval is too narrow. If you use 1.96, your "95%" interval is right only 88% of the time. That's a broken promise.
The solution is a larger number, called t star. It comes from the t-distribution. Look at the picture: the t curve has thicker tails than the Normal curve.
The table shows the numbers for 95%. For 5 values, 2.776. For 10 values, 2.262. When n grows, t star comes closer and closer to 1.96. That's why 1.96 is fine for large samples.""")

    d.frame("Worked example: five delivery times", [
        ("text", "4, 7, 5, 8 and 6 days, so x̄ = 6 and s ≈ 1.58. We assume a Normal population.", 22),
        ("eq", r"\text{SE} \approx \frac{1.58}{\sqrt{5}} \approx 0.707 \qquad E = 2.776 \cdot 0.707 \approx 1.96", "SE ≈ 0.707, E ≈ 1.96", 26),
        ("table", ["Number", "95% interval", ""], [
            ["t∗ = 2.776", "4.0 to 8.0 days", "right"],
            ["1.96", "4.6 to 7.4 days", "too narrow, promises too much"],
        ], [3, 4, 5]),
        ("text", "With so few values, the population must be approximately Normal.", 22),
    ], section=secs[1], notes="""
[4:00–5:25] You know these five deliveries from last week. The mean is 6 days, and s is about 1.58. The standard error is about 0.707.
Five values, so t star is 2.776. The margin is about 1.96 days. Careful, that's a coincidence! It has nothing to do with the number 1.96 from before.
The interval goes from 4 to 8 days. With the wrong number, you'd get 4.6 to 7.4. It looks more precise, but it isn't honest.
And one condition: with so few values, the population itself must be approximately Normal.""")

    d.frame("An interval for a proportion", [
        ("block", "block", "At least 10 successes and at least 10 failures", [
            ("eq", r"\hat{p} \pm z^{*} \cdot \sqrt{\frac{\hat{p}(1 - \hat{p})}{n}}", "p̂ ± z* · √(p̂(1 − p̂)/n)"),
        ], 21),
        ("block", "example", "A model answers 360 of 400 test questions right", [
            ("eq", r"\hat{p} = 0.9 \qquad \text{SE} \approx \sqrt{\frac{0.9 \cdot 0.1}{400}} = 0.015 \qquad E \approx 0.029", "p̂ = 0.9, SE ≈ 0.015, E ≈ 0.029"),
            "The accuracy on all future questions is between 87.1% and 92.9%.",
        ], 21),
    ], section=secs[2], notes="""
[5:25–6:50] Often you don't measure, you count. A proportion is a mean of zeros and ones, and you know its standard error from last week. So the formula is the same: estimate, plus or minus z star times the standard error.
A model answers 360 of 400 questions right. p hat is 0.9, the standard error is 0.015, and the margin is about 0.03. So the accuracy on all future questions is between 87 and 93 percent.
At the end of last week, I promised to turn this question around. Now it's done.""")

    d.frame("A quick check: 1/√n", [
        ("cols", [
            ("text", "The function p(1 − p) has its maximum **1/4** at p = 1/2. So for 95%:", 22),
            ("eq", r"E \le 1.96 \cdot \sqrt{\frac{1}{4n}} = \frac{0.98}{\sqrt{n}} < \frac{1}{\sqrt{n}}", "E < 1/√n", 24),
            ("table", ["n", "100", "400", "2,500", "10,000"], [["1/√n", "0.1", "0.05", "0.02", "0.01"]], [1.2, 1.1, 1.1, 1.2, 1.3]),
        ], [
            ("plot", 3.5, dict(x=(-0.16, 1.1), y=(-0.05, 0.31), axes=False, curves=[(lambda v: v * (1 - v), 0, 1, MAROON)], paths=[([(0, 0), (1.05, 0)], MUTED, 1.5), ([(0, 0), (0, 0.29)], MUTED, 1.5)], dashes=[((0.5, 0), (0.5, 0.25)), ((0, 0.25), (0.5, 0.25))], points=[(0.5, 0.25, "", "above")],
                               labels=[(0.5, -0.025, "0.5", INK), (1, -0.025, "1", INK), (-0.08, 0.25, "0.25", INK), (0.82, 0.24, "p(1 − p)", MAROON)], aspect=1.4)),
        ]),
        ("text", "A margin of 3 points needs (1.96/0.03)² · 1/4 ≈ 1067.1, so 1,068 people.", 22),
    ], section=secs[2], notes="""
[6:50–8:25] Here's a trick you can use every day. How large can the margin of a proportion be? The expression p times 1 minus p is a parabola. From Lesson 7.3, you know how to find its maximum: the derivative is 1 minus 2p, and it's zero at one half. The maximum is one quarter.
So the margin is never more than about 1 over the square root of n. A survey with 100 people: 10 points. With 400 people: 5 points. With 10,000 people: 1 point. No calculator needed.
It also explains why so many surveys ask about 1,000 people. That gives a margin of 3 percentage points.""")

    d.frame("When the formula fails", [
        ("block", "alert", "20 of 20 questions right", [
            ("eq", r"\hat{p} = 1 \qquad \text{SE} = \sqrt{\frac{1 \cdot 0}{20}} = 0", "p̂ = 1, SE = 0"),
            "“Between 100% and 100%” is nonsense. There are no failures, so the condition is broken.",
        ], 21),
        ("text", "A model with an accuracy of only 86% also gets 20 of 20 sometimes:", 22),
        ("eq", r"0.86^{20} \approx 0.049", "0.86²⁰ ≈ 0.049", 26),
        ("text", "A perfect score on a short test proves very little.", 22),
    ], section=secs[2], notes="""
[8:25–9:35] Always check the condition: at least 10 successes and 10 failures. What happens if you don't? A model answers 20 of 20 questions right. The formula says: the standard error is zero, so the accuracy is exactly 100%. That's nonsense!
What do we really know? A model with an accuracy of 86% gets 20 out of 20 with a probability of about 5%. That's rare, but it happens. So even 86% fits this perfect score.""")

    d.frame("The difference of two groups", [
        ("block", "block", "Two independent samples: the variances add up", [
            ("eq", r"(\hat{p}_B - \hat{p}_A) \pm z^{*} \cdot \sqrt{\text{SE}_A^2 + \text{SE}_B^2}", "(p̂B − p̂A) ± z* · √(SE_A² + SE_B²)"),
        ], 21),
        ("bullets", [
            "**0 is inside** the interval: “no difference” fits the data.",
            "**0 is outside**: there is evidence for a real difference.",
            "For two means, use x̄ in the place of p̂.",
        ], 23),
    ], section=secs[3], notes="""
[9:35–10:45] Very often, you want to compare. Is B better than A? Then don't look at two separate intervals. Build one interval for the difference.
The estimate is the difference of the two proportions. The samples are independent, so the variances add up, as in Lesson 11.2.
Then look for one number: zero. If zero is inside, then "no difference" fits your data. If zero is outside, you have evidence for a real difference.""")

    d.frame("AI connection: is model B better?", [
        ("text", "Model A gets 85%, and model B gets 87%.", 22),
        ("cols", [
            ("table", ["Questions each", "95% interval for B − A"], [["200", "−0.048 to 0.088"], ["20,000", "0.013 to 0.027"]], [2.7, 3.4]),
            ("bullets", ["200 questions: the data do not decide.", "20,000 questions: B is better."], 22),
        ], [
            ("plot", 2.9, dict(x=(-0.075, 0.115), y=(-0.9, 2.8), axes=False, paths=[([(-0.07, 0), (0.11, 0)], MUTED, 1.5)] + whisker(-0.048, 0.088, 2, ORANGE_INK) + whisker(0.0132, 0.0268, 1, MAROON), dashes=[((0, 0), (0, 2.6))], points=[(0.02, 2, "", "above"), (0.02, 1, "", "above")],
                               labels=[(0, -0.45, "0", INK), (0.09, -0.45, "0.09", INK), (-0.05, -0.45, "−0.05", INK), (-0.045, 2.5, "200", ORANGE_INK), (0.06, 1, "20,000", MAROON)], aspect=1.8)),
        ]),
        ("text", "When you see a ranking of AI models, look for the intervals.", 23),
    ], notes="""
[10:45–12:20] In Lesson 12.2, we had two models. A got 85% and B got 87%. Is B better?
With 200 questions each, the interval for the difference goes from minus 5 to plus 9 points. B could be much better, or clearly worse. The data don't decide.
With 20,000 questions each, the same two scores give an interval from 1.3 to 2.7 points. Now zero is outside, and B really is better.
So when you see a ranking of AI models, ask: where are the intervals? Very often, the first five places are not really different.""")

    d.frame("A score and its interval in Python", [
        ("cols", [
            ("bullets", [
                "All three scores are 90%.",
                "The interval shows how much each one is worth.",
                "The first line has only 4 failures, so do not trust it.",
            ], 22),
        ], [
            ("code", "from math import sqrt\n\ndef interval(right, n):\n    p = right / n\n    E = 1.96 * sqrt(p * (1 - p) / n)\n    return round(p - E, 3), round(p + E, 3)\n\nfor right, n in [(36, 40), (360, 400), (3600, 4000)]:\n    print(n, interval(right, n))", "40 (0.807, 0.993)\n400 (0.871, 0.929)\n4000 (0.891, 0.909)"),
        ]),
    ], notes="""
[12:20–13:00] In Python, it's a short function. All three scores are 90%, but the intervals are very different. And the first line breaks the condition, because there are only 4 failures.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: who turns on notifications?",
        ], 20),
        ("bullets", [
            "Unknown σ: use s. Small sample: use t∗.",
            "Proportions: 10 successes and 10 failures. Quick check: 1/√n.",
            "Compare two groups with one interval for the difference. Look for 0.",
        ], 20),
    ], notes="""
[13:00–13:40] Your turn. Do the check questions, run the tutorial, and find out how many users turn on notifications.
An interval answers the question "how much?". In the next lesson, we ask a yes-or-no question: is this a real change, or just chance?""")
    return d


# ------------------------------------------------------------------ Lesson 13.3
def lesson_13_3():
    d = Deck(COURSE, "Hypothesis tests and p-values", "Week 13 · Lesson 13.3")
    secs = ["Two hypotheses", "The p-value", "The five steps", "Read it correctly"]

    d.title_slide("Hypothesis tests and p-values", TOPIC, notes="""
[0:00–0:40] For years, students needed 22 minutes to get to school. Then the city opens a new bus line. You ask 100 students, and now the mean is 18.7 minutes. Is that the bus? Or is it just luck with your sample? In this lesson, you learn how to decide.""")

    d.outline(secs, notes="""
[0:40–0:55] Four parts: the two hypotheses, the p-value, the five steps of a test, and how to read the result correctly.""")

    d.frame("Chance or a real change?", [
        ("text", "Before the bus: μ = 22 minutes. Now, 100 random students need 18.7 minutes on average.", 22),
        ("bullets", [
            "Even if nothing has changed, a sample mean is almost never exactly 22.",
            "So ask: **if nothing has changed, how surprising is 18.7?**",
        ], 23),
        ("block", "example", "Like a trial in court", [
            "At first, the judge assumes that the person is innocent. Only strong evidence changes that.",
        ], 22),
    ], section=secs[0], notes="""
[0:55–2:10] The new mean is lower. But that alone proves nothing. Even without a bus, your sample mean would never be exactly 22.
So we ask a better question. Suppose that nothing has changed. How surprising would 18.7 be? If it's very surprising, then maybe something did change.
It's like a trial in court. The judge starts with "innocent". Then the judge looks at the evidence. Only if the evidence is strong enough, the answer changes to "guilty".""")

    d.frame("The two hypotheses", [
        ("table", ["", "It says", "Bus line"], [
            ["null hypothesis H₀", "nothing special: no change, no difference", "μ = 22"],
            ["alternative hypothesis H₁", "what you suspect instead", "μ ≠ 22"],
        ], [3.8, 5.4, 2.8]),
        ("bullets", [
            "Both are statements about the **population**, never about x̄.",
            "H₀ contains the sign =.",
            "Assume that H₀ is true. Then check how well the data fit.",
        ], 22),
    ], section=secs[0], notes="""
[2:10–3:25] Every test has two hypotheses. The null hypothesis, H zero, says that nothing special is going on. Here: mu is still 22. The alternative, H one, is what you suspect: mu is not 22.
Both are about the population. You never write a hypothesis about x bar, because you know x bar already.
Then you play a game: you pretend that H zero is true, and you see how well the data fit.""")

    f = bell()
    d.frame("Measure the surprise", [
        ("cols", [
            ("block", "block", "Test statistic", [
                ("eq", r"z = \frac{\bar{x} - \mu_0}{\sigma / \sqrt{n}}", "z = (x̄ − μ₀)/(σ/√n)"),
                "How many standard errors is the result away from μ₀?",
            ], 21),
            ("eq", r"z = \frac{18.7 - 22}{15 / \sqrt{100}} = \frac{-3.3}{1.5} = -2.2", "z = −2.2", 24),
        ], [
            ("plot", 3.7, dict(x=(-3.9, 3.9), y=(-0.07, 0.45), axes=False, polys=[(region(f, -3.7, -2.2), MAROON), (region(f, 2.2, 3.7), MAROON), (region(f, -2.2, 2.2), ORANGE_FILL)], curves=[(f, -3.7, 3.7, ORANGE_INK)], paths=[([(-3.8, 0), (3.8, 0)], MUTED, 1.5)], dashes=[((-2.2, 0), (-2.2, 0.2)), ((2.2, 0), (2.2, 0.2))],
                               labels=[(-2.2, -0.035, "−2.2", MAROON), (2.2, -0.035, "2.2", INK), (0, -0.035, "0", INK), (-2.75, 0.24, "your result", MAROON), (2.75, 0.24, "just as far", INK)], aspect=1.5)),
        ]),
    ], section=secs[1], notes="""
[3:25–4:55] How do we measure the surprise? With the z-score. Take the difference between your result and the value in H zero, and divide by the standard error. So z tells you how many standard errors you're away.
For the bus line: 18.7 minus 22 is minus 3.3. Divide by 1.5, and you get minus 2.2.
In the picture, you see the world where nothing has changed. Your result is far out on the left. And because H one says "not equal", a result just as far out on the right would be equally surprising.""")

    d.frame("The p-value", [
        ("block", "block", "Definition", [
            "The p-value is the probability, **if H₀ is true**, of a result at least as extreme as yours.",
        ], 22),
        ("table", ["Alternative", "Extreme means", "p-value"], [
            ["H₁: μ ≠ μ₀ (two-sided)", "far away on both sides", "2 · (1 − Φ(|z|))"],
            ["H₁: μ > μ₀ (one-sided)", "far to the right", "1 − Φ(z)"],
            ["H₁: μ < μ₀ (one-sided)", "far to the left", "Φ(z)"],
        ], [4.4, 4.2, 3.4]),
        ("text", "Small p-value: such data would be rare if H₀ were true. This speaks **against H₀**.", 22),
    ], section=secs[1], notes="""
[4:55–6:20] And now the famous p-value. It's the probability, if H zero is true, of a result at least as extreme as yours. Please read this sentence twice. The most important words are "if H zero is true".
What counts as extreme depends on H one. For "not equal", look at both tails. For "greater", only the right tail. For "less", only the left tail.
If the p-value is small, then your data would be very unusual in a world where nothing has changed. That speaks against H zero.""")

    d.frame("How small is small enough?", [
        ("text", "Choose a limit **before** you look at the data: the significance level α, usually 0.05.", 22),
        ("table", ["p-value", "Decision", "In words"], [
            ["at most α", "reject H₀", "the result is statistically significant"],
            ["larger than α", "do not reject H₀", "not enough evidence"],
        ], [3, 3.6, 5.4]),
        ("text", "Use a one-sided test only if you cared about one direction **before** you saw the data. If you are not sure, use two sides.", 22),
    ], section=secs[1], notes="""
[6:20–7:25] How small must it be? You choose a limit, called alpha. Most people take 0.05. And you must choose it before you look at the data. Otherwise you could always find a limit that gives you the answer you want.
If the p-value is at most alpha, you reject H zero. If not, you do not reject it. Notice the words: we never say "accept H zero".
The same is true for one-sided tests. Choose the side before you see the data, or take both sides.""")

    d.frame("Five steps: the bus line", [
        ("table", ["Step", "Bus line"], [
            ["1. Hypotheses and α", "H₀: μ = 22, H₁: μ ≠ 22, α = 0.05"],
            ["2. Data", "n = 100, x̄ = 18.7, σ = 15"],
            ["3. Test statistic", "z = (18.7 − 22)/1.5 = −2.2"],
            ["4. p-value", "2 · (1 − 0.9861) ≈ 0.028"],
            ["5. Decision", "0.028 ≤ 0.05, so reject H₀"],
        ], [4, 8]),
        ("text", "The data show that the mean travel time has changed.", 23),
    ], section=secs[2], notes="""
[7:25–8:45] Every test has the same five steps. One: the hypotheses and alpha. Two: the data. Three: the test statistic, minus 2.2. Four: the p-value. Phi of 2.2 is 0.9861. One tail is 0.0139, and two tails are about 0.028. Five: the decision. 0.028 is less than 0.05, so reject H zero.
In words: if nothing had changed, only about 3 of 100 samples would be this far away from 22. So we believe that the travel time has changed.""")

    d.frame("A claim about a proportion", [
        ("text", "“Our model is right 90% of the time.” You test 400 questions, and 346 are right: p̂ = 0.865.", 21),
        ("block", "block", "Use p₀ in the standard error, because you assume H₀", [
            ("eq", r"z = \frac{\hat{p} - p_0}{\sqrt{\frac{p_0(1 - p_0)}{n}}}", "z = (p̂ − p₀)/√(p₀(1 − p₀)/n)"),
        ], 21),
        ("eq", r"\text{SE} = \sqrt{\frac{0.9 \cdot 0.1}{400}} = 0.015 \qquad z = \frac{0.865 - 0.9}{0.015} \approx -2.33", "SE = 0.015, z ≈ −2.33", 24),
        ("text", "Two-sided p-value: about 0.020. **Reject H₀**: the data do not fit 90%.", 22),
    ], section=secs[2], notes="""
[8:45–10:10] The same steps work for proportions. A company says that its model is right 90% of the time. You test it with 400 questions, and 346 answers are right. That's 86.5%. Is the claim wrong, or did the model have a bad day?
H zero: p is 0.9. In the standard error, use 0.9 and not 0.865, because we pretend that H zero is true. You get 0.015. So z is about minus 2.33, and the two-sided p-value is about 0.02. Reject H zero. The data don't fit the claim.""")

    d.frame("A test and an interval tell the same story", [
        ("block", "block", "Mean with known σ, two-sided test with α = 0.05", [
            "The test rejects H₀: μ = μ₀ exactly when μ₀ lies **outside** the 95% interval.",
        ], 21),
        ("plot", 1.9, dict(x=(14, 24), y=(-0.9, 1.5), axes=False, paths=[([(14.3, 0), (23.7, 0)], MUTED, 1.5)] + whisker(15.76, 21.64, 0.6, MAROON, 0.18), points=[(18.7, 0.6, "", "above"), (22, 0, "", "above")], labels=[(18.7, 1.15, "18.7 ± 2.94", MAROON), (15.76, -0.45, "15.76", INK), (21.4, -0.45, "21.64", INK), (22.3, 0.5, "22", ORANGE_INK)], aspect=4.4)),
        ("text", "22 is outside, and the test rejects it. The interval also shows **how large** the change may be. Report both.", 22),
    ], section=secs[2], notes="""
[10:10–11:15] You already know another way to answer this question: the confidence interval. For the bus line, it's 18.7 plus or minus 2.94, so from 15.76 to 21.64. The old value 22 is outside. And the test says: reject. That's always the same decision, because both use the same 1.96 standard errors.
But the interval tells you more. It says that the new mean is somewhere between 16 and 21.6 minutes. So always report the interval, too.""")

    d.frame("What a p-value is not", [
        ("table", ["Wrong", "Right"], [
            ["“H₀ is true with a probability of 2.8%.”", "The p-value is computed in a world where H₀ is true."],
            ["“The p-value is large, so H₀ is proved.”", "Not guilty is not the same as proved innocent."],
            ["“Significant means important.”", "With a million students, 3 seconds are significant."],
        ], [5.6, 6.4]),
        ("text", "P(data | H₀) is not P(H₀ | data). You know this mistake from Lesson 10.4.", 22),
    ], section=secs[3], notes="""
[11:15–12:55] Now three famous mistakes.
First: "the probability that H zero is true is 2.8%." No. We computed the p-value in a world where H zero is true. It's the probability of the data, given the hypothesis. Not the probability of the hypothesis, given the data. Remember Bayes in Lesson 10.4? Those two can be very different.
Second: "the p-value is large, so nothing has changed." No. Maybe your sample was just too small.
Third: "significant means important." No. If you ask a million students, a change of 3 seconds gives a tiny p-value. But who cares about 3 seconds?""")

    d.frame("AI connection: an A/B test", [
        ("text", "Model A: 170 of 200 right. Model B: 174 of 200. Under H₀ there is one common p:", 21),
        ("eq", r"\hat{p} = \frac{344}{400} = 0.86 \qquad \text{SE} = \sqrt{0.86 \cdot 0.14 \cdot \left(\frac{1}{200} + \frac{1}{200}\right)} \approx 0.035", "p̂ = 0.86, SE ≈ 0.035", 23),
        ("eq", r"z = \frac{0.87 - 0.85}{0.035} \approx 0.58", "z ≈ 0.58", 23),
        ("table", ["Cases each", "z", "p-value", "Decision"], [["200", "0.58", "0.56", "do not reject H₀"], ["20,000", "5.8", "0.00000001", "reject H₀"]], [2.6, 2, 3, 4.4]),
    ], notes="""
[12:55–14:35] Companies do this every day. Half of the users get the old model A, the other half get the new model B. Then they compare.
H zero says: both are equally good. Then there's only one common proportion, and we estimate it from all data together: 344 of 400, that's 0.86. The standard error of the difference is about 0.035. The difference is only 0.02, so z is about 0.58. The p-value is 0.56. If both models were the same, you'd see a difference like this more than half of the time. There's no evidence that B is better.
With 20,000 users each and the same scores, the p-value is about one in a hundred million. That's strong evidence.""")

    d.frame("A test in Python", [
        ("cols", [
            ("bullets", [
                "One line for z, and one line for the p-value.",
                "The simulation needs no formula: draw samples from the world of H₀, and count.",
                "Both give about 0.028.",
            ], 22),
        ], [
            ("code", "import numpy as np\nfrom statistics import NormalDist\n\nz = (18.7 - 22) / (15 / np.sqrt(100))\nprint(round(2 * (1 - NormalDist().cdf(abs(z))), 3))\n\nrng = np.random.default_rng(3)\nmeans = rng.normal(22, 1.5, size=1000000)\nprint(round(np.mean(np.abs(means - 22) >= 3.3), 3))", "0.028\n0.028"),
        ]),
    ], notes="""
[14:35–15:10] In Python, you can do it in two ways. With the formula, or with a simulation: build a world where H zero is true, take a million sample means, and count how many are at least as extreme as yours. The result is the same.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: did the redesign of a course work?",
        ], 20),
        ("bullets", [
            "Assume H₀, measure the distance in standard errors, and find the p-value.",
            "p-value at most α: reject H₀. Otherwise: not enough evidence.",
            "The p-value is not the probability of H₀.",
        ], 20),
    ], notes="""
[15:10–15:50] Your turn. Do the check questions, run the tutorial, and find out if a new course design has changed the completion rate.
A test can be wrong, of course. In the last lesson of this week, we look at the two ways to be wrong.""")
    return d


# ------------------------------------------------------------------ Lesson 13.4
def lesson_13_4():
    d = Deck(COURSE, "Errors and power", "Week 13 · Lesson 13.4")
    secs = ["Two ways to be wrong", "Compute both errors", "Get more power", "Many tests"]

    d.title_slide("Errors and power", TOPIC, notes="""
[0:00–0:35] You make toast, it burns a little, and the smoke alarm goes off. No fire, just toast. That's annoying. But what if there's a fire, and the alarm stays silent? That's much worse. A hypothesis test is an alarm, too, and it can make the same two mistakes.""")

    d.outline(secs, notes="""
[0:35–0:50] Four parts: the two types of errors, how to compute them, how to make a test stronger, and what happens if you do many tests.""")

    d.frame("Type I and type II errors", [
        ("table", ["", "H₀ is true (no fire)", "H₀ is false (fire)"], [
            ["reject H₀ (alarm)", "**type I error:** false alarm", "right"],
            ["do not reject H₀ (silent)", "right", "**type II error:** missed"],
        ], [3.8, 4.1, 4.1]),
        ("bullets", [
            "**α** is the probability of a type I error, if H₀ is true.",
            "**β** is the probability of a type II error, if H₀ is false.",
            "**Power** = 1 − β: the probability to notice a real effect.",
        ], 22),
    ], section=secs[0], notes="""
[0:50–2:25] H zero is "there's no fire". If you reject it although it's true, that's a type I error: a false alarm. If you don't reject it although it's false, that's a type II error: you missed the fire.
The probability of a false alarm is alpha. Yes, the same alpha as in the last lesson, the significance level. The probability of a miss is called beta.
And 1 minus beta has a nice name: power. It's the probability that your test finds something that's really there.""")

    d.frame("You choose the false alarm rate", [
        ("block", "block", "Theorem", [
            "If H₀ is true and you reject whenever the p-value is at most α, you make a type I error with the probability **α**.",
        ], 22),
        ("bullets", [
            "Why? The p-value is at most α exactly when z falls into a tail with the area α.",
            "With α = 0.05, 1 of 20 tests of a true H₀ gives a false alarm.",
            "You never know **if** you made an error. You know how often the method makes one.",
        ], 22),
    ], section=secs[0], notes="""
[2:25–3:35] This is what alpha really means. If you always use 0.05, then in 1 of 20 cases where nothing is going on, you'll still say "I found something!"
Why? The p-value is at most 0.05 exactly when z lands in a tail with an area of 5%. And if H zero is true, that happens 5% of the time.
So you decide how many false alarms you accept. But you never know if this particular result is one of them.""")

    se = 0.15
    a, b = bell(2, se), bell(2.45, se)

    def bells(limit, h0, h1, top):
        return dict(x=(1.45, 3.0), y=(-0.16 * top, 1.22 * top), axes=False, polys=[(region(h1, 1.55, limit), GOLD_FILL), (region(h0, limit, 2.75), MAROON)], curves=[(h0, 1.5, 2.95, MAROON), (h1, 1.5, 2.95, GOLD)],
                    paths=[([(1.5, 0), (2.95, 0)], MUTED, 1.5)], dashes=[((limit, 0), (limit, 1.08 * top))], labels=[(limit, 1.15 * top, "limit", INK), (2, -0.08 * top, "2", INK), (2.45, -0.08 * top, "2.45", INK), (1.72, 0.8 * top, "H₀", MAROON), (2.76, 0.8 * top, "problem", ORANGE_INK)], aspect=1.55)
    top = a(2)
    d.frame("The alarm of the chatbot", [
        ("cols", [
            ("text", "Healthy: μ = 2 seconds, SE = 0.15. The alarm rings above **2.3** seconds.", 21),
            ("eq", r"\alpha = 1 - \Phi\left(\frac{2.3 - 2}{0.15}\right) = 1 - \Phi(2) \approx 0.023", "α ≈ 0.023", 21),
            ("text", "A problem raises the mean to 2.45 seconds:", 21),
            ("eq", r"\beta = \Phi\left(\frac{2.3 - 2.45}{0.15}\right) = \Phi(-1) \approx 0.159", "β ≈ 0.159", 21),
            ("text", "Power: 1 − 0.159 = **0.841**", 22),
        ], [
            ("plot", 3.9, bells(2.3, a, b, top)),
        ]),
    ], section=secs[1], notes="""
[3:35–5:30] Let's compute both errors. You know the chatbot from last week. A healthy one needs 2 seconds on average. With 100 answers, the standard error is 0.15. The alarm rings if the mean is above 2.3 seconds.
False alarm: the chatbot is healthy, but the mean is above 2.3. That's 2 standard errors, so alpha is about 0.023. In the picture, it's the small dark area.
Now suppose there's a problem, and the true mean is 2.45. The alarm stays silent if the mean is below 2.3. That's 1 standard error below 2.45, so beta is about 0.159. That's the gold area.
The power is 0.841. The alarm finds this problem in 84% of the cases.""")

    d.frame("One error for the other", [
        ("cols", [
            ("plot", 3.0, bells(2.45, a, b, top)),
            ("text", "Limit 2.45: α ≈ 0.001, but β = 0.5", 21),
        ], [
            ("plot", 3.0, bells(2.15, a, b, top)),
            ("text", "Limit 2.15: β ≈ 0.023, but α ≈ 0.159", 21),
        ]),
        ("text", "If you move the limit, one error gets smaller and the other one larger.", 23),
    ], section=secs[1], notes="""
[5:30–6:40] Can we do better by moving the limit? On the left, the limit is 2.45, the one from last week. Now false alarms are very rare. But the alarm misses every second problem.
On the right, the limit is 2.15. Now it misses almost nothing. But it gives a false alarm in 16% of the cases, and soon nobody listens anymore.
With the same data, you can only trade one error for the other. On the lesson page, you can move the limit yourself.""")

    a4, b4 = bell(2, 0.075), bell(2.45, 0.075)
    d.frame("More data makes both errors smaller", [
        ("cols", [
            ("text", "n = 400, so SE = 0.075. Put the limit at 2.15:", 21),
            ("eq", r"\alpha = 1 - \Phi(2) \approx 0.023", "α ≈ 0.023", 23),
            ("eq", r"\beta = \Phi(-4) \approx 0.00003", "β ≈ 0.00003", 23),
            ("text", "More power comes from:", 21),
            ("bullets", ["more data, a larger effect, less spread σ", "a larger α (but more false alarms)"], 21),
        ], [
            ("plot", 3.9, bells(2.15, a4, b4, a4(2))),
        ]),
    ], section=secs[2], notes="""
[6:40–7:55] The real solution is more data. With 400 answers instead of 100, the standard error is half as large. Both bells get narrow, and they separate. Now the limit 2.15 gives the same false alarm rate as before, but it misses almost nothing: 3 of 100,000.
In general, a test has more power if you have more data, if the effect is larger, if the values vary less, or if you accept more false alarms.""")

    d.frame("How much data do you need?", [
        ("block", "block", "Right-sided test, effect of size δ, power 1 − β", [
            ("eq", r"n \ge \left(\frac{(z_{\alpha} + z_{\beta}) \cdot \sigma}{\delta}\right)^2", "n ≥ ((z_α + z_β) σ/δ)²"),
        ], 21),
        ("block", "example", "Notice 0.3 seconds with α = 0.05 and a power of 80%, σ = 1.5", [
            ("eq", r"n \ge \left(\frac{(1.645 + 0.842) \cdot 1.5}{0.3}\right)^2 \approx 154.6", "154.6"),
            "Measure 155 answers. For 0.15 seconds, you need 619.",
        ], 21),
        ("text", "Do this **before** you collect data.", 22),
    ], section=secs[2], notes="""
[7:55–9:20] So how much data is enough? Say what effect you want to notice, and how sure you want to be. For alpha equal to 0.05, z alpha is 1.645. For a power of 80%, z beta is 0.842.
You want to notice if the chatbot becomes 0.3 seconds slower. Put in the numbers: 154.6, so 155 answers. If you want to notice half of that effect, you need four times as many: 619.
Do this before you start. If your test has too little power, you'll probably find nothing, even if there's something to find.""")

    d.frame("Which error is worse?", [
        ("table", ["Test", "Type I error", "Type II error", "Worse"], [
            ["Is there a fire?", "alarm without a fire", "fire without an alarm", "type II"],
            ["Is this mail spam?", "a good mail is thrown away", "spam in the inbox", "type I"],
            ["Is the new model better?", "you switch for nothing", "you keep the weaker one", "it depends"],
        ], [3.2, 3.7, 3.5, 1.6]),
        ("bullets", [
            "False alarms are expensive: choose a **smaller α**.",
            "Misses are dangerous: choose a **larger α** or collect more data.",
        ], 22),
    ], section=secs[2], notes="""
[9:20–10:25] Which error is worse? That's not a question for mathematics. It depends on what happens next. For a smoke alarm, missing a fire is much worse. For a spam filter, H zero is "this is a good mail". Here a type I error is worse: an important mail is gone, and you don't even know it.
So 0.05 is not a law of nature. Think about the cost, and then choose alpha.""")

    d.frame("Twenty useless ideas", [
        ("text", "You test 20 ideas. **None** of them has any effect. Each test uses α = 0.05.", 22),
        ("eq", r"P(\text{at least one false alarm}) = 1 - 0.95^{20} \approx 0.64", "1 − 0.95²⁰ ≈ 0.64", 27),
        ("block", "block", "Bonferroni correction for m tests", [
            ("eq", r"\text{reject only if} \quad \text{p-value} \le \frac{\alpha}{m} \qquad \frac{0.05}{20} = 0.0025", "p-value ≤ α/m, here 0.0025"),
            "Then the probability of any false alarm is at most m · α/m = α.",
        ], 21),
    ], section=secs[3], notes="""
[10:25–12:00] Now a trap that catches many people. You have 20 ideas to improve your app, and you test all of them. In truth, none of them does anything. How likely is it that at least one test says "significant"?
Each test stays quiet with a probability of 0.95. All 20 stay quiet with 0.95 to the twentieth, about 0.36. So with a probability of 64%, you'll celebrate a useless idea!
The Bonferroni correction fixes this. Divide alpha by the number of tests. For 20 tests, reject only if the p-value is at most 0.0025. The price is less power. But your discoveries are worth more.""")

    d.frame("Rules for honest tests", [
        ("bullets", [
            "Write down H₀, H₁, α and n **before** you look at the data.",
            "Do not stop as soon as the p-value falls below 0.05.",
            "Report **all** tests, not only the significant ones.",
            "Add a confidence interval, so that everybody sees the size of the effect.",
        ], 25),
    ], section=secs[3], notes="""
[12:00–12:55] So here are four rules. Decide everything before you see the data. Don't check the p-value every day and stop when you like it. If you look often enough, chance will give you a small p-value sooner or later. Report all tests, also the boring ones. And add a confidence interval, so people can see if the effect is large or tiny.""")

    d.frame("AI connection: the best of 20 models", [
        ("text", "20 versions of a model, all with the true accuracy 0.80. Each one gets 400 questions.", 22),
        ("eq", r"\text{SE} = \sqrt{\frac{0.8 \cdot 0.2}{400}} = 0.02", "SE = 0.02", 25),
        ("table", ["", "Average score"], [
            ["the best of the 20 versions", "about 0.837"],
            ["the same version on new questions", "about 0.80"],
        ], [6.6, 4]),
        ("text", "Choose the best version with one set of questions. Then measure it again on **new** questions.", 22),
    ], notes="""
[12:55–14:25] This is very important in AI. A team trains 20 versions of a model. In truth, all of them have an accuracy of 80%. They test each one with 400 questions and report the best. On average, the best score is almost 84%. It looks like progress, but it's just the luckiest of 20.
The solution is simple. Use one set of questions to choose the best version. Then take new questions that nobody has seen, and measure again. The second score is honest.""")

    d.frame("Both errors in Python", [
        ("cols", [
            ("bullets", [
                "**α:** the area of the healthy bell above the limit.",
                "**β:** the area of the problem bell below the limit.",
                "Only more data makes both small.",
            ], 22),
        ], [
            ("code", "from math import sqrt\nfrom statistics import NormalDist\n\ncases = [(2.3, 100), (2.45, 100), (2.15, 400)]\nfor limit, n in cases:\n    se = 1.5 / sqrt(n)\n    alpha = 1 - NormalDist(2, se).cdf(limit)\n    beta = NormalDist(2.45, se).cdf(limit)\n    print(limit, n, round(alpha, 3), round(beta, 3))", "2.3 100 0.023 0.159\n2.45 100 0.001 0.5\n2.15 400 0.023 0.0"),
        ]),
    ], notes="""
[14:25–15:00] In Python, both errors are areas under a bell. Alpha comes from the healthy bell, beta from the problem bell. The three lines are the three alarms from this lesson.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: an alarm for a slow website.",
        ], 20),
        ("bullets", [
            "Type I: false alarm (α). Type II: missed effect (β). Power = 1 − β.",
            "More data makes both errors smaller.",
            "Many tests: use a stricter limit, and test the winner again.",
        ], 20),
    ], notes="""
[15:00–15:45] Your turn. Do the check questions, run the tutorial, and build an alarm for a slow website.
And that's the end of our statistics topic. You can now take a sample, estimate a parameter, say how sure you are, and decide if a difference is real. Take the practice quiz. Next week, we start with numerical methods. See you then!""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]  # for example 13-2, to rebuild one deck
    for key, build, name in [("13-1", lesson_13_1, "week13-lesson13-1-confidence-intervals.pptx"),
                             ("13-2", lesson_13_2, "week13-lesson13-2-intervals-for-real-data.pptx"),
                             ("13-3", lesson_13_3, "week13-lesson13-3-hypothesis-tests.pptx"),
                             ("13-4", lesson_13_4, "week13-lesson13-4-errors-and-power.pptx")]:
        if only and key not in only:
            continue
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
