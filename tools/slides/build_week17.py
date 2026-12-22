"""Build the four Week 17 lesson decks (Topic 8, part 2: sensitivity analysis, report and presentation).

    python tools/slides/build_week17.py

Writes weeks/week-17/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 12-15 minutes.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pptx.dml.color import RGBColor  # noqa: E402

from beamer_theme import GOLD, INK, MAROON, MUTED, ORANGE_INK, Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-17" / "slides"
TOPIC = "Week 17 · Mathematical Modeling"
GOLD_FILL = RGBColor(0xEB, 0xDD, 0xB0)
PEACH_FILL = RGBColor(0xF0, 0xB0, 0x86)


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def tornado(rows):
    """Plot options for a tornado chart. rows: (name, low result, high result, text left, text right), longest first."""
    polys, labels = [], []
    for k, (name, a, b, left, right) in enumerate(rows):
        y = 3.6 - k
        polys += [(box(a, y - 0.32, 900, y + 0.32), PEACH_FILL), (box(900, y - 0.32, b, y + 0.32), MAROON)]
        labels += [(130, y, name, INK), (a - 75, y, left, MUTED), (b + 75, y, right, MUTED)]
    return dict(x=(-40, 1560), y=(-0.9, 4.4), axes=False, polys=polys, paths=[([(900, 0), (900, 4.2)], INK, 2)],
                labels=labels + [(900, -0.45, "900 pesos", INK)], aspect=1.4)


# ------------------------------------------------------------------ Lesson 17.1
def lesson_17_1():
    d = Deck(COURSE, "What if? One change at a time", "Week 17 · Lesson 17.1")
    secs = ["What if?", "The lemonade stand", "Decisions", "Limits"]

    d.title_slide("What if? One change at a time", TOPIC, notes="""
[0:00–0:35] Welcome to Week 17, the last week with new material. Your team has a model now, and it gives you an answer. But every number that you put in could be a little wrong. Which of these numbers should worry you? Today, you learn how to find out.""")

    d.outline(secs, notes="""
[0:35–0:50] We start with the canteen line from last week. Then we run a lemonade stand. After that, we ask if our decisions change, and at the end we see what this method can't do.""")

    d.frame("Which number should worry you?", [
        ("eq", r"T = 0.8 + 1.2 \cdot 7 = 9.2 \text{ minutes}", "T = 0.8 + 1.2 · 7 = 9.2 minutes", 28),
        ("text", "The next class starts in 10 minutes, so you join the line. **But what if a number is a bit different?**", 23),
        ("table", ["What if …", "Waiting time", ""], [
            ["your own order takes 1.0 and not 0.8", "9.4 min", "still on time"],
            ["each person takes 1.4 and not 1.2", "10.6 min", "**late!**"],
        ], [6, 3, 3]),
        ("text", "Both numbers changed by 0.2. Only one of them changes your **decision**.", 23),
    ], section=secs[0], notes="""
[0:50–2:20] Do you remember the canteen? The waiting time is 0.8 plus 1.2 times the number of people. With 7 people in front of you, that's 9.2 minutes. Your next class starts in 10 minutes, so you join the line.
But where do these numbers come from? You measured them with a stopwatch, on a few days. So let's ask: what if?
What if your own order takes 1 minute and not 0.8? Then you wait 9.4 minutes. No problem. What if each person takes 1.4 minutes and not 1.2? Then you wait 10.6 minutes, and you're late.
Both numbers changed by the same amount, 0.2. The first one does nothing. The second one changes what you should do.""")

    d.frame("Sensitivity analysis", [
        ("flow", [("1", "Baseline", "best values"), ("2", "Ranges", "low and high"), ("3", "Change one", "keep the others"), ("4", "Compare", "sort the swings")]),
        ("bullets", [
            "The **swing** is the difference between the two results of one input.",
            "A large swing: this input matters. Measure it carefully.",
            "A small swing: a rough value is good enough.",
        ], 24),
    ], section=secs[0], notes="""
[2:20–3:30] This is a sensitivity analysis. It has four steps. First, the baseline: compute the result with your best values. Second, the ranges: for each input, write down a low value and a high value that are still possible. Third, change one input at a time, first low, then high, and keep all the others at the baseline. Fourth, compare. The difference between the two results is called the swing.
A large swing means: be careful with this number. A small swing means: relax, a rough value is good enough.""")

    d.frame("The lemonade stand: baseline", [
        ("bullets", [
            "You expect to sell **100 cups** for **25 pesos** each.",
            "One cup costs **10 pesos** to make. The table costs **600 pesos**.",
        ], 25),
        ("eq", r"P = N(p - c) - R", "P = N(p − c) − R", 34),
        ("eq", r"P = 100 \cdot (25 - 10) - 600 = 900", "P = 100 · (25 − 10) − 600 = 900", 28),
        ("text", "The baseline is a profit of **900 pesos**. But how sure are we?", 24),
    ], section=secs[1], notes="""
[3:30–4:30] Your team sells lemonade at the school fair. You expect 100 cups at 25 pesos. One cup costs you 10 pesos, and the rent for the table is 600 pesos.
The profit is the number of cups times what you earn per cup, minus the rent. That's 100 times 15, minus 600. So 900 pesos. That's our baseline.
But nobody knows if exactly 100 people will come. So let's look at every number.""")

    d.frame("Ranges and swings", [
        ("table", ["Input", "Low", "High", "Profit (low)", "Profit (high)", "Swing"], [
            ["Cups N", "70", "130", "450", "1350", "**900**"],
            ["Price p", "23", "27", "700", "1100", "**400**"],
            ["Cost c", "9", "12", "1000", "700", "**300**"],
            ["Rent R", "550", "650", "950", "850", "**100**"],
        ], [2.4, 1.6, 1.6, 2.3, 2.3, 1.8]),
        ("bullets", [
            "The number of cups matters most. The rent hardly matters.",
            "So do not look for a cheaper table. **Ask people if they would buy a cup.**",
        ], 23),
    ], section=secs[1], notes="""
[4:30–6:10] The team sits together and discusses each number. How many cups? At least 70, at most 130. The price: between 23 and 27. And so on.
Now change the cups to 70 and keep everything else. The profit is 450. With 130 cups, it's 1350. The difference, the swing, is 900 pesos. Do the same for the price, the cost and the rent.
Look at the last column. The number of cups has by far the largest swing. The rent has almost no effect. So what does the team do with its free afternoon? Not look for a cheaper table! Go and ask people if they'd buy a lemonade.""")

    d.frame("The tornado chart", [
        ("cols", [
            ("bullets", [
                "One bar for each input.",
                "The longest bar is at the top.",
                "The vertical line is the baseline.",
                "The numbers at the ends are the low and the high input.",
            ], 23),
        ], [
            ("plot", 4.5, tornado([("cups", 450, 1350, "70", "130"), ("price", 700, 1100, "23", "27"), ("cost", 700, 1000, "12", "9"), ("rent", 850, 950, "650", "550")])),
        ]),
    ], section=secs[1], notes="""
[6:10–7:10] You can draw this table as a picture. Every input gets a horizontal bar, from its lowest result to its highest result. The vertical line is the baseline, 900 pesos. Sort the bars, with the longest one at the top.
It looks like a storm, wide at the top and narrow at the bottom. That's why it's called a tornado chart. This one picture belongs in your project report.""")

    d.frame("The ranges decide the winner", [
        ("table", ["Input", "Swing, realistic ranges", "Swing, 10% up and down"], [
            ["Cups", "**900**", "300"],
            ["Price", "400", "**500**"],
            ["Cost", "300", "200"],
            ["Rent", "100", "120"],
        ], [3, 4.5, 4.5]),
        ("bullets", [
            "**Same percentage:** which input has the strongest effect on the model?",
            "**Realistic ranges:** which input makes **my answer** uncertain?",
            "Say in your report which ranges you used, and why.",
        ], 23),
    ], section=secs[1], notes="""
[7:10–8:30] Now a trap. What if we change every input by the same 10 percent, up and down? Suddenly, the price has the largest swing, and not the cups!
Both tables are right. They answer different questions. With the same percentage, you ask which input has the strongest effect inside the model. That's the price. With realistic ranges, you ask which input makes your answer uncertain. You choose the price yourself, so you know it well. But you don't know how many people will come.
For your project, realistic ranges are usually more useful. And always write down which ranges you used.""")

    d.frame("Does the decision change?", [
        ("text", "The pizza order from last week: 30 guests, 3 slices each, 8 slices per pizza.", 23),
        ("table", ["Change", "Pizzas", "Order"], [
            ["baseline", "11.25", "**12**"],
            ["28 or 33 guests", "10.5 or 12.375", "11 or 13"],
            ["2.5 or 3.5 slices each", "9.375 or 13.125", "10 or 14"],
        ], [5, 4, 3]),
        ("text", "It is more useful to ask **“how hungry are you?”** than to count the guests again.", 23),
    ], section=secs[2], notes="""
[8:30–9:40] A swing is just a number. The real question is: would you do something else?
Take the pizza order. The baseline is 11.25, so you order 12. With 3 guests more, you order 13. That's one pizza more. But if everybody eats half a slice more, you need 14. That's two pizzas more.
So don't count the guests again. Ask them how hungry they are.""")

    d.frame("The threshold: how wrong may I be?", [
        ("text", "**When does the lemonade stand lose money?** Set the profit to 0:", 23),
        ("eq", r"15 N - 600 = 0 \qquad N = 40", "15N − 600 = 0, N = 40", 28),
        ("text", "We expect 100 cups, and the limit is 40. The decision is **robust**.", 23),
        ("text", "**When are you late for class?** The limit for the time per person is", 23),
        ("eq", r"b = \frac{10 - 0.8}{7} \approx 1.31", "b = (10 − 0.8) / 7 ≈ 1.31", 28),
        ("text", "We measured 1.2. That is close, so this decision is **sensitive**.", 23),
    ], section=secs[2], notes="""
[9:40–11:10] Here's a very practical question: how wrong may I be before I must change my mind? This value is called the threshold.
When does the lemonade stand lose money? Set the profit to zero and solve for the number of cups. You get 40. We expect 100. So we can be very wrong, and it's still a good idea to open the stand. This decision is robust.
And the canteen? You're late when the time per person is more than 1.31 minutes. We measured 1.2. That's really close. This decision is sensitive, so maybe eat a sandwich today.""")

    d.frame("One at a time does not show everything", [
        ("text", "What if only 70 cups are sold **and** the price is only 23 pesos?", 24),
        ("eq", r"P = 70 \cdot (23 - 10) - 600 = 310", "P = 70 · (23 − 10) − 600 = 310", 28),
        ("bullets", [
            "Alone, the cups cost you 450 pesos, and the price costs you 200.",
            "So you expect 900 − 450 − 200 = 250. **But the real result is 310.**",
            "The inputs work together. One change at a time cannot see this.",
            "In Lesson 17.3, you change all inputs at once.",
        ], 23),
    ], section=secs[3], notes="""
[11:10–12:10] There's one thing this method can't do. What if two things go wrong on the same day? Only 70 cups, and a price of only 23.
Alone, the cups cost you 450 pesos, and the price costs you 200. Together 650, so you'd expect 250 pesos. But the formula says 310. Why? Because the inputs are multiplied. With fewer cups, a lower price hurts less.
If you change only one input at a time, you never see this. In Lesson 17.3, we change everything at once.""")

    d.frame("AI connection: what did the model look at?", [
        ("text", "An app predicts the delivery time of an order: **29 minutes**. Change one input at a time:", 22),
        ("table", ["Change", "Prediction", "Difference"], [
            ["5 km and not 4 km", "32", "+3"],
            ["17 minutes of cooking and not 12", "34", "+5"],
            ["rain", "35", "+6"],
            ["a different customer name", "29", "0"],
        ], [6, 3, 3]),
        ("text", "The last row is a test: the name **should not** matter. If it does, the model has learned something wrong.", 22),
    ], section=secs[3], notes="""
[12:10–13:20] People use exactly this idea to understand AI models. An app says that your food needs 29 minutes. Why 29? Change one input and look. One kilometer more: 3 minutes more. Longer cooking: 5 minutes more. Rain: 6 minutes more. So now you know what the model looks at.
The last row is the most interesting one. Change only the name of the customer. The time stays the same, and that's good! If the name changed the time, the model would have learned something wrong from its data. You find such problems only if you ask: what if?""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: T-shirts for your class.",
        ], 20),
        ("bullets", [
            "Baseline, ranges, change one, compare the swings.",
            "A tornado chart shows the most important input at the top.",
            "The threshold tells you how wrong you may be.",
        ], 20),
    ], notes="""
[13:20–14:00] Your turn. Answer the questions and run the cells. The table of swings in Python works for every model, so you can use it for your team project today.
In the next lesson, we do the same thing with derivatives, and we need only one line for each input.""")
    return d


# ------------------------------------------------------------------ Lesson 17.2
def lesson_17_2():
    d = Deck(COURSE, "Derivatives measure sensitivity", "Week 17 · Lesson 17.2")
    secs = ["The derivative", "Percentages", "Two surprises", "AI connection"]

    d.title_slide("Derivatives measure sensitivity", TOPIC, notes="""
[0:00–0:35] How much does the output change when I change the input a little? You have heard this question before. It's the question of the derivative! In this lesson, your calculus from Weeks 6 and 7 becomes a tool for testing models.""")

    d.outline(secs, notes="""
[0:35–0:50] First the derivative as a sensitivity. Then we use percentages, so that we can compare different inputs. After that come two surprises, and a photo that fools a model.""")

    d.frame("Sensitivity is a derivative", [
        ("block", "block", "For a small change of the input x", [
            ("eq", r"\Delta f \approx \frac{\partial f}{\partial x} \cdot \Delta x", "Δf ≈ ∂f/∂x · Δx", 30),
        ], 23),
        ("bullets", [
            "Several inputs? Use **partial derivatives**: move one, keep the others fixed.",
            "This is “one change at a time” again, but with calculus.",
            "The unit: unit of the output per unit of the input.",
        ], 23),
    ], section=secs[0], notes="""
[0:50–2:00] Here's the idea in one line. If you change x by a small amount, delta x, the output changes by about the derivative times delta x.
Most models have several inputs. Then we use partial derivatives: move one input, and keep the others fixed. That's exactly what we did in the last lesson. One change at a time. But now calculus does the work.""")

    d.frame("The lemonade stand with derivatives", [
        ("eq", r"P = N(p - c) - R \qquad N = 100, \; p = 25, \; c = 10, \; R = 600", "P = N(p − c) − R, N = 100, p = 25, c = 10, R = 600", 24),
        ("table", ["Input", "Derivative", "Value", "Meaning"], [
            ["Cups", "p − c", "15", "one more cup brings 15 pesos"],
            ["Price", "N", "100", "one peso more brings 100 pesos"],
            ["Cost", "−N", "−100", "one peso more costs 100 pesos"],
            ["Rent", "−1", "−1", "one peso more costs 1 peso"],
        ], [1.8, 2.2, 1.8, 6.2]),
        ("text", "Which input matters most? You **cannot** see it here: one cup and one peso are different units.", 22),
    ], section=secs[0], notes="""
[2:00–3:30] The lemonade stand again. Take the partial derivatives. For the cups, it's p minus c, so 15. One more cup brings 15 pesos. Of course! For the price, it's N, so 100: one peso more on each of 100 cups. For the cost, minus 100. And for the rent, minus 1.
So is the price the most important one, because 100 is larger than 15? Careful. One more cup is a tiny change. One peso more in the price is not. The units are different, so you can't compare these numbers.""")

    d.frame("Compare percentages", [
        ("block", "block", "Relative sensitivity", [
            ("eq", r"E = \frac{\partial f}{\partial x} \cdot \frac{x}{f}", "E = ∂f/∂x · x/f", 32),
            "If x grows by 1%, then f changes by about **E percent**.",
        ], 23),
        ("bullets", [
            "Size of E above 1: the model makes an error **larger**.",
            "Size of E below 1: the model makes an error **smaller**.",
            "E negative: x goes up, and f goes down.",
        ], 23),
    ], section=secs[1], notes="""
[3:30–4:50] The way out is to use percentages, because a percentage has no unit. The question is now: if the input grows by 1 percent, by how many percent does the output change?
The answer is the relative sensitivity, E. Take the derivative, multiply by x, and divide by f.
How do you read it? If E is 3, then an error of 1 percent in the input becomes 3 percent in the output. The model makes it larger. If E is 0.2, the error almost disappears. And if E is negative, the output goes down when the input goes up.""")

    def line(e):
        return [(-20, 900 * (1 - 0.2 * e)), (20, 900 * (1 + 0.2 * e))]

    d.frame("A fair comparison", [
        ("cols", [
            ("eq", r"E_N = 15 \cdot \frac{100}{900} \approx 1.67", "E_N = 15 · 100/900 ≈ 1.67", 22),
            ("eq", r"E_p = 100 \cdot \frac{25}{900} \approx 2.78", "E_p = 100 · 25/900 ≈ 2.78", 22),
            ("text", "In the same way: −1.11 for the cost and −0.67 for the rent.", 21),
            ("text", "The **price** has the strongest effect: +1% brings about +2.78%.", 21),
        ], [
            ("plot", 4.3, dict(x=(-27, 33), y=(180, 1540), axes=False,
                               paths=[([(-22, 300), (22, 300)], MUTED, 1.5), ([(0, 300), (0, 1480)], MUTED, 1), (line(15 / 9), MAROON, 3), (line(25 / 9), ORANGE_INK, 4), (line(-10 / 9), GOLD, 3), (line(-6 / 9), MUTED, 3)],
                               points=[(0, 900, "", "above")],
                               labels=[(26, 1400, "price", ORANGE_INK), (26, 1200, "cups", MAROON), (26, 810, "rent", MUTED), (26, 680, "cost", INK), (-20, 240, "−20%", INK), (0, 240, "0%", INK), (20, 240, "+20%", INK)], aspect=1.25)),
        ]),
    ], section=secs[1], notes="""
[4:50–6:20] Now compare. For the cups: 15 times 100 divided by 900, that's 1.67. For the price: 2.78. For the cost: minus 1.11. For the rent: minus 0.67.
So the price wins. The picture shows the same thing: each line is the profit when one input changes by some percent. The steepest line is the price. This agrees with the tornado chart for 10 percent. But this time, we needed only derivatives.
One warning. The model says: raise the price by 10 percent and earn 28 percent more. Would you believe that? The model keeps the number of cups at 100. In the real world, fewer people buy an expensive lemonade. The mathematics is right, and the assumption is weak.""")

    d.frame("A shortcut for powers", [
        ("block", "block", "Theorem", [
            ("eq", r"f(x) = k \, x^n \quad \Rightarrow \quad E = n", "f(x) = k xⁿ gives E = n", 30),
        ], 23),
        ("eq", r"E = k \, n \, x^{n-1} \cdot \frac{x}{k \, x^n} = n", "E = k n xⁿ⁻¹ · x / (k xⁿ) = n", 26),
        ("bullets", [
            "**Pizza:** the area is πr², so E = 2.",
            "The radius is 5% larger: about 2 · 5 = 10% more pizza.",
            "Exactly: 1.05² = 1.1025, so 10.25% more.",
        ], 23),
    ], section=secs[1], notes="""
[6:20–7:40] For powers, there's a beautiful shortcut. If f is k times x to the n, then E is simply n. The exponent! Put the derivative into the formula, and everything else cancels.
Example: the area of a pizza is pi r squared. The exponent is 2. So if the radius is 5 percent larger, you get about 10 percent more pizza. The exact number is 10.25 percent. The shortcut is very good, because 5 percent is a small change.
So when a shop offers a slightly larger pizza for a slightly higher price, think of the exponent 2.""")

    d.frame("Surprise 1: the top is flat", [
        ("cols", [
            ("text", "The best ticket price was 130 pesos, with the income 8450.", 22),
            ("eq", r"R(p) = 130p - 0.5p^2", "R(p) = 130p − 0.5p²", 24),
            ("text", "What if we take 125 pesos?", 22),
            ("eq", r"R(125) = 8437.5", "R(125) = 8437.5", 24),
            ("text", "We lose only 12.5 pesos, or 0.15%. At a maximum, the derivative is **zero**, so small errors do not matter.", 22),
        ], [
            ("plot", 4.3, dict(x=(-22, 276), y=(-1300, 10200), axes=False, curves=[(lambda p: p * (130 - 0.5 * p), 0, 260, MAROON)],
                               paths=[([(0, 0), (266, 0)], MUTED, 1.5), ([(78, 8450), (182, 8450)], ORANGE_INK, 3)],
                               points=[(130, 8450, "", "above"), (125, 8437.5, "", "above")], labels=[(130, -650, "130", INK), (130, 9500, "slope 0", ORANGE_INK)], aspect=1.25)),
        ]),
    ], section=secs[2], notes="""
[7:40–9:00] Now the first surprise. Do you remember the movie tickets? The best price was 130 pesos, and the income was 8450. But 125 is easier to pay. How much do we lose?
The income is 8437.5. We lose 12 and a half pesos. That's nothing!
Why? At the top of the curve, the derivative is zero. And the derivative is the sensitivity. So close to the best choice, small errors don't matter. That's very good news: when you optimize something, you don't need the perfect number. Close is good enough.""")

    d.frame("Surprise 2: far in the future", [
        ("text", "A video has 500 views and grows by the factor g = 1.2 every day. After n days:", 23),
        ("eq", r"V = 500 \, g^n \qquad E = n", "V = 500 gⁿ, E = n", 30),
        ("table", ["An error of 1% in g gives …", "after 1 day", "10 days", "30 days"], [
            ["with the shortcut", "1%", "10%", "30%"],
            ["exactly", "1%", "10.5%", "34.8%"],
        ], [5, 2.4, 2.3, 2.3]),
        ("text", "A prediction for tomorrow is safe. A prediction for next month is **not**.", 23),
    ], section=secs[2], notes="""
[9:00–10:20] The second surprise goes in the other direction. A video has 500 views, and every day the number is multiplied by 1.2. After n days, that's 500 times g to the n. This is a power of g, so the relative sensitivity is n. The number of days!
What does this mean? Suppose your factor is wrong by only 1 percent. Tomorrow, your prediction is wrong by 1 percent. After 10 days, by 10 percent. After 30 days, by more than 30 percent. The small error grows and grows.
That's why nobody can predict next month from a few days of data. Remember the dog of 119 kilograms!""")

    d.frame("Small changes only, and no formula needed", [
        ("block", "alert", "The shortcut works only near the baseline", [
            "From g = 1.2 to 1.3 is 8.3% more. The shortcut says 83% more views after 10 days. The exact answer is **123%**.",
        ], 22),
        ("text", "**No formula?** Run the program twice, 1% above and 1% below:", 23),
        ("eq", r"E \approx \frac{f(1.01x) - f(0.99x)}{0.02 \, f(x)}", "E ≈ (f(1.01x) − f(0.99x)) / (0.02 f(x))", 28),
        ("text", "This is the central difference of Lesson 15.1. It works for **every** model.", 23),
    ], section=secs[2], notes="""
[10:20–11:40] Two practical remarks. First, a derivative describes the model close to the baseline. For a large change, it can be far off. From 1.2 to 1.3 doesn't sound like much, but the shortcut says 83 percent more views, and the truth is 123 percent. So for a large change, just compute the new result.
Second, your model may be a program with loops, and you have no formula. No problem. Run it twice: once with the input 1 percent higher, once 1 percent lower. Subtract, and divide by 2 percent of the output. That's the central difference from Week 15. It works for every model that a computer can run.""")

    d.frame("In Python: one function for every model", [
        ("code", "def relative(f, x):\n    return (f(1.01*x) - f(0.99*x)) / (0.02*f(x))\n\npizza = lambda r: 3.14159 * r**2\nviews = lambda g: 500 * g**10\nprint(round(relative(pizza, 15), 2))\nprint(round(relative(views, 1.2), 2))", "2.0\n10.01"),
        ("text", "The exponents 2 and 10 appear again. The small error comes from the step of 1%.", 22),
    ], section=secs[2], notes="""
[11:40–12:20] Here it is in Python: one function with one line. Give it the pizza, and you get 2. Give it the video after 10 days, and you get 10.01. That's almost the exponent 10. The rest comes from the step of 1 percent.
On the lesson page, there's a version for models with many inputs. Use it for your project.""")

    d.frame("AI connection: a tiny change fools a model", [
        ("text", "A tiny model looks at three pixels. A positive score means “cat”.", 22),
        ("eq", r"s = 2x_1 - x_2 + 0.5x_3", "s = 2x₁ − x₂ + 0.5x₃", 26),
        ("table", ["", "Pixels", "Score", "Answer"], [
            ["Original photo", "0.20, 0.30, 0.10", "0.150", "cat"],
            ["Each pixel changed by 0.05", "0.15, 0.35, 0.05", "−0.025", "**not a cat**"],
        ], [4.2, 3.6, 2, 2.2]),
        ("text", "The gradient (2, −1, 0.5) shows the worst direction. You hardly see the change, but the answer flips.", 22),
    ], section=secs[3], notes="""
[12:20–13:50] The gradient is a list of sensitivities, and it shows where a model can be fooled. This tiny model looks at three pixels and computes a score. Positive means cat. For our photo, the score is 0.15. It's a cat.
Now change each pixel by only 0.05, and choose the direction with the sign of the gradient, so that the score falls. The new score is minus 0.025. Not a cat! You'd hardly see the difference in the photo.
A real photo has thousands of pixels, and then even smaller changes add up. That's why people test AI models with small changes before they trust them. It's a sensitivity analysis.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: an ice cream cone.",
        ], 20),
        ("bullets", [
            "The derivative is the sensitivity. E compares percentages.",
            "For a power, E is the exponent.",
            "At a maximum, the model is not sensitive. Far in the future, it is.",
        ], 20),
    ], notes="""
[13:50–14:30] Your turn. In the last exercise, you compare two ice cream cones: one is 10 percent wider, and one is 10 percent taller. Which one holds more ice cream? Think of the exponents.
Next time, we change all the inputs at once.""")
    return d


# ------------------------------------------------------------------ Lesson 17.3
def lesson_17_3():
    d = Deck(COURSE, "Many uncertain inputs", "Week 17 · Lesson 17.3")
    secs = ["The long run", "All at once", "Which input?", "AI connection"]

    d.title_slide("Many uncertain inputs", TOPIC, notes="""
[0:00–0:35] In real life, not only one of your numbers is a little wrong. All of them are, and all at the same time. Today, we let the computer play thousands of days, and we see what is likely.""")

    d.outline(secs, notes="""
[0:35–0:50] First we test the models from last week: difference equations and Markov chains. Then we change all inputs at once with random numbers. We find the input that causes the most trouble, and we look at luck in AI.""")

    d.frame("How sensitive is a fixed point?", [
        ("text", "The game library: 70% of the games stay out, and 60 new ones go out every week.", 23),
        ("eq", r"x^{\ast} = \frac{b}{1 - a} = \frac{60}{0.3} = 200", "x* = b / (1 − a) = 60 / 0.3 = 200", 28),
        ("table", ["Change", "Fixed point", "Difference"], [
            ["start with 100 games, not 50", "200", "0"],
            ["b is 10% larger (66)", "220", "+10%"],
            ["a is 10% larger (0.77)", "261", "**+30%**"],
        ], [6, 3, 3]),
    ], section=secs[0], notes="""
[0:50–2:10] Do you remember the game library? Every week, 70 percent of the borrowed games stay out, and 60 new ones go out. In the long run, 200 games are out.
Which number matters? The start doesn't matter at all. The system settles at 200 from every start. If b is 10 percent larger, the answer is 10 percent larger. But if a is 10 percent larger, the answer grows by 30 percent! So measure very carefully how many games come back.""")

    d.frame("The closer to 1, the more sensitive", [
        ("cols", [
            ("eq", r"E_a = \frac{a}{1 - a}", "E_a = a / (1 − a)", 28),
            ("table", ["a", "Sensitivity E"], [["0.5", "1"], ["0.7", "2.33"], ["0.9", "9"], ["0.95", "19"]], [2, 3]),
        ], [
            ("plot", 4.3, dict(x=(-0.13, 1.0), y=(-80, 690), axes=False, polys=[(box(0, 171, 0.65, 240), PEACH_FILL), (box(0.65, 0, 0.75, 240), GOLD_FILL)],
                               curves=[(lambda a: 60 / (1 - a), 0, 0.91, MAROON)], paths=[([(0, 0), (0.98, 0)], MUTED, 1.5), ([(0, 0), (0, 660)], MUTED, 1.5)],
                               points=[(0.7, 200, "", "above")], labels=[(0.7, -40, "0.7", INK), (0.3, -40, "a", INK), (-0.07, 200, "200", INK), (0.42, 560, "fixed point", MAROON)], aspect=1.25)),
        ]),
        ("text", "For a = 0.95, an error of 1% changes the answer by about 19%.", 22),
    ], section=secs[0], notes="""
[2:10–3:30] With the derivative from the last lesson, you can compute the relative sensitivity: a divided by 1 minus a. For a equal to 0.5, it's 1. For 0.95, it's 19!
Look at the curve. On the left, it's flat. On the right, it goes up like a wall. The gold band is an uncertain a, a little more or less than 0.7. The orange band shows what it does to the answer. Move the gold band to the right, and the orange one becomes huge. You can do that on the lesson page.
So systems that change very slowly are hard to predict in the long run.""")

    d.frame("The tipping point", [
        ("text", "100 people share a funny picture. Every day, the number is multiplied by a.", 23),
        ("table", ["Factor a", "After 30 days", "The story"], [
            ["0.95", "about 21 people", "it disappears"],
            ["1.00", "100 people", "nothing changes"],
            ["1.05", "about 432 people", "it goes on and on"],
        ], [3, 4.5, 4.5]),
        ("block", "alert", "Close to a tipping point", [
            "Do not promise one of the two stories. Say that **both** are possible.",
        ], 23),
    ], section=secs[0], notes="""
[3:30–4:40] Sometimes a small change tells a completely different story. 100 people share a funny picture. With the factor 0.95, only about 21 people are left after 30 days. The picture disappears. With 1.05, it's 432, and it goes on and on.
0.95 and 1.05 are almost the same number! But 1 is between them, and 1 is the threshold. It's called a tipping point. If your input is close to a tipping point, don't promise one story. Say honestly that both are possible.""")

    d.frame("The weather in the long run", [
        ("text", "The chance that a sunny day stays sunny is 0.8. **What if it is 0.85?**", 23),
        ("eq", r"\begin{bmatrix} 0.8 & 0.4 \\ 0.2 & 0.6 \end{bmatrix} \quad \longrightarrow \quad \begin{bmatrix} 0.85 & 0.4 \\ 0.15 & 0.6 \end{bmatrix}", "the matrix with 0.8 becomes the matrix with 0.85", 28),
        ("eq", r"\frac{0.4}{0.2 + 0.4} \approx 0.667 \quad \longrightarrow \quad \frac{0.4}{0.15 + 0.4} \approx 0.727", "0.667 becomes 0.727", 26),
        ("bullets", [
            "“About two of three days are sunny” stays a good answer.",
            "Change **two** numbers: the column must still have the sum 1.",
        ], 23),
    ], section=secs[0], notes="""
[4:40–5:40] A Markov chain has a long run, too: the steady state. In our weather model, two thirds of all days are sunny. What if a sunny day stays sunny with 0.85 and not with 0.8? Then it's about 73 percent of the days. A bit more sun, but still the same story. This model isn't very sensitive.
One detail: when you change the 0.8, you must also change the 0.2 below it. The column must still have the sum 1.""")

    d.frame("Everything at once", [
        ("text", "On the day of the fair, **all four** numbers will be different from the plan.", 23),
        ("table", ["", "Cups", "Price", "Cost", "Rent", "Profit"], [
            ["everything goes wrong", "70", "23", "12", "650", "120"],
            ["the plan", "100", "25", "10", "600", "900"],
            ["everything goes well", "130", "27", "9", "550", "1790"],
        ], [4, 1.6, 1.6, 1.6, 1.6, 1.8]),
        ("text", "From 120 to 1790 pesos: this is safe, but not useful. Everything almost never goes wrong on the same day. **What is likely?**", 23),
    ], section=secs[1], notes="""
[5:40–6:50] Back to the lemonade stand. On the day of the fair, all four numbers will be different from the plan. We can compute the worst case: few cups, a low price, a high cost, a high rent. Then the profit is 120 pesos. In the best case, it's 1790.
So the answer is: somewhere between 120 and 1790. That's true, but it doesn't help much. How often does everything go wrong on the same day? Almost never. We want to know what is likely.""")

    d.frame("Monte Carlo sensitivity analysis", [
        ("flow", [("1", "Choose", "random inputs"), ("2", "Compute", "one result"), ("3", "Repeat", "10,000 times"), ("4", "Look", "at all results")]),
        ("bullets", [
            "Only a lowest and a highest value? Use a **uniform** distribution.",
            "Many measurements? Use a **Normal** distribution with their mean and standard deviation.",
        ], 24),
    ], section=secs[1], notes="""
[6:50–7:50] You already know the tool: Monte Carlo simulation. Choose a random value for every input from its range. Compute the profit. That's one possible day. Repeat this 10,000 times, and look at all the results.
Which random numbers? If you know only the lowest and the highest value, every value between them is equally likely, so use the uniform distribution. If you have measured something many times, use a Normal distribution with your mean and your standard deviation.""")

    d.frame("10,000 days at the fair", [
        ("cols", [
            ("code", "rng = np.random.default_rng(17)\nn = 10_000\nN = rng.uniform(70, 130, n)\np = rng.uniform(23, 27, n)\nc = rng.uniform(9, 12, n)\nR = rng.uniform(550, 650, n)\nP = N * (p - c) - R\nprint(round(P.mean()))\nprint(np.percentile(P, [5, 95]).round())", "847\n[ 404. 1340.]"),
        ], [
            ("plot", 4.0, HIST),
            ("text", "Mean about 850. Middle 90%: about 400 to 1350.", 20),
        ]),
    ], section=secs[1], notes="""
[7:50–9:30] In Python, it's a few lines. Each input is now a list of 10,000 random numbers. The formula stays the same, and NumPy computes 10,000 profits at once.
The mean is about 850 pesos. And 90 percent of the results lie between about 400 and 1350. In about 12 percent of the runs, the profit is below 500. There's no run with a loss.
So the team can say: we expect about 850 pesos, and between 400 and 1350 is realistic. That's a much better answer than "900 pesos".
Why 850 and not 900? The cost goes from 9 to 12. The middle of this range is 10.5, and not 10. Half a peso on 100 cups is 50 pesos.""")

    d.frame("Which input is guilty?", [
        ("text", "Suppose that you knew **one** input exactly. How much smaller is the spread of the profit?", 23),
        ("table", ["Known exactly", "Spread (standard deviation)"], [
            ["nothing", "about 290"],
            ["the rent", "about 290"],
            ["the cost", "about 277"],
            ["the price", "about 266"],
            ["the number of cups", "**about 148**"],
        ], [6, 6]),
        ("text", "Take orders before the fair, and the uncertainty is only half as large.", 23),
    ], section=secs[2], notes="""
[9:30–10:40] Which input causes the uncertainty? Try this: suppose that you knew one input exactly. Fix it, and run the simulation again.
If you know the rent exactly, nothing happens. The spread is still 290 pesos. If you know the number of cups, the spread falls to 148. That's half!
So here's a very practical piece of advice for the team: take orders before the fair. Then you know the number of cups, and half of the uncertainty is gone.""")

    d.frame("Inputs that move together", [
        ("block", "alert", "The simulation chooses the inputs independently", [
            "But a high price and many cups do not go together in the real world.",
        ], 23),
        ("text", "Put the connection into the model, as in the movie ticket problem:", 23),
        ("eq", r"N(p) = 130 - 0.5p", "N(p) = 130 − 0.5p", 30),
        ("text", "Now the price is random, and the number of guests follows from it.", 23),
    ], section=secs[2], notes="""
[10:40–11:30] One warning. Our simulation chooses the price and the number of cups independently. So it also plays days with a very high price and a lot of customers. In the real world, that's not likely.
If two inputs are connected, put the connection into the model. You did this in Week 16 with the movie tickets: the number of guests was a function of the price. Then you choose only the price at random, and the number of guests follows.""")

    d.frame("AI connection: was it only luck?", [
        ("text", "The training of an AI model starts with random numbers. Here are two models, trained five times each (right answers in percent):", 22),
        ("table", ["Model", "Run 1", "Run 2", "Run 3", "Run 4", "Run 5", "Mean"], [
            ["A", "81", "84", "79", "**86**", "80", "82"],
            ["B", "83", "82", "84", "83", "83", "**83**"],
        ], [2, 1.6, 1.6, 1.6, 1.6, 1.6, 2]),
        ("bullets", [
            "The best run says: A wins with 86. The mean says: B is better, and more stable.",
            "An honest report shows the mean **and** the spread of several runs.",
        ], 22),
    ], section=secs[3], notes="""
[11:30–12:50] In AI, there's one more uncertain input: luck. The training starts with random numbers. Train the same model again, and you get a slightly different result.
Here are two models, five runs each. If I want to impress you, I show you only the best run: model A, 86 percent. But look at the means. A has 82, and B has 83. And B is much more stable, always between 82 and 84.
So when somebody tells you a single number for an AI model, ask: is that the best run, or the mean? And how large is the spread?""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: how often are you late?",
        ], 20),
        ("bullets", [
            "Fixed points are sensitive when a is close to 1.",
            "Monte Carlo changes all inputs at once and shows what is likely.",
            "Fix one input to see how much of the uncertainty it causes.",
        ], 20),
    ], notes="""
[12:50–13:30] Your turn. We go back to the canteen for the last time. Now both numbers are uncertain, and you find the probability that you're late for class.
In the last lesson, you learn how to tell all this to other people.""")
    return d


def _hist():
    import numpy as np
    rng = np.random.default_rng(17)
    n = 10_000
    v = rng.uniform(70, 130, n) * (rng.uniform(23, 27, n) - rng.uniform(9, 12, n)) - rng.uniform(550, 650, n)
    h, edges = np.histogram(v, bins=np.arange(100, 1801, 100))
    polys = [(box(a + 5, 0, a + 95, c / n), GOLD if 400 <= a < 1300 else GOLD_FILL) for c, a in zip(h, edges) if c > 5]
    return dict(x=(0, 1850), y=(-0.022, 0.15), axes=False, polys=polys,
                paths=[([(40, 0), (1810, 0)], MUTED, 1.5), ([(404, 0), (404, 0.128)], MAROON, 2.5), ([(1340, 0), (1340, 0.128)], MAROON, 2.5)],
                labels=[(404, 0.138, "404", MAROON), (1340, 0.138, "1340", MAROON), (900, -0.012, "900", INK), (300, -0.012, "300", INK), (1500, -0.012, "1500", INK)], aspect=1.4)


HIST = _hist()


# ------------------------------------------------------------------ Lesson 17.4
def lesson_17_4():
    d = Deck(COURSE, "Report and present your model", "Week 17 · Lesson 17.4")
    secs = ["The report", "Results and graphs", "Limitations", "The presentation"]

    d.title_slide("Report and present your model", TOPIC, notes="""
[0:00–0:35] Your team has a model, you have tested it, and you know which numbers matter. Now other people must understand it and trust it. This is the last lesson of the course, and it's about your project.""")

    d.outline(secs, notes="""
[0:35–0:50] We look at the report first, then at numbers and graphs. After that come the limitations, and at the end the presentation and how it's scored.""")

    d.frame("Your reader has one question", [
        ("text", "**What is the answer, and can I trust it?**", 28),
        ("block", "block", "Weak", [
            "“In this project, we looked at the canteen and made a model with Python, and we learned a lot.”",
        ], 22),
        ("block", "example", "Strong", [
            "“With 10 minutes until the next class, you can join the line if at most 7 people are in front of you. In about one of eight cases, you will still be late.”",
        ], 22),
    ], section=secs[0], notes="""
[0:50–2:20] You worked on this for two weeks, and you know every detail. But your reader has only one question: what's the answer, and can I trust it? So start with the answer.
Here's a weak first sentence: in this project, we looked at the canteen, and we learned a lot. What did we learn from that? Nothing.
And here's a strong one: you can join the line if at most 7 people are in front of you, and in about one of eight cases, you'll still be late. There's the answer, a number, and how sure you are. Somebody who stops reading here still knows the most important thing.""")

    d.frame("The seven parts of the report", [
        ("table", ["Part", "It answers"], [
            ["1. Question and answer", "What did you want to know, and what did you find?"],
            ["2. Formulation", "Which variables, parameters and assumptions?"],
            ["3. Solution", "How did you compute the result?"],
            ["4. Validation", "How well does the model fit real data?"],
            ["5. Sensitivity", "Which inputs matter, and how sure is the answer?"],
            ["6. Limitations", "When should nobody use this model?"],
            ["7. Sources and team", "Where do the data come from, and who did what?"],
        ], [4, 8]),
        ("text", "Three to five pages are enough.", 22),
    ], section=secs[0], notes="""
[2:20–3:50] The report has seven parts, and three to five pages are enough. The question and the answer. The formulation, with the assumptions. The solution. The validation. The sensitivity analysis. The limitations. And finally your sources, and who did what.
Do you notice something? This is the modeling cycle! If you did the work of the last two weeks, you already have all the pieces. You only have to put them in order. On the lesson page, there's a complete small report about the canteen line.""")

    d.frame("Assumptions with consequences", [
        ("table", ["Assumption", "Why is it reasonable?", "What if it is wrong?"], [
            ["1.2 minutes per person", "mean of our measurements", "with 1.4 minutes, you are late"],
            ["0.8 minutes for your order", "mean of the errors in round 1", "almost no effect"],
            ["one cashier", "true on all six days", "with two, the model is useless"],
        ], [4, 3.8, 4.2]),
        ("text", "The last column comes from your **sensitivity analysis**. It shows the reader where to be careful.", 23),
    ], section=secs[0], notes="""
[3:50–5:00] Part two needs a list of your assumptions. Many teams write only the first column. Good teams add the second one: why is it reasonable? The best teams add the third one: what happens if it's wrong?
And you know this already, from your sensitivity analysis. Your own order: almost no effect. The time per person: be careful. One cashier: if that changes, the whole model is useless. This little table shows that you understand your model.""")

    d.frame("Show only the digits that you know", [
        ("text", "Python prints:", 23),
        ("eq", r"9.193669032568309", "9.193669032568309", 28),
        ("text", "You used a stopwatch, and the answer is uncertain by more than a minute. So write:", 23),
        ("block", "example", "In the report", [
            "“about **9 minutes**, and between **8 and 10.4 minutes** in 90% of the cases”",
        ], 24),
        ("bullets", [
            "Round so that only the last digit is uncertain.",
            "Always write the unit.",
        ], 23),
    ], section=secs[1], notes="""
[5:00–6:10] Python gives you 15 decimals. Please don't copy them into your report! You measured with a stopwatch. You don't know the waiting time to a billionth of a minute.
Write: about 9 minutes, and between 8 and 10.4 minutes in 90 percent of the cases. A simple rule: round so that only the last digit is uncertain. And always write the unit. The number 9 alone means nothing.""")

    def bars(z):
        h = lambda v: (v - z) / (8500 - z)  # noqa: E731
        return dict(x=(-0.45, 4.1), y=(-0.17, 1.16), axes=False, polys=[(box(0.5, 0, 1.6, h(8450)), GOLD), (box(2.3, 0, 3.4, h(8400)), MAROON)],
                    paths=[([(0.1, 0), (3.9, 0)], MUTED, 1.5), ([(0.1, 0), (0.1, 1.05)], MUTED, 1.5)],
                    labels=[(1.05, h(8450) + 0.07, "8450", INK), (2.85, h(8400) + 0.07, "8400", INK), (1.05, -0.09, "no limit", INK), (2.85, -0.09, "60 seats", INK)], aspect=1.35)

    d.frame("A graph can lie", [
        ("cols", [
            ("text", "The axis starts at **8390**:", 22),
            ("plot", 3.4, bars(8390)),
        ], [
            ("text", "The axis starts at **0**:", 22),
            ("plot", 3.4, bars(0)),
        ]),
        ("text", "The same two numbers! On the left, one bar looks **six times** as long. For bars, start the axis at 0.", 22),
    ], section=secs[1], notes="""
[6:10–7:30] Look at these two graphs. They show the income from the movie tickets, with and without the limit of 60 seats. 8450 and 8400 pesos. The difference is less than one percent.
On the right, you see that: the bars are almost the same. On the left, one bar looks six times as long as the other. Nobody wrote a wrong number! But the axis starts at 8390, and every reader gets the wrong idea.
So for bars, always start the axis at 0. And when you see a bar chart in the news, look at the axis first.""")

    d.frame("A graph that is ready for the report", [
        ("cols", [
            ("bullets", [
                "Both axes have a name and a **unit**.",
                "The title says what the reader should see.",
                "Measured values are points. The model is a line.",
                "You can read it from the last row.",
            ], 23),
        ], [
            ("text", "**The model fits all six days**", 20),
            ("plot", 4.0, dict(x=(-1.8, 13.6), y=(-3.4, 17), axes=False, paths=[([(0, 0), (13.2, 0)], MUTED, 1.5), ([(0, 0), (0, 16.4)], MUTED, 1.5), ([(0, 0.8), (12.8, 16.16)], MAROON, 3)],
                               points=[(a, b, "", "above") for a, b in [(2, 3.3), (5, 6.7), (8, 10.5), (10, 12.7), (4, 5.7), (12, 15.1)]],
                               labels=[(k, -1, str(k), INK) for k in (4, 8, 12)] + [(-0.8, k, str(k), INK) for k in (5, 10, 15)] + [(6.5, -2.4, "people in line", INK), (2, 15.4, "minutes", INK)], aspect=1.35)),
        ]),
    ], section=secs[1], notes="""
[7:30–8:30] Here's a good graph. Both axes have a name and a unit. The title isn't "Figure 1". It has a message: the model fits all six days. The measured values are points, and the model is a line, so nobody mixes them up. And the text is large enough for the last row of the room.
Check every graph in your project with this list.""")

    d.frame("Honest limitations", [
        ("block", "block", "Weak", [
            "“Our model may contain errors.”",
        ], 23),
        ("block", "example", "Strong", [
            "“We measured only on weekdays between 12 and 1 o’clock.”",
            "“Our longest line had 12 people. We do not know if the model works for 30.”",
            "“When a second cashier opens, the model gives times that are too long.”",
        ], 23),
        ("text", "Say **where** the model stops working, and **why**. This makes your report stronger.", 23),
    ], section=secs[2], notes="""
[8:30–9:40] Every model has limits. Some teams hide them, because they think it looks bad. It's the opposite! If you name your limits, the reader sees that you know what you're doing.
But be concrete. "Our model may contain errors" is true for every model in the world. It says nothing. Better: we measured only at lunch. Our longest line had 12 people. With a second cashier, the times are too long. Now the reader knows exactly when to use the model, and when not to.""")

    d.frame("Six slides for ten minutes", [
        ("table", ["Slide", "Content", "Time"], [
            ["1", "the question, and why it is interesting", "1 min"],
            ["2", "the answer in one sentence", "1 min"],
            ["3", "variables and the most important assumptions", "2 min"],
            ["4", "the model, and one graph with the real data", "3 min"],
            ["5", "the tornado chart: what matters most?", "2 min"],
            ["6", "limitations and the next step", "1 min"],
        ], [1.5, 8.3, 2.2]),
        ("text", "Everybody speaks. Prepare for: **“What happens if this assumption is wrong?”**", 23),
    ], section=secs[3], notes="""
[9:40–11:00] For the presentation, you have 10 minutes, and then 5 minutes for questions. Six slides are enough. The question. The answer, right at the start! The assumptions. The model with the real data. The tornado chart. And the limitations.
Don't read your report aloud. Tell a story. Everybody in the team speaks. Practice once with a clock, because the first time always takes too long.
And one question always comes: what happens if this assumption is wrong? You'll smile, because you have already computed the answer.""")

    d.frame("How the project is scored (suggested)", [
        ("table", ["Criterion", "A strong project", "Points"], [
            ["Formulation", "clear question, units, assumptions with reasons", "20"],
            ["Solution", "mathematics and code are right and easy to follow", "15"],
            ["Validation", "tested with real data that were not used for the fit", "15"],
            ["Sensitivity analysis", "realistic ranges, a graph, a clear conclusion", "20"],
            ["Interpretation, limitations", "an answer in ordinary words, honest limits", "15"],
            ["Report and presentation", "clear, on time, everybody takes part", "15"],
        ], [3.8, 6.6, 1.6]),
        ("text", "A simple model with a good test beats a complicated model that nobody has checked.", 22),
    ], section=secs[3], notes="""
[11:00–12:10] This is how the project is scored. The points are a suggestion, so check what your class uses.
Look where the points are. The formulation has 20, and the sensitivity analysis has 20. The solution has only 15. So you don't win with complicated mathematics. A simple model with a good test is worth more than a complicated model that nobody has checked.""")

    d.frame("AI connection: a report card for a model", [
        ("text", "Good AI models come with a **model card**. For example, an app that names plants from a photo:", 22),
        ("table", ["Part", "In the model card"], [
            ["Purpose", "names of 50 garden plants, for hobby gardeners"],
            ["Data", "20,000 photos, all taken in summer"],
            ["Result", "92% right on summer photos, only 61% on winter photos"],
            ["Limitation", "do not use it to decide if a plant is safe to eat"],
        ], [3, 9]),
        ("text", "With only the first number, you would trust the app in January. **Read the card, and write one.**", 22),
    ], section=secs[3], notes="""
[12:10–13:20] Good AI models come with the same kind of report. It's called a model card. What is the model for? What data did it learn from? How well does it work? And where should nobody use it?
This app names plants. It's right in 92 percent of the cases. Sounds great! But all the photos are from summer. In winter, it's right in only 61 percent. And the card says clearly: don't use it to decide if you can eat a plant.
So when you use an AI model, look for its card. And when you build one, write it.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and copy the **complete small project** for your team.",
        ], 20),
        ("bullets", [
            "Start with the answer, a number and how sure you are.",
            "Say what happens if an assumption is wrong.",
            "Honest limits make a report stronger.",
        ], 20),
    ], notes="""
[13:20–14:20] Your turn. The last Python cell is a complete small project: model, solution, validation and sensitivity in about 20 lines. Copy it, and put in the model of your team.
This was the last lesson. You started with sets and equations, and now you can build a model, test it and explain it. That's a lot! Finish your report, practice your talk, and show us your model in Week 18. Good luck!""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]  # for example 17-2, to rebuild one deck
    for key, build, name in [("17-1", lesson_17_1, "week17-lesson17-1-one-change-at-a-time.pptx"),
                             ("17-2", lesson_17_2, "week17-lesson17-2-derivatives-measure-sensitivity.pptx"),
                             ("17-3", lesson_17_3, "week17-lesson17-3-many-uncertain-inputs.pptx"),
                             ("17-4", lesson_17_4, "week17-lesson17-4-report-and-presentation.pptx")]:
        if only and key not in only:
            continue
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
