"""Build the four Week 12 lesson decks (Topic 6, part 1: samples, sampling variability, Law of Large Numbers, Central Limit Theorem).

    python tools/slides/build_week12.py

Writes weeks/week-12/slides/*.pptx. Speaker notes are the recording script,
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
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-12" / "slides"
TOPIC = "Week 12 · Statistical Inference"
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


def crowd(x):
    """Density of the travel times: 60% live near (10 minutes), 40% far away (40 minutes)."""
    return 0.6 * bell(10, 3)(x) + 0.4 * bell(40, 6)(x)


# ------------------------------------------------------------------ Lesson 12.1
def lesson_12_1():
    d = Deck(COURSE, "Populations and samples", "Week 12 · Lesson 12.1")
    secs = ["Population and sample", "Compute the statistics", "Choose at random", "Bias"]

    d.title_slide("Populations and samples", TOPIC, notes="""
[0:00–0:40] Welcome to Week 12, and to a new topic: statistics. You cook a big pot of soup. Is there enough salt? You don't eat the whole pot. You stir, you take one spoon, and you decide. That's statistics. You look at a small part, and you learn something about the whole.""")

    d.outline(secs, notes="""
[0:40–0:55] Four parts: what a population and a sample are, what we compute from a sample, how to choose it, and what can go wrong.""")

    d.frame("Learn about many from a few", [
        ("table", ["Question", "Population", "Sample"], [
            ["How long do students travel?", "all students of the school", "50 students you ask"],
            ["Are the chips good?", "all chips a factory makes", "200 chips you test"],
            ["How often is a model right?", "all photos it will ever see", "1,000 test photos"],
        ], [4.2, 4.2, 3.6]),
        ("bullets", [
            "**Population:** the whole group you want to know about.",
            "**Sample:** the part that you really look at. Its size is n.",
        ], 22),
    ], section=secs[0], notes="""
[0:55–2:20] The population is the whole group you want to know about. The sample is the part you really look at. We call its size n.
For the first question, the population is all students of the school, and the sample is the 50 students you ask. A factory can't test every chip, so it tests 200.
Look at the last row. A model will see millions of photos in the future. They don't exist yet! So you can never check the whole population. You have to learn from a sample.""")

    d.frame("Parameter and statistic", [
        ("cols", [
            ("table", ["", "Population", "Sample"], [
                ["called", "parameter", "statistic"],
                ["mean", "μ", "x̄ (x bar)"],
                ["proportion", "p", "p̂ (p hat)"],
                ["std. deviation", "σ", "s"],
            ], [2.0, 1.9, 1.9]),
        ], [
            ("bullets", [
                "A **parameter** is fixed, but you usually don't know it.",
                "A **statistic** you know, but another sample gives another number.",
                "Use the statistic to **estimate** the parameter.",
            ], 22),
        ]),
    ], section=secs[0], notes="""
[2:20–3:45] Now two words that sound harder than they are. A number that describes the population is a parameter. A number that you compute from the sample is a statistic. P goes with p: population, parameter. S goes with s: sample, statistic.
The parameter is fixed, but you don't know it. The statistic you do know, but if you take another sample, it changes.
We also use different symbols. Mu is the mean of the population. x bar is the mean of the sample. p is the true proportion, and p hat is the one you measured.""")

    d.frame("Three statistics", [
        ("block", "block", "Sample mean, sample variance, sample proportion", [
            ("eq", r"\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i \qquad s^2 = \frac{1}{n - 1}\sum_{i=1}^{n} (x_i - \bar{x})^2 \qquad \hat{p} = \frac{\text{successes}}{n}", "x̄ = Σx/n, s² = Σ(x − x̄)²/(n − 1), p̂ = successes/n"),
        ], 21),
        ("bullets", [
            "Write 1 for a success and 0 for a failure. Then **p̂ is the mean** of these numbers.",
            "Why n − 1? The mean x̄ comes from the same values, so it is closer to them than μ. The squares come out a little too small, and n − 1 makes up for it.",
        ], 21),
    ], section=secs[1], notes="""
[3:45–5:25] Here are the three statistics we need. The sample mean: add up and divide by n. The sample variance: the squared distances from the mean, added up. And the proportion: successes divided by n.
A useful trick: write 1 for a success and 0 for a failure. Then the proportion is just the mean of ones and zeros. So everything we learn about means is also true for proportions.
And why do we divide by n minus 1? We should use the distances from mu, but we don't know mu. So we use x bar. But x bar comes from the same values and sits right in the middle of them. So the distances are a little too small. Dividing by n minus 1 corrects this, on average.""")

    d.frame("Five delivery times", [
        ("text", "The deliveries took 4, 7, 5, 8 and 6 days.", 22),
        ("eq", r"\bar{x} = \frac{4 + 7 + 5 + 8 + 6}{5} = 6", "x̄ = 6", 25),
        ("eq", r"s^2 = \frac{(-2)^2 + 1^2 + (-1)^2 + 2^2 + 0^2}{5 - 1} = \frac{10}{4} = 2.5 \qquad s \approx 1.58", "s² = 2.5, s ≈ 1.58", 25),
        ("text", "Two of five took more than 6 days:", 22),
        ("eq", r"\hat{p} = \frac{2}{5} = 0.4", "p̂ = 0.4", 25),
    ], section=secs[1], notes="""
[5:25–6:45] Let's do it once by hand. Five deliveries: 4, 7, 5, 8 and 6 days. The sum is 30, so the mean is 6 days.
Now the distances from 6: minus 2, 1, minus 1, 2 and 0. Square them and add: 10. Divide by n minus 1, that's 4: 2.5. The square root is about 1.58 days.
And the proportion of deliveries that took more than 6 days: 7 and 8, so 2 out of 5, that's 0.4.""")

    r = random.Random(4)
    dots = [(i % 20, i // 20) for i in range(160)]
    hot = set(r.sample(range(160), 16))
    d.frame("Stir first: a random sample", [
        ("cols", [
            ("block", "block", "Simple random sample", [
                "Every group of n members has the **same chance** to be chosen.",
            ], 21),
            ("bullets", [
                "Nobody picks them by hand, and nobody picks themselves.",
                "In formulas: the values are **independent** and have the **same distribution**.",
                "This is fine if the population is at least 20 times as large as the sample.",
            ], 20),
        ], [
            ("plot", 2.5, dict(x=(-1, 20), y=(-1, 8), axes=False, polys=[([(x + 0.36 * math.cos(a * math.pi / 5), y + 0.36 * math.sin(a * math.pi / 5)) for a in range(10)], MAROON if i in hot else ORANGE_FILL) for i, (x, y) in enumerate(dots)], aspect=21 / 9)),
        ]),
    ], section=secs[2], notes="""
[6:45–8:10] The spoon only works because you stir first. If all the salt is at the bottom, one spoon from the top tells you nothing.
For people, photos or chips, stirring means choosing at random. Every group of n members has the same chance. You don't pick them by hand, and they don't pick themselves.
In formulas, we say: the values are independent, and they all have the same distribution, the one of the population. If the population is much larger than the sample, at least 20 times, this is fine, even if you never choose anyone twice.""")

    d.frame("Asking in the wrong place", [
        ("cols", [
            ("text", "60% of the students live near (10 minutes on average), and 40% live far away (40 minutes):", 21),
            ("eq", r"\mu = 0.6 \cdot 10 + 0.4 \cdot 40 = 22", "μ = 22", 25),
            ("text", "You ask 50 students in the dormitory next door. Result: about **10 minutes**.", 21),
            ("text", "500 students from the dormitory? Still about 10.", 21),
        ], [
            ("plot", 3.6, dict(x=(-3, 60), y=(-0.012, 0.1), axes=False, polys=[(region(crowd, 0, 22), ORANGE_FILL), (region(crowd, 22, 58), GOLD_FILL)], curves=[(crowd, 0, 58, MAROON)],
                               paths=[([(-1, 0), (58, 0)], MUTED, 1.5)], dashes=[((22, 0), (22, 0.075))], labels=[(10, -0.006, "10", INK), (22, -0.006, "22", MAROON), (40, -0.006, "40", INK), (10, 0.088, "near", ORANGE_INK), (40, 0.037, "far away", ORANGE_INK), (22, 0.082, "μ", MAROON)], aspect=1.5)),
        ]),
    ], section=secs[3], notes="""
[8:10–9:40] What happens if you don't choose at random? At a school, 60% of the students live near and need about 10 minutes. The other 40% live far away and need 40 minutes. The mean of all students is 22 minutes.
Now you're a little lazy, and you ask 50 students in the dormitory next door. They all live near. So your answer is 10 minutes.
Would it help to ask 500 students from the dormitory? No. You'd get the same wrong answer, and you'd be even more sure of it.""")

    d.frame("Bias", [
        ("block", "alert", "Biased = too high or too low on average", [
            "A larger sample does **not** remove bias. Only a better way of choosing does.",
        ], 21),
        ("table", ["Source of bias", "Example"], [
            ["Easy to reach", "you ask only people who are near you"],
            ["Volunteers", "only people with a strong opinion answer"],
            ["Survivors", "you ask only customers who have not left"],
        ], [4, 8]),
    ], section=secs[3], notes="""
[9:40–10:45] This is called bias. The result is wrong in the same direction every time.
There are three common sources. First, you take what's easy to reach. Second, you let people volunteer. Then you mostly hear from those with a strong opinion. Third, you look only at the survivors. If you ask only your current customers, you never hear from the unhappy ones who left.""")

    d.frame("Who answers the survey?", [
        ("text", "A shop writes to **all** 1,000 customers. 800 are happy, 200 are not.", 22),
        ("table", ["", "Customers", "Share that answers", "Answers"], [
            ["happy", "800", "10%", "80"],
            ["not happy", "200", "50%", "100"],
        ], [3, 3, 3.4, 2.6]),
        ("eq", r"\hat{p} = \frac{80}{80 + 100} \approx 0.44 \qquad \text{but} \qquad p = \frac{800}{1000} = 0.8", "p̂ ≈ 0.44, but p = 0.8", 25),
        ("text", "The customers chose themselves, so the result is far too low.", 22),
    ], section=secs[3], notes="""
[10:45–12:05] Here's an example with volunteers. A shop asks all of its 1,000 customers. 800 are happy and 200 are not. But unhappy people like to complain, so half of them answer. Of the happy ones, only 10% answer.
So there are 80 answers from happy customers and 100 from unhappy ones. The survey says that 44% are happy. The truth is 80%!
The shop did ask everybody. But the customers decided who answers. That's not a random sample.""")

    d.frame("Two kinds of error", [
        ("table", ["", "Chance", "Bias"], [
            ["Where does it come from?", "a sample is never a perfect copy", "the wrong group was asked"],
            ["Direction", "too high or too low", "always the same"],
            ["Larger n", "**helps**", "**does not help**"],
        ], [3.2, 4.6, 4.2]),
        ("text", "The next lesson is about the first kind: how large is the error by chance?", 22),
    ], section=secs[3], notes="""
[12:05–12:55] So there are two very different errors. The first one is chance. Even a perfect random sample isn't an exact copy of the population. Sometimes it's too high, sometimes too low. Here, a larger sample helps.
The second one is bias. It always goes in the same direction, and a larger sample doesn't help at all.""")

    d.frame("AI connection: training data is a sample", [
        ("bullets", [
            "A photo model that has seen only daylight has learned from a **biased sample**. At night it can fail, even after a million photos.",
            "The share of right answers on **test data** is a statistic p̂. The accuracy on all future data is the parameter p.",
            "The test data must be a random sample of what the model will meet later.",
        ], 22),
        ("text", "When you read “95% accuracy”, ask: on which sample?", 24),
    ], notes="""
[12:55–14:20] Now think of an AI model. It learns from a sample, and then you use it on a population. So everything in this lesson applies.
If a model has only seen photos taken in daylight, its sample is biased. A million photos don't help, if all of them were taken at noon.
And how good is a model? You test it on data that it has never seen. The share of right answers is p hat. What you really want to know is p, the accuracy on all future data. That only works if your test data is a fair sample of the future.
So when somebody says "95% accuracy", ask: on which sample?""")

    d.frame("Statistics in Python", [
        ("cols", [
            ("bullets", [
                "**ddof=1** divides by n − 1. Without it, NumPy divides by n.",
                "**x > 6** gives True or False, and the mean counts them as 1 and 0.",
            ], 22),
        ], [
            ("code", "import numpy as np\n\nx = np.array([4, 7, 5, 8, 6])\nprint(x.mean())\nprint(x.var(ddof=1))\nprint(round(x.std(ddof=1), 2))\nprint(np.mean(x > 6))", "6.0\n2.5\n1.58\n0.4"),
        ]),
    ], notes="""
[14:20–14:55] In Python, each statistic is one line. Just remember ddof equals 1. Otherwise, NumPy divides by n. For a proportion, take the mean of a condition: x greater than 6.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: how long do batteries last?",
        ], 20),
        ("bullets", [
            "Population and parameter, sample and statistic.",
            "Choose at random. A large biased sample is still biased.",
            "A proportion is a mean of zeros and ones.",
        ], 20),
    ], notes="""
[14:55–15:30] Your turn. Do the check questions, run the tutorial, and find the statistics of eight batteries.
Remember the soup: stir first, then one spoon is enough. In the next lesson, we ask how much two spoons can differ.""")
    return d


# ------------------------------------------------------------------ Lesson 12.2
def lesson_12_2():
    d = Deck(COURSE, "Sampling variability", "Week 12 · Lesson 12.2")
    secs = ["Another sample, another answer", "The standard error", "How many values?", "Proportions"]

    d.title_slide("Sampling variability", TOPIC, notes="""
[0:00–0:35] You ask 50 random students for their travel time, and you get 21.3 minutes. A friend asks 50 other students and gets 23.8. Who made a mistake? Nobody. The samples are different, so the results are different. In this lesson, you'll learn how different they can be.""")

    d.outline(secs, notes="""
[0:35–0:50] Four parts: why results change, the standard error, how many values you need, and proportions.""")

    d.frame("A statistic is a random variable", [
        ("block", "block", "Sampling distribution", [
            "If the sample is random, the statistic is a **random variable**. Its distribution is called the sampling distribution.",
        ], 21),
        ("bullets", [
            "It shows which values the statistic can have, and how likely each one is.",
            "We write **X̄** for the mean before you take the sample, and **x̄** for the number you got.",
            "This change from sample to sample is called **sampling variability**.",
        ], 22),
    ], section=secs[0], notes="""
[0:50–2:05] Before you take the sample, you don't know what its mean will be. It depends on chance. So the sample mean is a random variable, just like in Week 11. And a random variable has a distribution. This one is called the sampling distribution.
We write a capital X bar for the random variable, and a small x bar for the number you get in the end.""")

    d.frame("All samples of a tiny population", [
        ("cols", [
            ("text", "Population: 2, 4, 6, 8, so μ = 5 and σ² = 5. Draw 2 values, and put the first one back.", 21),
            ("table", ["", "2", "4", "6", "8"], [["2", "2", "3", "4", "5"], ["4", "3", "4", "5", "6"], ["6", "4", "5", "6", "7"], ["8", "5", "6", "7", "8"]], [1.1, 1.1, 1.1, 1.1, 1.1]),
        ], [
            ("plot", 3.5, bars([1, 2, 3, 4, 3, 2, 1], start=2, tops=["1/16", "2/16", "3/16", "4/16", "3/16", "2/16", "1/16"], hot=(3,), aspect=1.5)),
        ]),
        ("text", "The mean of X̄ is 5, the same as μ. The variance is 2.5, **half** of σ².", 22),
    ], section=secs[0], notes="""
[2:05–3:50] Let's look at a population that's so small that we can list everything. Four values: 2, 4, 6 and 8. The mean is 5, and the variance is also 5.
Draw two values, with replacement. There are 4 times 4, so 16 possible samples. The table shows the mean of each one. For example, first 2 and then 8 gives the mean 5.
Count them, and you get the chart. The mean 5 appears four times, the means 2 and 8 only once. This chart is the sampling distribution. Its center is 5, exactly the population mean. And its variance is 2.5. That's half of 5. Half, because we drew two values. That's no accident.""")

    d.frame("Theorem: the sample mean", [
        ("block", "block", "For a random sample of size n", [
            ("eq", r"E(\bar{X}) = \mu \qquad \text{Var}(\bar{X}) = \frac{\sigma^2}{n}", "E(X̄) = μ, Var(X̄) = σ²/n"),
        ], 21),
        ("block", "example", "Why? Use the rules of Lesson 11.2", [
            "The sum of n independent values has the mean nμ and the variance nσ².",
            "Multiply by 1/n: the mean becomes μ, and the variance gets the factor 1/n².",
            ("eq", r"\frac{1}{n^2} \cdot n\sigma^2 = \frac{\sigma^2}{n}", "σ²/n"),
        ], 21),
    ], section=secs[1], notes="""
[3:50–5:20] Here is the general rule. On average, the sample mean is equal to mu. So random samples have no bias. And the variance is sigma squared, divided by n.
Why? You already know the rules. If you add n independent values, the means add up and the variances add up. So the sum has the mean n times mu and the variance n times sigma squared. Then divide by n to get the sample mean. A factor of 1 over n comes out of the variance squared. One n cancels, and sigma squared over n is left.""")

    d.frame("The standard error", [
        ("block", "block", "The standard deviation of the sample mean", [
            ("eq", r"\text{SE}(\bar{X}) = \frac{\sigma}{\sqrt{n}}", "SE(X̄) = σ/√n"),
            "Read it as the typical distance between your result and the truth.",
        ], 21),
        ("block", "example", "Travel times with σ = 15 minutes", [
            ("eq", r"n = 25\text{: } \frac{15}{5} = 3 \qquad n = 100\text{: } \frac{15}{10} = 1.5 \qquad n = 400\text{: } \frac{15}{20} = 0.75", "3, 1.5, 0.75"),
        ], 21),
    ], section=secs[1], notes="""
[5:20–6:45] Take the square root of the variance, and you get the standard deviation. For a statistic, it has its own name: the standard error. Sigma over the square root of n. This is the most important formula of the week. It tells you how far your result typically is from the truth.
The travel times have a sigma of 15 minutes. With 25 students, the standard error is 15 over 5: 3 minutes. With 100 students, 1.5. With 400 students, 0.75.""")

    f1, f2 = crowd, bell(22, 3)
    d.frame("Single values and means", [
        ("cols", [
            ("plot", 3.0, dict(x=(-3, 60), y=(-0.012, 0.1), axes=False, polys=[(region(f1, 0, 58), ORANGE_FILL)], curves=[(f1, 0, 58, ORANGE_INK)], paths=[([(-1, 0), (58, 0)], MUTED, 1.5)], labels=[(10, -0.006, "10", INK), (22, -0.006, "22", MAROON), (40, -0.006, "40", INK)], aspect=1.75)),
            ("text", "**Single students:** σ ≈ 15 minutes. This does not change with n.", 21),
        ], [
            ("plot", 3.0, dict(x=(-3, 60), y=(-0.018, 0.15), axes=False, polys=[(region(f2, 11, 33), MAROON_FILL)], curves=[(f2, 0, 58, MAROON)], paths=[([(-1, 0), (58, 0)], MUTED, 1.5)], labels=[(10, -0.009, "10", INK), (22, -0.009, "22", MAROON), (40, -0.009, "40", INK)], aspect=1.75)),
            ("text", "**Means of 25 students:** SE ≈ 3 minutes. It shrinks when n grows.", 21),
        ]),
    ], section=secs[1], notes="""
[6:45–8:05] Please don't mix up these two pictures. On the left, you see single students. Some live near, some live far away. The spread is sigma, about 15 minutes. If you ask more students, they don't become more similar. So sigma stays.
On the right, you see the means of many samples with 25 students. They're all close to 22. Their spread is the standard error, about 3 minutes. And this one gets smaller if you ask more students.
On the lesson page, you can build the right picture block by block.""")

    d.frame("Four times the data, half the error", [
        ("cols", [
            ("block", "block", "Solve SE = σ/√n for n", [
                ("eq", r"n = \left(\frac{\sigma}{\text{SE}}\right)^2", "n = (σ/SE)²"),
            ], 21),
            ("text", "Travel times (σ = 15) with a standard error of 0.5:", 21),
            ("eq", r"n = \left(\frac{15}{0.5}\right)^2 = 30^2 = 900", "900", 24),
            ("text", "If n is not a whole number, round **up**.", 21),
        ], [
            ("plot", 3.9, dict(x=(-45, 420), y=(-1.1, 8.2), axes=False, curves=[(lambda v: 15 / math.sqrt(v), 4, 400, MAROON)], paths=[([(0, 0), (410, 0)], MUTED, 1.5), ([(0, 0), (0, 8)], MUTED, 1.5)],
                               dashes=[((25, 0), (25, 3)), ((100, 0), (100, 1.5)), ((0, 3), (25, 3)), ((0, 1.5), (100, 1.5))], points=[(25, 3, "", "right"), (100, 1.5, "", "right")], labels=[(25, -0.5, "25", INK), (100, -0.5, "100", INK), (400, -0.5, "400", INK), (-22, 3, "3", INK), (-22, 1.5, "1.5", INK), (235, 4.4, "standard error 15/√n", MAROON)], aspect=1.4)),
        ]),
    ], section=secs[2], notes="""
[8:05–9:40] Look at the curve. At the beginning, every new value helps a lot. Later, it helps less and less. Because of the square root, you need four times the data for half the error. For a tenth of the error, you need a hundred times the data.
You can turn the formula around to plan a survey. You want a standard error of half a minute. 15 divided by 0.5 is 30, and 30 squared is 900 students. High precision is expensive.""")

    d.frame("Does a larger population need a larger sample?", [
        ("text", "The formula contains n, but not the size N of the population.", 23),
        ("table", ["Population", "Random sample", "Precision"], [
            ["city with 100,000 people", "1,000", "about the same"],
            ["country with 100,000,000 people", "1,000", "about the same"],
        ], [5.4, 3.3, 3.3]),
        ("text", "If the soup is stirred well, one spoon is enough for a small pot and for a large one.", 23),
    ], section=secs[2], notes="""
[9:40–10:40] A question that surprises many people. You want to know something about a country with 100 million people. Do you need a much larger sample than for a small city? No! Look at the formula. The size of the population isn't in it.
Think of the soup again. If you stir well, one spoon is enough, for a small pot and for a huge one.""")

    d.frame("Standard error of a proportion", [
        ("block", "block", "A proportion is a mean of zeros and ones with σ² = p(1 − p)", [
            ("eq", r"E(\hat{p}) = p \qquad \text{SE}(\hat{p}) = \sqrt{\frac{p(1 - p)}{n}}", "SE(p̂) = √(p(1 − p)/n)"),
        ], 21),
        ("block", "example", "A model that is right with p = 0.9", [
            ("eq", r"n = 100\text{: } \sqrt{\frac{0.9 \cdot 0.1}{100}} = 0.03 \qquad n = 900\text{: } \sqrt{\frac{0.9 \cdot 0.1}{900}} = 0.01", "0.03 and 0.01"),
        ], 21),
        ("text", "With 100 questions, the same model gets 87% one day and 93% another day.", 22),
    ], section=secs[3], notes="""
[10:40–12:00] For proportions, there's nothing new to learn. A proportion is a mean of zeros and ones. In Lesson 11.3, you saw that one such value has the variance p times 1 minus p. Divide by n, take the square root, done.
A model is right 90% of the time. With 100 test questions, the standard error is 0.03. So the same model can get 87% today and 93% tomorrow. With 900 questions, the standard error is only 0.01.""")

    d.frame("You do not know σ? Estimate it.", [
        ("block", "block", "Put the statistic in the place of the parameter", [
            ("eq", r"\text{SE}(\bar{X}) \approx \frac{s}{\sqrt{n}} \qquad \text{SE}(\hat{p}) \approx \sqrt{\frac{\hat{p}(1 - \hat{p})}{n}}", "s/√n and √(p̂(1 − p̂)/n)"),
        ], 21),
        ("block", "example", "25 batteries last 10.5 hours on average, with s = 1.5 hours", [
            ("eq", r"\text{SE} \approx \frac{1.5}{\sqrt{25}} = 0.3 \text{ hours}", "0.3 hours"),
        ], 21),
        ("text", "One sample gives you the result **and** how far you can trust it.", 22),
    ], section=secs[3], notes="""
[12:00–13:00] There's one problem. The formula needs sigma, and in real life you don't know it. The solution is simple: use s from your sample instead. The same for p: use p hat.
25 batteries last 10.5 hours on average, with s equal to 1.5. Then the standard error is about 0.3 hours. So one single sample gives you two things: the result, and how far you can trust it.""")

    d.frame("AI connection: is the new model better?", [
        ("text", "Model A gets 85% and model B gets 87%, each on 200 random questions of its own.", 21),
        ("eq", r"\text{SE}_A \approx \sqrt{\frac{0.85 \cdot 0.15}{200}} \approx 0.025 \qquad \text{SE}_B \approx \sqrt{\frac{0.87 \cdot 0.13}{200}} \approx 0.024", "0.025 and 0.024", 24),
        ("eq", r"\text{SE of the difference} \approx \sqrt{0.025^2 + 0.024^2} \approx 0.035", "0.035", 24),
        ("bullets", [
            "The difference is only 0.02. With other questions, A could easily win.",
            "With 20,000 questions each, the standard error is ten times smaller.",
        ], 22),
    ], notes="""
[13:00–14:40] This happens all the time. A company says: our new model gets 87%, the old one only 85%. Is it better?
Each score has a standard error of about 0.025. The two tests are independent, so add the variances. The difference has a standard error of 0.035. But the difference itself is only 0.02. That's less than one standard error! With 200 other questions, the old model could easily win.
With 20,000 questions, it would be a different story. Next week, we turn this idea into a precise test.""")

    d.frame("Ten thousand samples in Python", [
        ("cols", [
            ("bullets", [
                "Each **row** is one sample with 25 values.",
                "**axis=1** gives one mean per row.",
                "The spread of the means fits the formula 15/√25 = 3.",
            ], 22),
        ], [
            ("code", "import numpy as np\n\nrng = np.random.default_rng(1)\nx = rng.normal(22, 15, size=(10000, 25))\nmeans = x.mean(axis=1)\nprint(round(x.std(), 1))\nprint(round(means.std(), 1))", "15.0\n3.0"),
        ]),
    ], notes="""
[14:40–15:15] In real life, you take one sample. On a computer, you can take 10,000 and watch what happens. Each row is one sample. The single values spread by 15, and the means only by 3. Just as the formula says.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: plan a study of app users.",
        ], 20),
        ("bullets", [
            "A statistic changes from sample to sample. On average, a random sample is right.",
            "SE = σ/√n is the typical distance from the truth.",
            "Four times the data, half the error.",
        ], 20),
    ], notes="""
[15:15–15:50] Your turn. Do the check questions, run the tutorial, and plan a study.
If you remember only one thing from this lesson, take this: sigma over the square root of n. Next, we let n grow and grow, and see where the mean goes.""")
    return d


# ------------------------------------------------------------------ Lesson 12.3
def lesson_12_3():
    d = Deck(COURSE, "The Law of Large Numbers", "Week 12 · Lesson 12.3")
    secs = ["An average settles down", "The law", "Estimate by simulation", "What it does not say"]

    def path(seed, n, first=()):
        r, out, total = random.Random(seed), [], 0
        for i in range(1, n + 1):
            total += first[i - 1] if i <= len(first) else r.randint(1, 6)
            out.append((i, total / i))
        return out

    d.title_slide("The Law of Large Numbers", TOPIC, notes="""
[0:00–0:30] Nobody can tell you what the next flip of a coin will be. But the average of a million flips? That I can tell you right now: very close to one half. How can something so random become so certain? That's the Law of Large Numbers.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: we watch an average, we state the law, we use it to estimate probabilities, and we clear up a famous mistake.""")

    d.frame("Watch an average", [
        ("cols", [
            ("table", ["Roll", "Result", "Average so far"], [["1", "6", "6"], ["2", "2", "4"], ["3", "5", "4.33"], ["4", "1", "3.5"], ["5", "4", "3.6"], ["6", "6", "4"]], [1.4, 1.7, 2.7]),
        ], [
            ("plot", 3.7, dict(x=(-36, 312), y=(0.4, 6.3), axes=False, paths=[([(0, 1), (305, 1)], MUTED, 1.5), ([(0, 1), (0, 6.1)], MUTED, 1.5), (path(8, 300, (6, 2, 5, 1, 4, 6)), MAROON, 2.5)], dashes=[((0, 3.5), (305, 3.5))],
                               labels=[(-19, 3.5, "3.5", ORANGE_INK), (262, 0.7, "300 rolls", INK), (170, 5.2, "average so far", MAROON)], aspect=1.5)),
        ]),
        ("text", "At first, one roll changes a lot. After many rolls, it changes almost nothing.", 22),
    ], section=secs[0], notes="""
[0:45–2:10] Roll a die, and after each roll compute the average so far. First a 6: the average is 6. Then a 2: the average is 4. Then a 5: 4.33. And so on.
Now look at the graph. At the beginning, the line jumps up and down, because one roll still counts a lot. After 100 rolls, one more roll changes the average by very little. The line settles down near 3.5. And that's the expected value of a die, from Lesson 11.2.""")

    d.frame("The Law of Large Numbers", [
        ("block", "block", "Theorem", [
            "Let X₁, X₂, X₃, … be independent, with the same distribution and the mean μ. Then for every distance d > 0,",
            ("eq", r"P\left(|\bar{X}_n - \mu| > d\right) \to 0 \quad \text{as } n \to \infty", "P(|X̄ₙ − μ| > d) → 0 as n → ∞"),
        ], 21),
        ("bullets", [
            "Choose any small distance d, for example 0.01.",
            "If n is large enough, the mean is **almost certainly** closer to μ than d.",
        ], 22),
    ], section=secs[1], notes="""
[2:10–3:35] Here's the precise statement. Take independent values with the same distribution and the mean mu. Choose any small distance d. Then the probability that the sample mean is farther away from mu than d goes to 0.
In plain words: tell me how close you want to be. One tenth? One hundredth? One thousandth? I can always find an n that's large enough, so that the mean is almost certainly that close.""")

    d.frame("Why is it true?", [
        ("text", "The variance of the mean is the expected squared distance from μ:", 21),
        ("eq", r"\text{Var}(\bar{X}_n) = \frac{\sigma^2}{n}", "σ²/n", 24),
        ("text", "The cases with a distance of more than d add at least d² · P(distance > d). That cannot be more than the whole variance:", 21),
        ("eq", r"d^2 \cdot P(|\bar{X}_n - \mu| > d) \le \frac{\sigma^2}{n} \quad \Rightarrow \quad P(|\bar{X}_n - \mu| > d) \le \frac{\sigma^2}{n \cdot d^2}", "P(distance > d) ≤ σ²/(n d²)", 24),
        ("text", "When n grows, the right side goes to 0. So the probability must go to 0 too.", 21),
    ], section=secs[1], notes="""
[3:35–5:20] Why is this true? You have everything you need. From the last lesson, the variance of the mean is sigma squared over n. And a variance is the expected squared distance from mu.
Now look only at the bad cases, where the distance is more than d. In these cases, the squared distance is more than d squared. So the bad cases alone add at least d squared times their probability. That can't be more than the whole variance.
Divide by d squared. On the right side, n is in the denominator. So when n grows, the right side goes to 0. And the probability is squeezed to 0 with it.""")

    def share(n):
        return [math.comb(n, k) / 2 ** n for k in range(n + 1)]

    def inside(n, dist=0.1):
        q, top = share(n), max(share(n))
        w = 0.42 / n
        return dict(x=(-0.03, 1.03), y=(-0.2, 1.15), axes=False, polys=[(box(0.5 - dist, 0, 0.5 + dist, 1.1), GOLD_FILL)] + [(box(k / n - w, 0, k / n + w, v / top), MAROON if abs(k / n - 0.5) <= dist + 1e-9 else ORANGE_FILL) for k, v in enumerate(q) if v / top > 0.004],
                    paths=[([(0, 0), (1, 0)], MUTED, 1.5)], labels=[(0.4, -0.1, "0.4", INK), (0.6, -0.1, "0.6", INK), (0.86, 0.95, f"n = {n}", MAROON)], aspect=1.75)
    d.frame("The share of heads", [
        ("cols", [("plot", 3.0, inside(10)), ("text", "10 flips: 66% are within 0.1 of one half.", 21)],
         [("plot", 3.0, inside(100)), ("text", "100 flips: more than 96% are inside.", 21)]),
        ("eq", r"n = 1000\text{: } \; P(\text{more than } 0.1 \text{ away}) \le \frac{0.25}{1000 \cdot 0.01} = 0.025", "at most 0.025", 24),
    ], section=secs[1], notes="""
[5:20–6:45] Here are the shares of heads. On the left, 10 flips. The dark bars are within 0.1 of one half: 4, 5 or 6 heads. That's only about 66%.
On the right, 100 flips. The hill is much narrower, and more than 96% are inside.
For 1,000 flips, use the formula from the proof. Sigma squared is one quarter, and d squared is 0.01. The probability to be outside is at most 0.025. In truth, it's far smaller. The formula is rough, but it works for every distribution.""")

    d.frame("Estimate a probability by simulation", [
        ("bullets", [
            "A proportion is a mean of zeros and ones. So **p̂ comes close to p**.",
            "Repeat the experiment n times, count the successes, and divide by n.",
        ], 22),
        ("block", "example", "At least one six in 4 rolls: 5,163 of 10,000 runs", [
            ("eq", r"\hat{p} = 0.5163 \qquad \text{SE} \approx \sqrt{\frac{0.5163 \cdot 0.4837}{10000}} \approx 0.005", "p̂ = 0.5163, SE ≈ 0.005"),
            ("eq", r"\text{exact: } 1 - \left(\frac{5}{6}\right)^4 \approx 0.5177", "exact 0.5177"),
        ], 21),
    ], section=secs[2], notes="""
[6:45–8:15] In Week 10, we said that a probability is the share in the long run. Now you know why. A share is a mean of zeros and ones, so the law applies.
This gives you a very practical tool. Let the computer repeat an experiment many times, and count. How likely is at least one six in four rolls? In 10,000 runs, it happened 5,163 times. So the estimate is 0.5163, with a standard error of 0.005. The exact answer is 0.5177. We're off by less than one standard error.
Here, the exact formula is easy. But often there is no formula. Then a simulation is the easiest way.""")

    d.frame("Why the seller wins", [
        ("text", "A ticket costs 2 pesos, and the expected prize is 1.60 (Lesson 11.2). For one ticket, σ ≈ 3.04.", 21),
        ("table", ["", "Tickets", "Standard error per ticket", "Result per ticket"], [
            ["one buyer", "1", "3.04", "anything can happen"],
            ["the seller", "100,000", "0.01", "very close to 0.40 gain"],
        ], [2.6, 2.4, 3.6, 3.4]),
        ("eq", r"\frac{3.04}{\sqrt{100000}} \approx 0.01 \qquad 100000 \cdot 0.40 = 40000 \text{ pesos}", "SE ≈ 0.01, 40,000 pesos", 24),
        ("text", "For the buyer it is a game. For the seller it is almost a fixed income.", 22),
    ], section=secs[2], notes="""
[8:15–9:30] Do you remember the ticket from Lesson 11.2? On average, the seller earns 0.40 pesos per ticket.
If you buy one ticket, anything can happen. But the seller sells 100,000 of them. For the seller, the mean per ticket has a standard error of 0.01. So the income is almost certain: about 40,000 pesos. That's why casinos and insurance companies can plan.""")

    d.frame("Ten heads in a row. What comes next?", [
        ("block", "alert", "The coin has no memory", [
            "The next flip is heads with the probability **0.5**, as always. The belief that tails is “due” is called the **gambler’s fallacy**.",
        ], 21),
        ("text", "990 more flips, and you expect 495 more heads:", 21),
        ("eq", r"\frac{10 + 495}{1000} = 0.505", "0.505", 25),
        ("text", "The early heads are not paid back. They are only **watered down**.", 22),
    ], section=secs[3], notes="""
[9:30–11:00] Now the famous mistake. A coin has shown 10 heads in a row. Many people say: now tails must come, because of the Law of Large Numbers. That's wrong! The coin has no memory. The next flip is heads with one half, as always.
But then how does the share go back to one half? Flip 990 more times. You expect 495 heads. Together with the first 10, that's 505 out of 1,000: 0.505. Nobody paid the 10 heads back. They just don't matter much anymore. They're watered down.""")

    d.frame("The share settles, the count does not", [
        ("table", ["Flips n", "100", "10,000", "1,000,000"], [
            ["count of heads: typical distance from n/2", "5", "50", "500"],
            ["share of heads: typical distance from 0.5", "0.05", "0.005", "0.0005"],
        ], [5.7, 2.1, 2.1, 2.1]),
        ("eq", r"\text{count: } \frac{\sqrt{n}}{2} \qquad \text{share: } \frac{1}{2\sqrt{n}}", "√n/2 and 1/(2√n)", 26),
        ("text", "The count moves away from n/2, but n grows faster.", 22),
    ], section=secs[3], notes="""
[11:00–12:00] This table shows it with numbers. After a million flips, the number of heads is typically 500 away from half a million. That's more than at the beginning! But divided by a million, it's tiny: 0.0005.
So the count does not come closer to one half of n. The share does.""")

    d.frame("What the law needs", [
        ("table", ["Condition", "What goes wrong without it"], [
            ["Random draws from the right population", "the mean settles at the wrong number"],
            ["The same distribution every time", "old values no longer describe the world"],
            ["Independent values", "1 person asked 1,000 times is not 1,000 people"],
        ], [5.4, 6.6]),
        ("text", "More data cannot repair a biased sample.", 24),
    ], section=secs[3], notes="""
[12:00–12:55] The law has conditions. The draws must be random, and from the right population. If the sample is biased, the mean also settles down, but at the wrong number.
The distribution must stay the same. If the world changes while you collect data, the old data can mislead you. And the values must be independent. If you ask one person 1,000 times, you still know only one person.""")

    d.frame("AI connection: the perfect rating", [
        ("text", "1,000 new items in a shop. Each one is liked by 80% of all people.", 22),
        ("table", ["Ratings per item", "Standard error", "Items with a perfect score"], [
            ["5", "0.18", "about 328 of 1,000"],
            ["100", "0.04", "practically none"],
        ], [3.6, 3.6, 4.8]),
        ("eq", r"0.8^5 \approx 0.328", "0.8⁵ ≈ 0.328", 25),
        ("text", "Small samples produce the extremes, at the top and at the bottom. A good recommender does not trust 5 ratings.", 22),
    ], notes="""
[12:55–14:25] A shop has 1,000 new items. All of them are equally good: 80% of people like them. After 5 ratings each, what does the list look like?
The probability that all 5 ratings are good is 0.8 to the fifth, so about 0.33. So 328 items have a perfect score! And some others look terrible. But all of them are the same!
With 100 ratings, most scores are between 0.72 and 0.88, and nobody is perfect.
So the best and the worst items on a list are often just the ones with the fewest ratings. A good recommender knows that. And it's the same when you test a model with only five questions.""")

    d.frame("The running average in Python", [
        ("cols", [
            ("bullets", [
                "**integers(1, 7)** rolls a die: 1 to 6.",
                "**cumsum** is the running sum.",
                "Divide by 1, 2, 3, … to get the average so far.",
            ], 22),
        ], [
            ("code", "import numpy as np\n\nrng = np.random.default_rng(6)\nrolls = rng.integers(1, 7, size=100000)\nn = np.arange(1, 100001)\naverage = np.cumsum(rolls) / n\nfor k in [10, 100, 100000]:\n    print(k, round(average[k-1], 2))", "10 3.9\n100 3.69\n100000 3.5"),
        ]),
    ], notes="""
[14:25–15:00] In Python, the running average is one line: the running sum, divided by 1, 2, 3 and so on. On the lesson page, three people roll their dice, and you can watch how their averages come together.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: a shared birthday in a group of 23.",
        ], 20),
        ("bullets", [
            "The mean of many independent values comes close to μ.",
            "Shares become probabilities, so you can estimate them by simulation.",
            "Nothing is ever “due”. The past is watered down, not paid back.",
        ], 20),
    ], notes="""
[15:00–15:35] Your turn. Do the check questions, run the tutorial, and find out how often two people in a group of 23 share a birthday. The answer surprises most people.
We now know where the mean goes, and how fast. One question is left: what shape does its distribution have? That's the last lesson of this week, and it's one of the most beautiful results in mathematics.""")
    return d


# ------------------------------------------------------------------ Lesson 12.4
def lesson_12_4():
    d = Deck(COURSE, "The Central Limit Theorem", "Week 12 · Lesson 12.4")
    secs = ["From flat to bell", "The theorem", "Means and sums", "Proportions"]

    def dice(n):
        q = [1.0]
        for _ in range(n):
            q = [sum(q[j - k] for k in range(6) if 0 <= j - k < len(q)) / 6 for j in range(len(q) + 5)]
        return q

    d.title_slide("The Central Limit Theorem", TOPIC, notes="""
[0:00–0:35] Averages have a favorite shape. You can start with data that's flat, or skewed, or has two hills. Take averages, and you always get the same picture: a bell. This is the Central Limit Theorem, and it's the reason why the Normal distribution is so important.""")

    d.outline(secs, notes="""
[0:35–0:50] Four parts: we see how a bell appears, we state the theorem, and we use it for means, sums and proportions.""")

    d.frame("Add up dice", [
        ("cols", [("plot", 2.7, bars(dice(1), start=1, aspect=1.3)), ("text", "1 die: flat", 21)],
         [("plot", 2.7, bars(dice(2), names=[str(k) if k % 2 == 0 else "" for k in range(2, 13)], aspect=1.3)), ("text", "2 dice: a triangle", 21)],
         [("plot", 2.7, bars(dice(5), names=[str(k) if k % 5 == 0 else "" for k in range(5, 31)], aspect=1.3)), ("text", "5 dice: a bell", 21)]),
        ("text", "For a very large sum, **all** dice must be high. But there are many ways to mix high and low numbers, and they give a sum in the middle.", 22),
    ], section=secs[0], notes="""
[0:50–2:25] Roll one die. All numbers are equally likely, so the chart is flat. Now roll two dice and add them. Only one outcome gives 2, but six outcomes give 7. The chart is a triangle. With five dice, you see a bell.
Why? To get 30 with five dice, all of them must show a 6. There's only one way. But to get 17 or 18, you can mix high and low numbers in hundreds of ways. So the middle gets very likely, and the ends get very rare.""")

    d.frame("Theorem: the Central Limit Theorem", [
        ("block", "block", "For a random sample from any population with μ and a finite σ, if n is large:", [
            ("eq", r"\bar{X} \sim N\left(\mu, \frac{\sigma^2}{n}\right) \text{ approximately} \qquad Z = \frac{\bar{X} - \mu}{\sigma / \sqrt{n}}", "X̄ ~ N(μ, σ²/n) approximately, Z = (X̄ − μ)/(σ/√n)"),
        ], 21),
        ("table", ["Question about the mean", "Answer", "Lesson"], [
            ["Where is its center?", "at μ", "12.2"],
            ["How wide is it?", "SE = σ/√n, and this goes to 0", "12.2, 12.3"],
            ["Which shape?", "a bell, if n is large", "12.4"],
        ], [4, 5.6, 2.4]),
    ], section=secs[1], notes="""
[2:25–4:05] Here's the theorem. Take a random sample from any population. It doesn't matter what the population looks like. It only needs a mean and a finite standard deviation. If n is large, then the sample mean is approximately Normal, with the mean mu and the variance sigma squared over n.
The table puts the whole week together. Where is the center of X bar? At mu. How wide is it? The standard error. And now the new part: what's its shape? A bell.
The proof needs more tools than we have in this course. So we'll do what scientists do: we test it.""")

    r = random.Random(3)

    def z_hist(n, draws):
        c = [0] * 24
        for _ in range(draws):
            z = (sum(r.expovariate(1) for _ in range(n)) / n - 1) * math.sqrt(n)
            i = math.floor((z + 3) * 4)
            if 0 <= i < 24:
                c[i] += 1
        return [v / draws * 4 for v in c]

    def z_plot(n, draws):
        h, f = z_hist(n, draws), bell()
        top = max(max(h), 0.42)
        return dict(x=(-3.3, 3.3), y=(-0.17 * top, 1.12 * top), axes=False, polys=[(box(-3 + i / 4 + 0.02, 0, -2.75 + i / 4 - 0.02, v), ORANGE_FILL) for i, v in enumerate(h) if v > 0], curves=[(f, -3.2, 3.2, MAROON)],
                    paths=[([(-3.2, 0), (3.2, 0)], MUTED, 1.5)], labels=[(-2, -0.085 * top, "−2", INK), (0, -0.085 * top, "μ", MAROON), (2, -0.085 * top, "+2", INK)], aspect=1.3)
    d.frame("A test with waiting times", [
        ("cols", [("plot", 2.7, z_plot(1, 20000)), ("text", "n = 1: the population", 21)], [("plot", 2.7, z_plot(5, 20000)), ("text", "n = 5: still skewed", 21)], [("plot", 2.7, z_plot(50, 12000)), ("text", "n = 50: almost a bell", 21)]),
        ("text", "Means of n waiting times, measured in standard errors from μ. The curve is the standard Normal density.", 22),
    ], section=secs[1], notes="""
[4:05–5:30] Take a population that is not a bell at all: waiting times. Most are short, and a few are very long. On the left, n equals 1. That's the population itself. It doesn't fit the curve at all.
In the middle, each value is the mean of 5 waiting times. Still a bit skewed, but you can see where it's going. On the right, the mean of 50 waiting times. Almost a perfect bell.
On the lesson page, you can try two other populations.""")

    d.frame("How large is large enough?", [
        ("table", ["The population is …", "Good enough for"], [
            ["Normal", "every n, even n = 1"],
            ["symmetric, without extreme values", "about n = 10"],
            ["most others (rule of thumb)", "n ≥ 30"],
            ["very skewed, with a few huge values", "maybe hundreds"],
        ], [6.4, 5.6]),
        ("block", "alert", "It is about means, not about data", [
            "A histogram of a million waiting times is still skewed. Only the distribution of the **mean** becomes a bell.",
        ], 21),
    ], section=secs[1], notes="""
[5:30–6:50] How large does n have to be? It depends. If the population is already Normal, every n works. If it's symmetric, 10 is often enough. For most populations, people use the rule n at least 30. And if it's very skewed, you may need hundreds.
And here's the most common mistake. The theorem does not say that your data becomes Normal if you collect more. A million waiting times still look like waiting times. Only the mean of a sample has a bell-shaped distribution.""")

    f = bell(4, 0.5)
    d.frame("The mean of 64 waiting times", [
        ("cols", [
            ("text", "μ = 4 and σ = 4 minutes (Exponential). How likely is a mean of more than 5?", 21),
            ("eq", r"\text{SE} = \frac{4}{\sqrt{64}} = 0.5 \qquad z = \frac{5 - 4}{0.5} = 2", "SE = 0.5, z = 2", 22),
            ("eq", r"P(\bar{X} > 5) \approx 1 - \Phi(2) \approx 0.023", "0.023", 22),
            ("text", "One **single** call: e⁻⁵ᐟ⁴ ≈ 0.287. Long waits are common, a long average is rare.", 21),
        ], [
            ("plot", 3.8, dict(x=(2.1, 6), y=(-0.1, 0.9), axes=False, polys=[(region(f, 5, 5.8), MAROON_FILL)], curves=[(f, 2.3, 5.8, MAROON)], paths=[([(2.2, 0), (5.9, 0)], MUTED, 1.5)], dashes=[((4, 0), (4, f(4))), ((5, 0), (5, 0.35))],
                               labels=[(4, -0.05, "4", INK), (5, -0.05, "5", ORANGE_INK), (5.4, 0.19, "0.023", INK), (3, -0.05, "3", INK)], aspect=1.4)),
        ]),
    ], section=secs[2], notes="""
[6:50–8:30] Now use it. The waiting time on a help line has a mean of 4 minutes, and sigma is also 4. You look at 64 calls. How likely is a mean of more than 5 minutes?
The recipe is the one from Lesson 11.4. Only one thing changes: for a mean, use the standard error. 4 over the square root of 64 is 0.5. So 5 minutes is 2 standard errors above the mean. The area to the right of 2 is about 0.023.
The exact answer is 0.029, so the bell is already close. And compare it with a single call: there, more than 5 minutes happens 29% of the time.""")

    d.frame("A loaded elevator", [
        ("block", "block", "The same for a sum S of n values", [
            ("eq", r"S \sim N(n\mu, \; n\sigma^2) \text{ approximately} \qquad \text{standard deviation } \sigma\sqrt{n}", "S ~ N(nμ, nσ²), standard deviation σ√n"),
        ], 21),
        ("block", "example", "36 boxes with μ = 20 kg and σ = 3 kg. The limit is 747 kg.", [
            ("eq", r"\text{mean: } 36 \cdot 20 = 720 \qquad \text{standard deviation: } 3 \cdot \sqrt{36} = 18", "720 and 18"),
            ("eq", r"z = \frac{747 - 720}{18} = 1.5 \qquad P(S > 747) \approx 1 - \Phi(1.5) \approx 0.067", "z = 1.5, 0.067"),
        ], 21),
        ("text", "About 1 load in 15 is too heavy. With 35 boxes, it is only about 0.004.", 22),
    ], section=secs[2], notes="""
[8:30–10:05] The theorem works for sums, too, because a sum is just n times the mean. The mean of the sum is n times mu, and its standard deviation is sigma times the square root of n.
An elevator can carry 747 kilograms. You load 36 boxes with a mean of 20 kilograms and a sigma of 3. The total has the mean 720 and the standard deviation 18. So the limit is 1.5 standard deviations above the mean. The probability of too much weight is about 0.067. One load in 15! Take one box less, and the risk falls to 0.4%.""")

    b = [math.comb(100, k) / 2 ** 100 for k in range(35, 66)]
    d.frame("Counts: the bell and the Binomial", [
        ("cols", [
            ("block", "block", "If np ≥ 10 and n(1 − p) ≥ 10", [
                ("eq", r"X \sim N\big(np, \; np(1 - p)\big)", "X ~ N(np, np(1 − p))"),
            ], 21),
            ("text", "At most 57 heads in 100 flips? Here np = 50 and σ = 5. The bar for 57 ends at **57.5**:", 21),
            ("eq", r"z = \frac{57.5 - 50}{5} = 1.5", "z = 1.5", 23),
            ("text", "Φ(1.5) = 0.9332. The exact value is 0.9334.", 21),
        ], [
            ("plot", 3.9, dict(x=(33.5, 66.5), y=(-0.012, 0.09), axes=False, polys=[(box(k + 34.55, 0, k + 35.45, v), ORANGE_FILL if k + 35 <= 57 else MAROON_FILL) for k, v in enumerate(b)], curves=[(bell(50, 5), 34, 66, MAROON)], paths=[([(34, 0), (66, 0)], MUTED, 1.5)],
                               labels=[(50, -0.006, "50", INK), (57.5, -0.006, "57.5", ORANGE_INK), (40, -0.006, "40", INK)], dashes=[((57.5, 0), (57.5, 0.05))], aspect=1.4)),
        ]),
    ], section=secs[3], notes="""
[10:05–11:45] A Binomial variable is a sum of zeros and ones. So it becomes a bell, too. The rule: you should expect at least 10 successes and at least 10 failures.
How likely are at most 57 heads in 100 flips? The exact sum has 58 terms. With the bell, it's one line. The mean is 50, and sigma is 5.
One small trick: the bar for 57 goes from 56.5 to 57.5. You want the whole bar, so use 57.5. Then z is 1.5, and the table says 0.9332. The exact value is 0.9334. Not bad!""")

    d.frame("The usual range of a score", [
        ("text", "A model has the accuracy p = 0.9. You test it with 400 questions.", 22),
        ("eq", r"\text{SE} = \sqrt{\frac{0.9 \cdot 0.1}{400}} = 0.015", "SE = 0.015", 26),
        ("text", "By the 68-95-99.7 rule, about 95% of all such tests give a score within 2 standard errors:", 22),
        ("eq", r"0.9 - 0.03 = 0.87 \quad \text{to} \quad 0.9 + 0.03 = 0.93", "0.87 to 0.93", 26),
        ("text", "Week 13 turns this around: you know the score. Which values of p fit it?", 22),
    ], section=secs[3], notes="""
[11:45–12:55] For proportions, the same is true. A model has an accuracy of 0.9, and you test it with 400 questions. The standard error is 0.015. And because the shape is a bell, you can use the 68-95-99.7 rule. In 95% of all tests, the score is between 87% and 93%.
In real life, it's the other way around. You know the score, and you want to know the accuracy. That's exactly what we do next week.""")

    d.frame("AI connection: an alarm for a slow chatbot", [
        ("text", "An answer takes 2 seconds on average, with σ = 1.5. The times are very skewed.", 21),
        ("bullets", [
            "An alarm for single slow answers would ring all the time.",
            "Better: take the mean of 100 answers. It is nearly Normal.",
        ], 22),
        ("eq", r"\text{SE} = \frac{1.5}{\sqrt{100}} = 0.15 \qquad \text{limit: } 2 + 3 \cdot 0.15 = 2.45 \text{ seconds}", "SE = 0.15, limit 2.45 s", 25),
        ("text", "False alarms are rare, only a few in 1,000. But if every answer takes 1 second longer, the alarm rings at once.", 22),
    ], notes="""
[12:55–14:25] Here's an application. You run a chatbot. An answer takes 2 seconds on average, but some answers take much longer. If you ring an alarm for each slow answer, it never stops.
So take the mean of 100 answers. By the Central Limit Theorem, it's nearly Normal, with a standard error of 0.15 seconds. Ring the alarm above 3 standard errors, so above 2.45 seconds.
A healthy system almost never passes this limit. But if something makes every answer 1 second slower, the mean jumps to 3 seconds, and you know it at once. The single values are noisy, but the mean is calm.""")

    d.frame("Test the theorem in Python", [
        ("cols", [
            ("bullets", [
                "**NormalDist** needs the standard error, not σ.",
                "The simulation gives 0.028 or 0.029, because the population is skewed.",
            ], 22),
        ], [
            ("code", "import numpy as np\nfrom statistics import NormalDist\n\nbell = NormalDist(4, 4 / np.sqrt(64))\nprint(round(1 - bell.cdf(5), 3))\nrng = np.random.default_rng(7)\nx = rng.exponential(4, size=(50000, 64))\nprint(round(np.mean(x.mean(axis=1) > 5), 3))", "0.023\n0.028"),
        ]),
    ], notes="""
[14:25–15:00] In Python, give NormalDist the standard error, and you have your answer in one line. Then check it with 50,000 simulated samples. The theorem says 0.023, and the simulation says 0.028. Close, and with a larger n it gets even closer.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: 100 customers in a café.",
        ], 20),
        ("bullets", [
            "Means and sums of many independent values are nearly Normal.",
            "Use z with the **standard error**: z = (x̄ − μ)/SE.",
            "The theorem is about the mean, not about the data.",
        ], 20),
    ], notes="""
[15:00–15:45] Your turn. Do the check questions, run the tutorial, and help a café to plan its day.
Remember the three results of this week. The standard error tells you how far off a mean is. The Law of Large Numbers says that it comes close to the truth. And the Central Limit Theorem gives you the shape.
Take the practice quiz. Next week, we use all of this to draw conclusions from data: confidence intervals and hypothesis tests. See you then!""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]  # for example 12-2, to rebuild one deck
    for key, build, name in [("12-1", lesson_12_1, "week12-lesson12-1-populations-and-samples.pptx"),
                             ("12-2", lesson_12_2, "week12-lesson12-2-sampling-variability.pptx"),
                             ("12-3", lesson_12_3, "week12-lesson12-3-law-of-large-numbers.pptx"),
                             ("12-4", lesson_12_4, "week12-lesson12-4-central-limit-theorem.pptx")]:
        if only and key not in only:
            continue
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
