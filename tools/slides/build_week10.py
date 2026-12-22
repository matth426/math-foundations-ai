"""Build the four Week 10 lesson decks (Topic 5, part 1: counting, probability rules, conditional probability, Bayes).

    python tools/slides/build_week10.py

Writes weeks/week-10/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 13-17 minutes.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pptx.dml.color import RGBColor  # noqa: E402

from beamer_theme import GOLD, INK, MAROON, MUTED, ORANGE_INK, Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-10" / "slides"
TOPIC = "Week 10 · Probability"
GOLD_FILL = RGBColor(0xEB, 0xDD, 0xB0)
ORANGE_FILL = RGBColor(0xF3, 0xCF, 0xB2)
MAROON_FILL = RGBColor(0xD9, 0xB8, 0xBC)
PLAIN_FILL = RGBColor(0xF8, 0xF2, 0xE7)


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]


def prob_tree(cases, results, values, products=None):
    """Two-stage tree for a "plot" element: two cases, two results each."""
    a, b, d = (0.3, 5), [(3.4, 7.5), (3.4, 2.5)], [(7, 9), (7, 6.2), (7, 3.8), (7, 1)]
    paths = [([a, b[0]], MAROON, 3), ([a, b[1]], ORANGE_INK, 3)]
    labels = [(1.6, 7.05, values[0], MAROON), (1.6, 2.95, values[1], ORANGE_INK), (3.3, 8.5, cases[0], MAROON), (3.3, 1.45, cases[1], ORANGE_INK)]
    for i in range(4):
        hot = i % 2 == 0
        paths.append(([b[i // 2], d[i]], (MAROON if i < 2 else ORANGE_INK) if hot else MUTED, 3 if hot else 1.5))
        labels.append((5.3, (b[i // 2][1] + d[i][1]) / 2 + (0.65 if hot else -0.65), values[2 + i], INK if hot else MUTED))
        labels.append((8.1, d[i][1], results[0 if hot else 1], INK if hot else MUTED))
        if hot and products:
            labels.append((10, d[i][1], products[i // 2], MAROON))
    points = [(*a, "", "left"), (*b[0], "", "left"), (*b[1], "", "left")] + [(*q, "", "left") for q in d]
    return dict(x=(0, 11), y=(0, 10), axes=False, paths=paths, labels=labels, points=points)


def dice(event):
    """The 36 outcomes of two dice, with an event shaded."""
    polys, paths, labels = [], [], []
    for r in range(1, 7):
        labels += [(0.35, 6.5 - r, str(r), MAROON), (r + 0.5, 6.4, str(r), MUTED)]
        for w in range(1, 7):
            b = box(w + 0.05, 6.05 - r, w + 0.95, 6.95 - r)
            polys.append((b[:4], GOLD if event(r, w) else PLAIN_FILL))
            labels.append((w + 0.5, 6.5 - r, str(r + w), INK if event(r, w) else MUTED))
    return dict(x=(0, 7.2), y=(-0.2, 6.9), axes=False, polys=polys, paths=paths, labels=labels, aspect=1.25)


# ------------------------------------------------------------------ Lesson 10.1
def lesson_10_1():
    d = Deck(COURSE, "Counting without listing", "Week 10 · Lesson 10.1")
    secs = ["Step by step", "Separate groups", "Arrangements", "Selections"]

    d.title_slide("Counting without listing", TOPIC, notes="""
[0:00–0:40] Welcome to Week 10 and to a new topic: probability. For the next two weeks we deal with chance. But before we can say how likely something is, we often have to count. How many passwords are possible? How many teams? How many finishing orders in a race? You could write a list, but not if there are millions. In this lesson, you'll learn to count without a list.""")

    d.outline(secs, notes="""
[0:40–0:55] Four parts: choices one after another, choices from separate groups, arrangements where the order matters, and selections where it doesn't.""")

    d.frame("Choices one after another", [
        ("cols", [
            ("bullets", [
                "3 shirts and 2 pairs of pants.",
                "For **each** shirt there are 2 pairs of pants.",
                "So there are 3 · 2 = **6 outfits**.",
                "Each path through the tree is one outfit.",
            ], 22),
        ], [
            ("plot", 3.7, dict(x=(0, 9), y=(0, 10), axes=False,
                               paths=[([(0.6, 5), (3.8, y)], MAROON, 3) for y in (8.3, 5, 1.7)] + [([(3.8, y), (7.2, y + s)], ORANGE_INK, 3) for y in (8.3, 5, 1.7) for s in (0.8, -0.8)],
                               points=[(0.6, 5, "", "left")] + [(3.8, y, "", "left") for y in (8.3, 5, 1.7)] + [(7.2, y + s, "", "left") for y in (8.3, 5, 1.7) for s in (0.8, -0.8)],
                               labels=[(2, 9.2, "shirt", MAROON), (5.6, 9.7, "pants", ORANGE_INK)] + [(8.2, y + s, str(k), INK) for k, (y, s) in enumerate([(y, s) for y in (8.3, 5, 1.7) for s in (0.8, -0.8)], 1)], aspect=1.35)),
        ]),
    ], section=secs[0], notes="""
[0:55–2:00] Start small. You have 3 shirts and 2 pairs of pants. How many outfits? Look at the tree. First you choose a shirt: three branches. Then, for each shirt, you choose the pants: two branches each. Count the ends on the right: 6. And you don't have to draw it. 3 times 2 is 6.""")

    d.frame("Theorem: the multiplication principle", [
        ("block", "block", "A choice in k steps, with n₁, n₂, … options", [
            "If the number of options in each step does not depend on the earlier choices, the number of results is",
            ("eq", r"n_1 \cdot n_2 \cdots n_k", "n₁ · n₂ · … · n_k"),
        ], 22),
        ("block", "example", "PIN codes with 4 digits", [
            "Digits may repeat: 10 · 10 · 10 · 10 = **10,000**.",
            "All digits different: 10 · 9 · 8 · 7 = **5,040**. After each digit, one option fewer is left.",
        ], 21),
    ], section=secs[0], notes="""
[2:00–3:25] This is the multiplication principle. If you choose in several steps, multiply the number of options. There's one condition: the number of options in a step must not depend on what you chose before.
Take a PIN with 4 digits. If digits may repeat, each place has 10 options, so there are 10,000 PINs. If all digits must be different, the second place has only 9 options, then 8, then 7. Which 9 depends on the first digit. But it's always 9. So we can multiply: 5,040.""")

    d.frame("License plates", [
        ("text", "A plate has 3 letters followed by 4 digits. How many plates are there?", 23),
        ("eq", r"26 \cdot 26 \cdot 26 \cdot 10 \cdot 10 \cdot 10 \cdot 10 = 26^3 \cdot 10^4", "26³ · 10⁴", 28),
        ("eq", r"= 17576 \cdot 10000 = 175760000", "175,760,000", 28),
        ("text", "More than **175 million**. This is why you want a formula and not a list.", 23),
    ], section=secs[0], notes="""
[3:25–4:05] One more. A license plate has 3 letters and then 4 digits. That's 26 times 26 times 26, times 10 to the fourth. More than 175 million. Nobody wants to write that list, and you don't have to.""")

    d.frame("Or: separate groups", [
        ("cols", [
            ("block", "block", "Theorem: the addition principle", [
                "No common items: **|A ∪ B| = |A| + |B|**",
                "With an overlap: **|A ∪ B| = |A| + |B| − |A ∩ B|**",
            ], 19),
            ("text", "From 1 to 100, how many numbers can be divided by 2 or by 5?", 20),
            ("eq", "50 + 20 - 10 = 60", "50 + 20 − 10 = 60", 26),
        ], [
            ("venn", "AuB", 3.3, {"A-B": "40", "AB": "10", "B-A": "10", "out": "40"}),
        ]),
    ], section=secs[1], notes="""
[4:05–5:25] The word "and" leads to a product. What about "or"? Then you add. But only if the two groups have nothing in common.
If they overlap, you count the common items twice, so subtract them once. You know this from Lesson 2.2.
Example: how many numbers from 1 to 100 can be divided by 2 or by 5? 50 can be divided by 2, and 20 by 5. But 10 of them, like 10, 20 and 30, can be divided by both. So 50 plus 20 minus 10 is 60.""")

    d.frame("At least one? Count the opposite", [
        ("text", "How many 3-digit PINs have **at least one** repeated digit?", 23),
        ("table", ["What", "Count"], [
            ["all PINs", "10 · 10 · 10 = 1000"],
            ["no digit repeats", "10 · 9 · 8 = 720"],
            ["at least one repeat", "1000 − 720 = **280**"],
        ], [5, 5.5]),
        ("text", "When you read “at least one”, try the opposite first.", 23),
    ], section=secs[1], notes="""
[5:25–6:20] Here's a trick you'll use all week. How many 3-digit PINs have at least one repeated digit? The repeat could be in the first two places, or the last two, or all three could be the same. That's messy.
So count the opposite: no repeats at all. That's 10 times 9 times 8, which is 720. There are 1,000 PINs in total. So 280 have a repeat. Whenever you read "at least one", think of the opposite.""")

    d.frame("Arrangements and factorials", [
        ("text", "Five runners. In how many orders can they finish?", 22),
        ("eq", r"5 \cdot 4 \cdot 3 \cdot 2 \cdot 1 = 5! = 120", "5! = 120", 28),
        ("block", "block", "Factorial", [
            "n! = n · (n − 1) · … · 2 · 1 counts the orders of n different items. By agreement, 0! = 1.",
        ], 21),
        ("block", "example", "Letters that repeat: DATA", [
            ("eq", r"\frac{4!}{2!} = \frac{24}{2} = 12 \qquad \text{the two A's look the same}", "4!/2! = 12"),
        ], 21),
    ], section=secs[2], notes="""
[6:20–7:40] Now arrangements. Five runners finish a race. The first place has 5 options, the second has 4, and so on. 5 times 4 times 3 times 2 times 1 is 120. We write it as 5 with an exclamation mark, and call it 5 factorial. And 0 factorial is 1. There's one way to arrange nothing.
A small twist: how many ways are there to arrange the letters of the word DATA? Four letters would give 24. But the two A's look the same, so each word is counted twice. 24 divided by 2 is 12.""")

    d.frame("Theorem: permutations", [
        ("block", "block", "Ordered lists of r items from n different items", [
            ("eq", r"P(n, r) = n(n - 1)\cdots(n - r + 1) = \frac{n!}{(n - r)!}", "P(n, r) = n!/(n − r)!"),
        ], 22),
        ("block", "example", "Gold, silver and bronze for 5 runners", [
            ("eq", r"P(5, 3) = 5 \cdot 4 \cdot 3 = 60 \qquad \frac{5!}{2!} = \frac{120}{2} = 60", "P(5, 3) = 60"),
        ], 22),
        ("text", "**Why:** n options for the first place, n − 1 for the second, and so on, for r places.", 22),
    ], section=secs[2], notes="""
[7:40–8:50] Often you don't arrange all items. Five runners, but only three medals. That's 5 times 4 times 3, and then you stop: 60. We call such an ordered list a permutation, and write P of 5 and 3.
In general, start at n and multiply r factors, each one smaller by 1. You can also write it with factorials: 5 factorial divided by 2 factorial. The rest cancels.""")

    d.frame("What if the order does not matter?", [
        ("cols", [
            ("bullets", [
                "Choose 3 of 5 runners for a **team**.",
                "“Ana, Ben, Carl” and “Carl, Ana, Ben” are the same team.",
                "Each team is on the list of 60 exactly **3! = 6 times**.",
                "So there are 60 / 6 = **10 teams**.",
            ], 22),
        ], [
            ("table", ["Six lists, one team"], [["Ana, Ben, Carl"], ["Ana, Carl, Ben"], ["Ben, Ana, Carl"], ["Ben, Carl, Ana"], ["Carl, Ana, Ben"], ["Carl, Ben, Ana"]], [5.6]),
        ]),
    ], section=secs[3], notes="""
[8:50–10:00] Now choose 3 of the 5 runners for a team. Is that 60 again? No. In a team, nobody is first or second. Ana, Ben and Carl is the same team as Carl, Ana and Ben.
Look at the table. One team appears in six different orders, because three names can be arranged in 3 factorial ways. So our list of 60 counts every team six times. Divide by 6: there are 10 teams.""")

    d.frame("Theorem: combinations", [
        ("block", "block", "Groups of r items from n different items, order does not matter", [
            ("eq", r"\binom{n}{r} = \frac{P(n, r)}{r!} = \frac{n!}{r!\,(n - r)!}", "C(n, r) = n!/(r!(n − r)!)"),
        ], 22),
        ("block", "example", "3 of 10 students for a contest", [
            ("eq", r"\binom{10}{3} = \frac{10 \cdot 9 \cdot 8}{3 \cdot 2 \cdot 1} = \frac{720}{6} = 120", "C(10, 3) = 120"),
        ], 22),
        ("text", "Read it as “n choose r”. Short way: r factors going down from n, divided by r!.", 22),
    ], section=secs[3], notes="""
[10:00–11:15] That's the formula for combinations. Take the ordered lists and divide by r factorial. The symbol with the tall brackets is read as n choose r.
A class of 10 sends 3 students to a contest. Write three factors going down from 10: 10, 9, 8. Divide by 3 times 2 times 1. That's 720 over 6, so 120 teams.""")

    d.frame("Two groups, and a shortcut", [
        ("block", "example", "2 of 5 programmers and 1 of 4 designers", [
            ("eq", r"\binom{5}{2} \cdot \binom{4}{1} = 10 \cdot 4 = 40", "10 · 4 = 40"),
        ], 21),
        ("block", "block", "Theorem: choosing is the same as leaving out", [
            ("eq", r"\binom{n}{r} = \binom{n}{n - r} \qquad \binom{10}{8} = \binom{10}{2} = \frac{10 \cdot 9}{2} = 45", "C(10, 8) = C(10, 2) = 45"),
            "Taking 8 of 10 items means leaving 2.",
        ], 21),
    ], section=secs[3], notes="""
[11:15–12:20] You can combine the rules. A project needs 2 of 5 programmers and 1 of 4 designers. Choose the programmers: 10 ways. Choose the designer: 4 ways. And means multiply: 40.
And a shortcut. How many ways are there to choose 8 of 10? Don't multiply eight factors. If you take 8, you leave 2. So it's the same as 10 choose 2, which is 45.""")

    d.frame("Ask two questions", [
        ("table", ["Situation", "Again?", "Order?", "Count"], [
            ["3-digit code", "yes", "yes", "10³ = 1000"],
            ["3 medals, 10 runners", "no", "yes", "P(10, 3) = 720"],
            ["team of 3 from 10", "no", "no", "C(10, 3) = 120"],
        ], [4.3, 1.9, 1.9, 4]),
        ("bullets", [
            "Can an item be used **again**?",
            "Does the **order** matter? Swap two items: do you get a different result?",
        ], 22),
    ], section=secs[3], notes="""
[12:20–13:10] Which formula do you need? Ask two questions. First: can an item be used again? In a code, yes. Second: does the order matter? Swap two items and see if the result is different. If you swap gold and silver, that's a different result. If you swap two people in a team, it's the same team.""")

    d.frame("AI connection: how many texts?", [
        ("bullets", [
            "A language model builds texts from small pieces, called **tokens**.",
            "Suppose its list has 50,000 tokens. Texts of 3 tokens:",
        ], 22),
        ("eq", r"50000^3 = 1.25 \cdot 10^{14}", "1.25 · 10¹⁴", 28),
        ("bullets", [
            "Texts of 20 tokens: about 10⁹⁴. No computer can store a table with all of them.",
            "So a model **learns patterns** and gives each next token a probability.",
        ], 22),
    ], notes="""
[13:10–14:10] What does this have to do with AI? A language model builds its texts from small pieces, called tokens. Say it knows 50,000 of them. Then there are already more than 100 trillion texts with only three tokens. With 20 tokens, the number has 94 digits.
You can't store a table with all possible texts. That's why a model has to learn patterns, and give each next token a probability. We'll come back to that in Lesson 10.3.""")

    d.frame("Counting in Python", [
        ("cols", [
            ("bullets", [
                "**math.perm** counts ordered lists, **math.comb** counts groups.",
                "**itertools** builds the whole list, so you can check a small case.",
            ], 22),
        ], [
            ("code", "import math\nfrom itertools import combinations\n\nprint(math.perm(5, 3))\nprint(math.comb(5, 3))\nteams = [*combinations(\"ABCDE\", 3)]\nprint(len(teams), teams[0])", "60\n10\n10 ('A', 'B', 'C')"),
        ]),
    ], notes="""
[14:10–14:45] In Python, perm counts ordered lists and comb counts groups. With itertools you can also build the full list and check: there really are 10 teams of 3 from 5 letters.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: officers and groups in a club of 9.",
        ], 20),
        ("bullets", [
            "And: multiply. Or: add, and subtract the overlap.",
            "At least one: count the opposite.",
            "Order matters: permutations. Order does not matter: divide by r!.",
        ], 20),
    ], notes="""
[14:45–15:20] Your turn. Do the check questions, run the Python tutorial, and count the officers and groups of a club.
Remember: and means multiply, or means add. For at least one, count the opposite. And always ask if the order matters. In the next lesson, we divide two counts, and get a probability.""")
    return d


# ------------------------------------------------------------------ Lesson 10.2
def lesson_10_2():
    d = Deck(COURSE, "The rules of probability", "Week 10 · Lesson 10.2")
    secs = ["Outcomes and events", "Counting", "Basic rules", "Rules that follow"]

    d.title_slide("The rules of probability", TOPIC, notes="""
[0:00–0:30] In this lesson, we give chance a number. You'll learn what a probability is, how to find it by counting, and a few simple rules. Everything else about probability follows from these rules.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: outcomes and events, probability by counting, the basic rules, and the rules that follow from them.""")

    d.frame("Sample space and event", [
        ("block", "block", "Two sets", [
            "The **sample space** S is the set of all possible outcomes.",
            "An **event** is a subset of S. It happens if the outcome is in it.",
        ], 21),
        ("table", ["Set", "In words", "One die: A = even, B = more than 3"], [
            ["A ∪ B", "A or B (or both)", "{2, 4, 5, 6}"],
            ["A ∩ B", "A and B", "{4, 6}"],
            ["A′", "not A", "{1, 3, 5}"],
        ], [2, 4, 6.1]),
    ], section=secs[0], notes="""
[0:45–2:05] Roll a die. You don't know what will happen, but you know what can happen: 1, 2, 3, 4, 5 or 6. That set is called the sample space.
An event is a part of it. For example, "the number is even" is the set 2, 4, 6. The event happens if the outcome is in that set.
So events are sets, and you already know how to work with sets. A union means "or". An intersection means "and". And a complement means "not".""")

    d.frame("Probability by counting", [
        ("block", "block", "If all outcomes are equally likely", [
            ("eq", r"P(A) = \frac{|A|}{|S|} = \frac{\text{outcomes in } A}{\text{all outcomes}}", "P(A) = |A|/|S|"),
        ], 22),
        ("block", "example", "One die", [
            ("eq", r"P(\text{even}) = \frac{3}{6} = 0.5 \qquad P(\text{more than 4}) = \frac{2}{6} \approx 0.333", "0.5 and 0.333"),
            "P(7) = 0: impossible. P(less than 10) = 1: certain.",
        ], 21),
    ], section=secs[1], notes="""
[2:05–3:10] If all outcomes are equally likely, a probability is just a fraction. On top, the number of outcomes you want. Below, the number of all outcomes.
For a die, the probability of an even number is 3 out of 6. More than 4 means 5 or 6, so 2 out of 6. An event that can't happen has the probability 0. An event that always happens has the probability 1.""")

    d.frame("The sum of two dice", [
        ("cols", [
            ("bullets", [
                "6 · 6 = 36 outcomes, all equally likely.",
                "Six of them have the sum 7.",
            ], 22),
            ("eq", r"P(\text{sum is 7}) = \frac{6}{36} = \frac{1}{6} \approx 0.167", "6/36 = 1/6", 25),
            ("eq", r"P(\text{sum is 12}) = \frac{1}{36} \approx 0.028", "1/36", 25),
        ], [
            ("plot", 4.1, dice(lambda r, w: r + w == 7)),
        ]),
    ], section=secs[1], notes="""
[3:10–4:25] Now roll two dice, a red one and a white one. By the multiplication principle there are 36 outcomes. In this table, the row is the red die and the column is the white die. The number in each box is the sum.
Where is the sum 7? On this diagonal: six boxes. So the probability is 6 out of 36, one sixth. A sum of 12 needs two sixes. That's only one box, so 1 out of 36.
On the lesson page you can slide through all the sums.""")

    d.frame("Are the outcomes equally likely?", [
        ("block", "alert", "A common mistake", [
            "The sum can be 2, 3, …, 12. That is 11 results, but P(sum is 7) is **not** 1/11. The 11 sums are not equally likely. The 36 pairs are.",
        ], 22),
        ("block", "example", "10 USB drives, 3 are broken. You take 2. Do both work?", [
            ("eq", r"P(\text{both work}) = \frac{\binom{7}{2}}{\binom{10}{2}} = \frac{21}{45} = \frac{7}{15} \approx 0.467", "21/45 = 7/15"),
        ], 21),
    ], section=secs[1], notes="""
[4:25–5:45] Be careful with one thing. The sums go from 2 to 12, so there are 11 of them. But the probability of 7 isn't 1 over 11, because the sums are not equally likely. Always count outcomes that are.
Here's an example with combinations. A box has 10 USB drives, and 3 are broken. You take 2 without looking. There are 10 choose 2, so 45 pairs. Pairs of working drives: 7 choose 2, so 21. 21 out of 45 is about 47%.""")

    d.frame("The basic rules (axioms)", [
        ("block", "block", "These hold for every kind of probability", [
            "1. No probability is negative: P(A) ≥ 0.",
            "2. Something must happen: P(S) = 1.",
            "3. If A and B are **disjoint**, then P(A ∪ B) = P(A) + P(B).",
        ], 23),
        ("block", "example", "A spinner: red 0.5, blue 0.3, gold the rest", [
            ("eq", r"P(\text{gold}) = 1 - 0.5 - 0.3 = 0.2 \qquad P(\text{red or gold}) = 0.5 + 0.2 = 0.7", "0.2 and 0.7"),
        ], 21),
    ], section=secs[2], notes="""
[5:45–7:05] Often the outcomes are not equally likely. Think of the weather, or of a bent coin. What can we still say? Three things. No probability is negative. The whole sample space has the probability 1, because something must happen. And if two events can't happen together, their probabilities add. We call such events disjoint.
A spinner stops on red with 0.5, on blue with 0.3, and on gold with the rest. The rest is 0.2. And red or gold? They're disjoint, so add: 0.7.""")

    flips = [1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1]
    share = [(i + 1, sum(flips[:i + 1]) / (i + 1)) for i in range(len(flips))]
    d.frame("What does a probability of 0.3 mean?", [
        ("cols", [
            ("bullets", [
                "It is about the **long run**: in many tries, the event happens in about 30% of them.",
                "In 10 tries you may see anything.",
                "**Relative frequency**: how often it happened, divided by the number of tries. Use it to estimate a probability from data.",
            ], 21),
        ], [
            ("plot", 3.8, dict(x=(-4, 41), y=(-0.12, 1.1), tick=0, paths=[(share, MAROON, 2.5)], dashes=[((0, 0.5), (41, 0.5))],
                               labels=[(24, 0.95, "share of heads in 40 flips", MAROON), (-2.2, 0.5, "0.5", INK), (-2.2, 1, "1", INK), (37, 0.07, "flips", MUTED)], aspect=1.4)),
        ]),
    ], section=secs[2], notes="""
[7:05–8:15] What does it mean that blue has the probability 0.3? It doesn't tell you what happens next. It tells you about the long run. If you spin 10,000 times, about 30% of the spins stop on blue.
In this graph, someone flips a fair coin 40 times. After each flip, we draw the share of heads so far. At the start it jumps a lot. Then it settles near one half.
You can use this the other way around. Count how often something happened, divide by the number of tries, and you have an estimate of the probability.""")

    d.frame("Theorem: the complement rule", [
        ("eq", r"P(A') = 1 - P(A)", "P(A′) = 1 − P(A)", 32),
        ("text", "**Why:** A and A′ are disjoint, and together they are everything.", 21),
        ("block", "example", "Roll a die 4 times. How likely is at least one 6?", [
            "Opposite: no 6 in any roll. That is 5⁴ = 625 of 6⁴ = 1296 results.",
            ("eq", r"P(\text{at least one 6}) = 1 - \frac{625}{1296} = \frac{671}{1296} \approx 0.518", "1 − 625/1296 ≈ 0.518"),
        ], 21),
    ], section=secs[3], notes="""
[8:15–9:35] The first rule that follows: the probability of "not A" is 1 minus the probability of A. That's because A and its complement cover everything, and they don't overlap.
Now use the trick from the last lesson. Roll a die four times. How likely is at least one 6? Take the opposite: no 6 at all. Each roll has 5 good results, so 5 to the fourth is 625, out of 1,296. 1 minus that is about 0.518. So it's a little more likely than not.""")

    d.frame("Theorem: the addition rule", [
        ("cols", [
            ("eq", r"P(A \cup B) = P(A) + P(B) - P(A \cap B)", "P(A) + P(B) − P(A ∩ B)", 22),
            ("text", "**Why:** the overlap is counted twice, so subtract it once.", 20),
            ("text", "One card from 52: a heart **or** a face card?", 20),
            ("eq", r"\frac{13}{52} + \frac{12}{52} - \frac{3}{52} = \frac{22}{52} \approx 0.423", "22/52 ≈ 0.423", 25),
        ], [
            ("venn", "AuB", 3.4, {"A-B": "10", "AB": "3", "B-A": "9", "out": "30", "U": "S"}),
        ]),
    ], section=secs[3], notes="""
[9:35–10:55] What if the events are not disjoint? Then the overlap is counted twice, and we subtract it once. It's the same idea as in counting.
Draw one card. How likely is a heart or a face card? There are 13 hearts and 12 face cards. But the jack, queen and king of hearts are both. So 13 plus 12 minus 3 is 22 cards out of 52. That's about 42%.""")

    d.frame("Phone or laptop?", [
        ("block", "example", "60% study on a phone, 45% on a laptop, 25% on both", [
            "On a phone **or** a laptop: 0.60 + 0.45 − 0.25 = **0.80**",
            "On **neither**: 1 − 0.80 = **0.20**",
            "On a phone **only**: 0.60 − 0.25 = **0.35**",
        ], 23),
        ("block", "block", "Theorem: smaller events are less likely", [
            "If A ⊆ B, then P(A) ≤ P(B). So “A and B” is never more likely than A alone. Use this to check your answers.",
        ], 22),
    ], section=secs[3], notes="""
[10:55–12:10] In a class, 60% study on a phone, 45% on a laptop, and 25% on both. How many use at least one of the two? 60 plus 45 minus 25: 80%. Neither? The rest: 20%. Only a phone? Take away those who use both: 35%.
And a rule for checking. If one event is part of another one, it can't be more likely. So "A and B" is never more likely than A alone. If your answer says it is, look for the mistake.""")

    d.frame("AI connection: an image classifier", [
        ("text", "A model that recognizes animals gives a probability to **every** label:", 22),
        ("table", ["Label", "cat", "dog", "rabbit", "other"], [["Probability", "0.62", "0.25", "0.08", "0.05"]], [3, 2.2, 2.2, 2.2, 2.2]),
        ("bullets", [
            "The labels are disjoint, and the numbers add up to 1.",
            "P(not a cat) = 1 − 0.62 = **0.38**, and P(cat or dog) = 0.62 + 0.25 = **0.87**.",
            "If no label is above 0.5, an app can ask a person instead of guessing.",
        ], 22),
    ], notes="""
[12:10–13:10] Here's where you see this in AI. A model that recognizes animals doesn't just say "cat". It gives a probability to every label. The labels are disjoint, and the numbers add up to 1. Exactly our basic rules.
So you can compute with them. Not a cat: 0.38. Cat or dog: 0.87. And if no label is clearly ahead, the app can ask a person instead of guessing.""")

    d.frame("Count or simulate in Python", [
        ("cols", [
            ("bullets", [
                "List the whole sample space with **product**.",
                "Keep the outcomes in the event.",
                "Divide the two counts.",
            ], 22),
        ], [
            ("code", "from itertools import product\n\nS = list(product(range(1, 7), repeat=2))\nA = [(a, b) for a, b in S if a + b == 7]\nprint(len(A), \"of\", len(S))\nprint(round(len(A) / len(S), 3))", "6 of 36\n0.167"),
        ]),
    ], notes="""
[13:10–13:45] In Python, product builds the whole sample space. Then keep the pairs with the sum 7, and divide. 6 of 36. On the lesson page, you'll also let the computer roll the dice 100,000 times, and compare.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: two events with two dice.",
        ], 20),
        ("bullets", [
            "Equally likely outcomes: count and divide.",
            "Probabilities are between 0 and 1, and all outcomes together have 1.",
            "Not: 1 minus. Or: add, minus the overlap.",
            "A probability describes the long run.",
        ], 20),
    ], notes="""
[13:45–14:20] Your turn. Do the check questions, run the tutorial, and find four probabilities with two dice.
Remember: count and divide if the outcomes are equally likely. For "not", take 1 minus. For "or", add and subtract the overlap. Next, we ask: what happens to a probability when you learn something new?""")
    return d


# ------------------------------------------------------------------ Lesson 10.3
def lesson_10_3():
    d = Deck(COURSE, "Conditional probability and independence", "Week 10 · Lesson 10.3")
    secs = ["Information changes a probability", "Multiply along the path", "Split into cases", "Independence"]

    d.title_slide("Conditional probability and independence", TOPIC, notes="""
[0:00–0:30] You look out of the window and see dark clouds. Now you think that rain is more likely than before. The weather didn't change in that second, but your information did. In this lesson, we compute with that. And we find out when information changes nothing.""")

    d.outline(secs, notes="""
[0:30–0:50] Four parts: conditional probability, the multiplication rule, splitting into cases, and independence.""")

    d.frame("Information changes the sample space", [
        ("cols", [
            ("bullets", [
                "A die is rolled behind a screen: P(6) = 1/6.",
                "You learn: “The number is even.”",
                "Only 2, 4 and 6 are left.",
                "Now the probability of a 6 is **1/3**.",
            ], 22),
        ], [
            ("plot", 3.0, dict(x=(0, 6.4), y=(0, 5), axes=False,
                               polys=[(box(k + 0.25, 3, k + 1.05, 4.3)[:4], PLAIN_FILL) for k in range(6)] + [(box(k + 0.25, 0.6, k + 1.05, 1.9)[:4], GOLD if k == 5 else GOLD_FILL) for k in (1, 3, 5)],
                               labels=[(k + 0.65, 3.65, str(k + 1), INK) for k in range(6)] + [(k + 0.65, 1.25, str(k + 1), INK) for k in (1, 3, 5)] + [(3.2, 2.45, "we know: even", MAROON)], aspect=1.6)),
        ]),
    ], section=secs[0], notes="""
[0:50–1:55] Someone rolls a die behind a screen. How likely is a 6? One sixth. Now they tell you: the number is even. The outcomes 1, 3 and 5 are gone. 2, 4 and 6 are left, and they're still equally likely. So now the probability of a 6 is one third.
The die is the same. Only your information is different. We call this a conditional probability.""")

    d.frame("Definition: conditional probability", [
        ("block", "block", "The probability of A given B, if P(B) > 0", [
            ("eq", r"P(A \mid B) = \frac{P(A \cap B)}{P(B)}", "P(A | B) = P(A ∩ B)/P(B)"),
        ], 22),
        ("text", "The condition B is the new sample space. Of A, only the part inside B is left.", 22),
        ("block", "example", "A = “6”, B = “even”", [
            ("eq", r"P(A \mid B) = \frac{1/6}{3/6} = \frac{1}{3}", "1/3"),
        ], 21),
    ], section=secs[0], notes="""
[1:55–3:00] Here's the definition. The vertical bar is read as "given". The probability of A given B is the probability of both, divided by the probability of B.
Why divide by P of B? Because B is now our whole world. Everything outside B is gone. Check it with the die: the probability of "6 and even" is one sixth. The probability of "even" is three sixths. One sixth divided by three sixths is one third.""")

    d.frame("Read it from a table", [
        ("table", ["", "Passed", "Failed", "Total"], [
            ["Reviewed", "54", "6", "60"],
            ["Did not review", "24", "16", "40"],
            ["Total", "78", "22", "100"],
        ], [4, 2.6, 2.6, 2.6]),
        ("eq", r"P(\text{passed}) = \frac{78}{100} = 0.78", "0.78", 24),
        ("eq", r"P(\text{passed} \mid \text{reviewed}) = \frac{54}{60} = 0.9 \qquad P(\text{passed} \mid \text{did not}) = \frac{24}{40} = 0.6", "0.9 and 0.6", 24),
    ], section=secs[0], notes="""
[3:00–4:20] Most of the time, your data comes in a table. 100 students took a test. Some reviewed before, some didn't. Overall, 78 of 100 passed.
Now add a condition. Given that a student reviewed, look only at the first row. 54 of 60 passed: 0.9. Given that a student did not review, look only at the second row: 24 of 40, so 0.6. The condition tells you which row to look at, and which total to divide by.""")

    d.frame("The order matters", [
        ("block", "alert", "Two different questions", [
            ("eq", r"P(\text{passed} \mid \text{reviewed}) = \frac{54}{60} = 0.9", "0.9"),
            ("eq", r"P(\text{reviewed} \mid \text{passed}) = \frac{54}{78} \approx 0.692", "0.692"),
        ], 21),
        ("bullets", [
            "The same 54 students are on top. The group below is a different one.",
            "Mixing up the two is one of the most common mistakes with probabilities.",
            "Inside a condition the old rules still work: P(A′ | B) = 1 − P(A | B).",
        ], 21),
    ], section=secs[0], notes="""
[4:20–5:30] Now a warning. "Passed, given reviewed" and "reviewed, given passed" are two different questions. In both cases, the same 54 students are on top. But in the first one you divide by the 60 who reviewed, and in the second one by the 78 who passed. 0.9 and 0.69.
People mix this up all the time, in the news and even in court. The next lesson shows how to get from one to the other.""")

    d.frame("Theorem: the multiplication rule", [
        ("eq", r"P(A \cap B) = P(B) \cdot P(A \mid B)", "P(A ∩ B) = P(B) · P(A | B)", 28),
        ("block", "example", "Two aces from a deck of 52, without putting the first back", [
            ("eq", r"\frac{4}{52} \cdot \frac{3}{51} = \frac{1}{221} \approx 0.0045", "1/221 ≈ 0.0045"),
        ], 21),
        ("block", "example", "Three working USB drives from a box with 7 good ones out of 10", [
            ("eq", r"\frac{7}{10} \cdot \frac{6}{9} \cdot \frac{5}{8} = \frac{7}{24} \approx 0.292", "7/24 ≈ 0.292"),
        ], 21),
    ], section=secs[1], notes="""
[5:30–6:55] Multiply the definition by P of B, and you get the multiplication rule. The probability of both is the probability of the first, times the probability of the second given the first.
Draw two cards. How likely are two aces? The first is an ace with 4 out of 52. Now one ace is gone. So the second is an ace with 3 out of 51. Multiply: about 0.0045.
It works for three steps, too. In our box, 7 of 10 drives work. Take three. 7 over 10, times 6 over 9, times 5 over 8. That's about 0.29. Each factor knows what happened before.""")

    d.frame("Theorem: total probability", [
        ("cols", [
            ("eq", r"P(A) = P(B)\,P(A \mid B) + P(B')\,P(A \mid B')", "P(B)P(A | B) + P(B′)P(A | B′)", 21),
            ("text", "Machine 1 makes 70% of the chips, 2% of them faulty. Machine 2 makes 30%, 5% faulty.", 20),
            ("text", "Multiply along each path, then add the paths to “faulty”:", 20),
            ("eq", "0.014 + 0.015 = 0.029", "0.029", 26),
        ], [
            ("plot", 4.0, dict(prob_tree(("machine 1", "machine 2"), ("faulty", "good"), ("0.7", "0.3", "0.02", "0.98", "0.05", "0.95"), ("0.014", "0.015")), aspect=1.42)),
        ]),
    ], section=secs[2], notes="""
[6:55–8:30] Sometimes you don't know a probability directly, but you know it in each case. Then split into cases.
Two machines make chips. Machine 1 makes 70% of them, and 2% of its chips are faulty. Machine 2 makes 30%, and 5% are faulty. What share of all chips is faulty?
Draw a tree. Multiply along each path. 0.7 times 0.02 is 0.014. 0.3 times 0.05 is 0.015. Both paths lead to "faulty", and they're disjoint, so add: 0.029. So 2.9% of all chips are faulty.
That's the theorem of total probability. With more cases, add more paths. Just make sure that the cases cover everything and don't overlap.""")

    d.frame("Independent events", [
        ("text", "The red die shows 6. Does that help you to guess the white one? **No.**", 21),
        ("block", "block", "A and B are independent if", [
            ("eq", r"P(A \cap B) = P(A) \cdot P(B)", "P(A ∩ B) = P(A) · P(B)"),
            "This says the same as P(A | B) = P(A), if P(B) > 0.",
        ], 21),
        ("table", ["One die, A = even", "P(both)", "Product", "Independent?"], [
            ["B = at most 4", "2/6 = 1/3", "1/2 · 4/6 = 1/3", "yes"],
            ["C = at most 3", "1/6", "1/2 · 3/6 = 1/4", "no"],
        ], [3.8, 2.6, 3.4, 2.3]),
    ], section=secs[3], notes="""
[8:30–10:05] Now the opposite case: information that changes nothing. You roll a red and a white die. The red one shows 6. What do you know about the white one? Nothing new.
We call two events independent if the probability of both is the product of the two probabilities. If you divide by P of B, this says: A given B is as likely as A.
You can't always see it. Take one die. "Even" and "at most 4": both happen for 2 and 4, so one third. The product is one half times two thirds, also one third. Independent! But "even" and "at most 3" are not: one sixth against one fourth. So don't trust your feeling. Compute both sides.""")

    def columns(b, u, v, c):
        n = 1.0
        return dict(x=(-0.12, 1.12), y=(-0.22, 1.12), axes=False,
                    polys=[(box(0, 0, b, u)[:4], MAROON_FILL), (box(b, 0, 1, v)[:4], ORANGE_FILL)],
                    paths=[(box(0, 0, n, n), INK, 1.75), ([(b, 0), (b, 1)], INK, 1.75)],
                    labels=[(b / 2, -0.11, "B", MAROON), ((1 + b) / 2, -0.11, "not B", ORANGE_INK), (b / 2, u / 2, str(u), INK), ((1 + b) / 2, v / 2, str(v), INK), (0.5, 0.92, c, MAROON)], aspect=1.25)
    d.frame("Independence in a picture", [
        ("cols", [
            ("plot", 3.0, columns(0.4, 0.8, 0.3, "")),
            ("text", "Different heights: B tells you something about A. **Not independent.**", 20),
        ], [
            ("plot", 3.0, columns(0.4, 0.5, 0.5, "")),
            ("text", "Same height: A is as likely with B as without it. **Independent.**", 20),
        ]),
        ("text", "Theorem: if A and B are independent, then A and B′ are independent too.", 21),
    ], section=secs[3], notes="""
[10:05–11:15] Here's a picture of it. The square is everything, with area 1. The left column is B, the right column is not B. The filled part is A.
On the left, A fills 80% of one column, but only 30% of the other. So it matters a lot if B happened. On the right, both columns are filled to the same height. B tells you nothing about A. That's independence.
And you can see the theorem, too. If B tells you nothing, then "not B" tells you nothing either.""")

    d.frame("Disjoint is not independent", [
        ("block", "alert", "Two words that sound similar", [
            "**Disjoint** is about adding: P(A ∪ B) = P(A) + P(B).",
            "**Independent** is about multiplying: P(A ∩ B) = P(A) · P(B).",
        ], 22),
        ("text", "If two possible events are disjoint and one happens, the other becomes **impossible**. That is a lot of information, so they are not independent.", 22),
    ], section=secs[3], notes="""
[11:15–12:00] Please don't mix up "disjoint" and "independent". Disjoint means: they can't both happen. Independent means: one tells you nothing about the other.
If two events are disjoint and one happens, you know for sure that the other didn't. That's the strongest information you can get. So disjoint events are not independent, unless one of them is impossible anyway.""")

    d.frame("Theorem: at least one success", [
        ("block", "block", "n independent tries, each works with the probability p", [
            ("eq", r"P(\text{at least once}) = 1 - (1 - p)^n", "1 − (1 − p)ⁿ"),
        ], 22),
        ("block", "example", "3 disks, each fails within a year with the probability 0.1", [
            "All three fail: 0.1³ = **0.001**. Only then is the data lost.",
            "At least one fails: 1 − 0.9³ = **0.271**.",
        ], 21),
        ("text", "This needs independence. One flood can destroy three disks in the same room.", 21),
    ], section=secs[3], notes="""
[12:00–13:20] Independence makes repeated tries easy. "At least once" is the opposite of "never". And "never" means: it fails every time. So take 1 minus p, multiply it by itself n times, and subtract from 1.
You keep your data on 3 disks. Each fails with the probability 0.1. All three fail with 0.1 to the third, that's 1 in 1,000. At least one fails with 0.271, so you'll probably replace one at some point.
But this only works if the disks fail independently. If they're all in one room, one flood takes all three.""")

    d.frame("AI connection: predicting the next word", [
        ("text", "In a collection of texts, “good” appears 100 times:", 21),
        ("table", ["Next word", "morning", "luck", "night"], [["Count", "60", "25", "15"], ["P(word | good)", "0.60", "0.25", "0.15"]], [4, 2.6, 2.6, 2.6]),
        ("eq", r"P(\text{good morning}) = P(\text{good}) \cdot P(\text{morning} \mid \text{good}) = 0.02 \cdot 0.6 = 0.012", "0.02 · 0.6 = 0.012", 23),
        ("text", "A large language model does this for long texts: one factor per word, and each factor depends on **everything** before it.", 21),
    ], notes="""
[13:20–14:30] This is how language models work. Their basic question is a conditional probability: given the words so far, what comes next?
A tiny model just counts. "Good" appears 100 times, and 60 times the next word is "morning". So the probability of "morning", given "good", is 0.6. If a text starts with "good" with the probability 0.02, then the multiplication rule gives 0.012 for "good morning".
A large model does the same, one factor for each word. The difference is that it looks at everything before, not only at the last word.""")

    d.frame("A condition is a filter", [
        ("cols", [
            ("bullets", [
                "Keep only the outcomes that fit the condition.",
                "Then count and divide as before.",
            ], 22),
        ], [
            ("code", "S = [1, 2, 3, 4, 5, 6]\nB = [s for s in S if s % 2 == 0]\nA_in_B = [s for s in B if s == 6]\nprint(B)\nprint(round(len(A_in_B) / len(B), 3))", "[2, 4, 6]\n0.333"),
        ]),
    ], notes="""
[14:30–15:00] In Python, a condition is a filter. Keep the outcomes that fit, and then count. Divide by the length of B, not of S. That's the whole difference.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: two groups of users of an app.",
        ], 20),
        ("bullets", [
            "Given B: divide by P(B), because B is the new sample space.",
            "Multiply along a path. Add the paths to the same result.",
            "Independent: the probability of both is the product.",
        ], 20),
    ], notes="""
[15:00–15:35] Your turn. Do the check questions, run the tutorial, and work with two groups of users.
Remember: a condition makes the sample space smaller. Multiply along a path, add the paths. And check independence with the product. Next comes one of the most useful formulas in all of AI: Bayes' theorem.""")
    return d


# ------------------------------------------------------------------ Lesson 10.4
def lesson_10_4():
    d = Deck(COURSE, "Bayes' theorem", "Week 10 · Lesson 10.4")
    secs = ["Turn the condition around", "A surprising test", "Several causes", "Update again and again"]

    d.title_slide("Bayes' theorem", TOPIC, notes="""
[0:00–0:35] You get an email with the word "free" in it. Is it spam? You take a test and it's positive. Are you ill? In both cases you see the evidence, and you want to know the cause. Bayes' theorem answers this kind of question. It's a short formula, and it's behind many AI systems.""")

    d.outline(secs, notes="""
[0:35–0:50] Four parts: the theorem, a test result that surprises most people, more than two causes, and updating again and again.""")

    d.frame("What you know and what you want", [
        ("table", ["You know", "You want"], [
            ["P(“free” | spam)", "P(spam | “free”)"],
            ["P(positive | ill)", "P(ill | positive)"],
            ["P(evidence | cause)", "P(cause | evidence)"],
        ], [5.6, 5.6]),
        ("gap", 0.15),
        ("text", "These are **not** the same (Lesson 10.3). But you can get from one to the other.", 23),
    ], section=secs[0], notes="""
[0:50–1:45] Look at the two columns. You can count how many spam emails contain the word "free". That's on the left. But when a new email arrives, you want the right side: it contains "free", so is it spam?
In the last lesson we saw that these are different numbers. Now we learn how to turn one into the other.""")

    d.frame("Theorem: Bayes", [
        ("block", "block", "If P(A) > 0 and P(B) > 0", [
            ("eq", r"P(A \mid B) = \frac{P(B \mid A) \cdot P(A)}{P(B)}", "P(A | B) = P(B | A) · P(A)/P(B)"),
        ], 22),
        ("text", "**Why:** the multiplication rule gives P(A ∩ B) in two ways:", 21),
        ("eq", r"P(B) \cdot P(A \mid B) = P(A \cap B) = P(A) \cdot P(B \mid A)", "P(B) · P(A | B) = P(A) · P(B | A)", 25),
        ("text", "Divide by P(B). That is the whole proof.", 21),
    ], section=secs[0], notes="""
[1:45–2:55] This is Bayes' theorem. P of A given B equals P of B given A, times P of A, divided by P of B.
Where does it come from? From the multiplication rule. You can find the probability of A and B in two ways: start with B, or start with A. Both give the same number. Divide by P of B, and you're done. It's one line, but it's incredibly useful.""")

    d.frame("The four parts have names", [
        ("table", ["Part", "Name", "Meaning"], [
            ["P(A)", "prior", "what you believe before the evidence"],
            ["P(B | A)", "likelihood", "how well the claim explains the evidence"],
            ["P(B)", "evidence", "how common the evidence is in total"],
            ["P(A | B)", "posterior", "what you believe after the evidence"],
        ], [2.6, 2.8, 6.7]),
        ("text", "Find the evidence with two cases:", 21),
        ("eq", r"P(B) = P(B \mid A) \cdot P(A) + P(B \mid A') \cdot P(A')", "P(B) = P(B | A)P(A) + P(B | A′)P(A′)", 25),
    ], section=secs[0], notes="""
[2:55–4:00] The parts have names, and you'll meet them again in AI. The prior is what you believe before you see anything. The likelihood says how well your claim explains the evidence. The evidence is how common this observation is in total. And the posterior is your new belief.
Usually nobody tells you P of B. But you can find it with two cases, as in the last lesson.""")

    d.frame("Is it spam?", [
        ("cols", [
            ("text", "40% of all emails are spam. “Free” is in 30% of the spam and in 5% of the rest.", 20),
            ("eq", r"P(\text{free}) = 0.12 + 0.03 = 0.15", "0.15", 24),
            ("eq", r"P(\text{spam} \mid \text{free}) = \frac{0.12}{0.15} = 0.8", "0.12/0.15 = 0.8", 26),
            ("text", "One word moved the belief from 0.4 to **0.8**.", 20),
        ], [
            ("plot", 4.0, dict(prob_tree(("spam", "not spam"), ("free", "no free"), ("0.4", "0.6", "0.3", "0.7", "0.05", "0.95"), ("0.12", "0.03")), aspect=1.42)),
        ]),
    ], section=secs[0], notes="""
[4:00–5:25] Let's use it. 40% of all emails are spam. The word "free" is in 30% of the spam, and in 5% of the other emails. An email contains "free".
Draw the tree. The upper path is spam with "free": 0.4 times 0.3 is 0.12. The lower path is not spam, but with "free": 0.6 times 0.05 is 0.03. So "free" has the probability 0.15 in total.
Now Bayes: of this 0.15, the part 0.12 is spam. 0.12 divided by 0.15 is 0.8. One single word moved our belief from 40% to 80%.""")

    d.frame("Your test is positive. Now what?", [
        ("bullets", [
            "A disease affects **1%** of the people.",
            "The test finds it in **90%** of the ill people.",
            "In **5%** of the healthy people the test is positive by mistake.",
        ], 23),
        ("block", "alert", "Pause the video and guess", [
            "Your test is positive. What is the probability that you are ill? 90%? 50%? Less?",
        ], 23),
    ], section=secs[1], notes="""
[5:25–6:20] Now a question that surprises almost everyone. A disease affects 1% of the people. There's a test. It finds 90% of the ill people. In 5% of the healthy people, it's positive by mistake. Your test is positive. How likely is it that you're ill?
Pause the video and write down a guess.""")

    d.frame("Count 10,000 people", [
        ("table", ["", "Positive", "Negative", "Total"], [
            ["Ill", "90", "10", "100"],
            ["Healthy", "495", "9405", "9900"],
            ["Total", "585", "9415", "10000"],
        ], [3, 3, 3, 3]),
        ("eq", r"P(\text{ill} \mid \text{positive}) = \frac{90}{585} \approx 0.154", "90/585 ≈ 0.154", 27),
        ("text", "The formula agrees:", 21),
        ("eq", r"\frac{0.9 \cdot 0.01}{0.9 \cdot 0.01 + 0.05 \cdot 0.99} = \frac{0.009}{0.0585} \approx 0.154", "0.009/0.0585 ≈ 0.154", 25),
    ], section=secs[1], notes="""
[6:20–7:50] Most people say about 90%. Let's count. Take 10,000 people. 1% are ill, that's 100. The test finds 90 of them. 9,900 are healthy, and 5% of them get a false alarm. That's 495 people.
So there are 585 positive tests. How many of them belong to ill people? Only 90. 90 out of 585 is about 15%.
The formula gives the same number. But counting people is easier to believe.""")

    d.frame("Do not forget the prior", [
        ("cols", [
            ("bullets", [
                "Healthy people are so common that 5% of them are far more than all the ill people.",
                "The result still helps: from 1% to 15%.",
                "A **negative** result is very reassuring: 10/9415 ≈ 0.001.",
                "Always ask: **how common is it?**",
            ], 21),
        ], [
            ("plot", 3.6, dict(x=(0, 10), y=(0, 10), axes=False,
                               polys=[(box(0.5, 5.6, 0.6, 8)[:4], MAROON), (box(0.6, 5.6, 9.5, 8)[:4], ORANGE_FILL), (box(0.5, 1.6, 0.5 + 9 * 90 / 585, 4)[:4], MAROON), (box(0.5 + 9 * 90 / 585, 1.6, 9.5, 4)[:4], ORANGE_INK)],
                               labels=[(5, 9, "all 10,000: 1% ill", INK), (5, 4.8, "585 positive", INK), (1.5, 0.8, "90 ill", MAROON), (6, 0.8, "495 healthy", ORANGE_INK)], aspect=1.5)),
        ]),
    ], section=secs[1], notes="""
[7:50–9:10] Why is it so low? The test isn't bad. The reason is the prior. The upper bar shows everybody. The dark part, the ill people, is hardly visible. 5% of a huge group is much more than 90% of a tiny group. So most positive tests come from healthy people.
Is the test useless? No. It moved the probability from 1% to 15%. That's a good reason for a second test. And if the test is negative, you can relax: only 1 in 1,000.
So whenever someone says "the test is 90% accurate", ask: how common is the thing it looks for?""")

    d.frame("Theorem: Bayes with several causes", [
        ("eq", r"P(A_k \mid B) = \frac{P(B \mid A_k) \cdot P(A_k)}{\sum_{i=1}^{n} P(B \mid A_i) \cdot P(A_i)}", "prior times likelihood, divided by the total", 24),
        ("table", ["Topic", "Prior", "P(“goal” | topic)", "Product", "Posterior"], [
            ["sports", "0.3", "0.20", "0.060", "0.060 / 0.082 ≈ **0.732**"],
            ["news", "0.5", "0.04", "0.020", "0.020 / 0.082 ≈ 0.244"],
            ["technology", "0.2", "0.01", "0.002", "0.002 / 0.082 ≈ 0.024"],
        ], [2.2, 1.4, 2.7, 1.8, 4]),
        ("text", "Multiply, add up, divide. The posteriors add up to 1.", 21),
    ], section=secs[2], notes="""
[9:10–10:40] There can be more than two causes. The recipe stays the same. For each cause, multiply the prior by the likelihood. Add up all the products. Then divide each product by the total.
A website has articles on sports, news and technology. You see an article with the word "goal". The products are 0.06, 0.02 and 0.002. Together that's 0.082. Divide: sports has 0.73, news 0.24, technology 0.02.
Before we saw the word, news was the best guess. Now it's sports.""")

    d.frame("Theorem: Bayes with odds", [
        ("block", "block", "New odds = old odds times likelihood ratio", [
            ("eq", r"\frac{P(A \mid B)}{P(A' \mid B)} = \frac{P(A)}{P(A')} \cdot \frac{P(B \mid A)}{P(B \mid A')}", "new odds = old odds · likelihood ratio"),
        ], 22),
        ("block", "example", "A second positive test", [
            ("eq", r"\frac{1}{99} \cdot 18 \approx 0.182 \qquad \frac{1}{99} \cdot 18 \cdot 18 \approx 3.273", "0.182, then 3.273"),
            ("eq", r"P = \frac{o}{1 + o}\text{:} \qquad 0.154 \quad \text{and then} \quad \frac{3.273}{4.273} \approx 0.766", "0.154, then 0.766"),
        ], 21),
    ], section=secs[3], notes="""
[10:40–12:20] New evidence arrives all the time. Then the posterior of today is the prior of tomorrow. With odds, this is very short. The odds are the probability of A divided by the probability of not A. New odds are old odds times the likelihood ratio.
For our test, a positive result is 0.9 over 0.05, so 18 times as likely for an ill person. The prior odds are 1 to 99. After one positive test: 18 over 99, about 0.18. Back to a probability: odds over 1 plus odds. That's 0.154, as before.
After a second positive test, multiply by 18 again. Now the odds are about 3.3, and the probability is 77%.""")

    d.frame("How a belief moves", [
        ("cols", [
            ("plot", 3.7, dict(x=(-0.75, 3.4), y=(-0.16, 1.1), axes=False, paths=[([(-0.15, 0), (3.2, 0)], MUTED, 1.25), ([(-0.15, 0), (-0.15, 1.05)], MUTED, 1.25), ([(0, 0.01), (1, 0.154), (2, 0.766)], ORANGE_INK, 3)],
                               points=[(0, 0.01, "", "above"), (1, 0.154, "0.154", "right"), (2, 0.766, "0.766", "above")],
                               labels=[(0.12, 0.11, "0.01", INK), (0, -0.09, "prior", MUTED), (1, -0.09, "test 1", MUTED), (2, -0.09, "test 2", MUTED), (-0.4, 1, "1", INK), (-0.4, 0.5, "0.5", INK)], aspect=1.35)),
        ], [
            ("bullets", [
                "Ratio 1: the evidence changes nothing.",
                "Above 1: the probability goes up. Below 1: it goes down.",
                "A prior of exactly 0 or 1 never changes. Keep a little doubt.",
                "Multiplying assumes that the tests are independent for ill people, and for healthy people.",
            ], 21),
        ]),
    ], section=secs[3], notes="""
[12:20–13:25] Here's the path of the belief: 1%, 15%, 77%. On the lesson page you can add positive and negative results yourself.
Three things to remember. If the ratio is 1, the evidence tells you nothing. If your prior is exactly 0, nothing can ever convince you. So keep a little doubt. And be careful with repeated tests: if the second test makes the same mistake for the same reason, you can't just multiply again.""")

    d.frame("AI connection: a spam filter that learns", [
        ("text", "Count in old emails how often each word is in spam and in normal mail. Each word has a likelihood ratio:", 21),
        ("table", ["Word", "in spam", "in normal mail", "Ratio"], [["free", "0.30", "0.05", "6"], ["winner", "0.20", "0.02", "10"]], [3, 2.8, 3.4, 2.4]),
        ("eq", r"\frac{0.4}{0.6} \cdot 6 \cdot 10 = 40 \qquad P(\text{spam} \mid \text{free and winner}) = \frac{40}{41} \approx 0.976", "40/41 ≈ 0.976", 25),
        ("text", "This is **naive Bayes**. “Naive”: it treats the words as independent within each group.", 21),
    ], notes="""
[13:25–14:35] And this is a real AI method: naive Bayes. The filter learns from old emails. It counts how often each word is in spam and in normal mail. That gives a ratio for each word: 6 for "free", 10 for "winner".
Start with the odds 0.4 over 0.6. Multiply by 6 and by 10: the odds are 40. That's a probability of 97.6% for spam.
It's called naive because it treats the words as independent within spam and within normal mail. That's not quite true. But the filter works surprisingly well.""")

    d.frame("Bayes in three lines of Python", [
        ("cols", [
            ("bullets", [
                "Multiply **prior** by **likelihood**.",
                "Add up: the **evidence**.",
                "Divide: the **posterior**.",
                "The same lines work for any number of causes.",
            ], 22),
        ], [
            ("code", "import numpy as np\n\nprior = np.array([0.4, 0.6])\nlikelihood = np.array([0.30, 0.05])\njoint = prior * likelihood\nposterior = joint / joint.sum()\nprint(posterior.round(3))", "[0.8 0.2]"),
        ]),
    ], notes="""
[14:35–15:05] In Python, Bayes is three lines. Multiply, add up, divide. We get 0.8 for spam, as before. Put in three topics or 1,000 topics, the lines stay the same.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: a small naive Bayes filter.",
        ], 20),
        ("bullets", [
            "Posterior = likelihood times prior, divided by the evidence.",
            "A rare cause stays unlikely, even after good evidence.",
            "New odds = old odds times the likelihood ratio.",
            "Then take the **Week 10 practice quiz**. Next: random variables.",
        ], 20),
    ], notes="""
[15:05–15:45] Your turn. Do the check questions, run the tutorial, and write your own small spam filter.
Remember: the posterior is likelihood times prior, divided by the evidence. Don't forget the prior. And update step by step.
That's Week 10. Take the practice quiz. Next week, we give numbers to outcomes: random variables, averages, and the famous bell curve. See you then!""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]  # for example 10-2, to rebuild one deck
    for key, build, name in [("10-1", lesson_10_1, "week10-lesson10-1-counting.pptx"),
                             ("10-2", lesson_10_2, "week10-lesson10-2-probability-rules.pptx"),
                             ("10-3", lesson_10_3, "week10-lesson10-3-conditional-probability.pptx"),
                             ("10-4", lesson_10_4, "week10-lesson10-4-bayes-theorem.pptx")]:
        if only and key not in only:
            continue
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
