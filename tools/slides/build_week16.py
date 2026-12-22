"""Build the four Week 16 lesson decks (Topic 8, part 1: the modeling cycle, formulation, difference equations, Markov chains).

    python tools/slides/build_week16.py

Writes weeks/week-16/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 13-16 minutes.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pptx.dml.color import RGBColor  # noqa: E402

from beamer_theme import GOLD, INK, MAROON, MUTED, ORANGE_INK, Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-16" / "slides"
TOPIC = "Week 16 · Mathematical Modeling"
GOLD_FILL = RGBColor(0xEB, 0xDD, 0xB0)
GRAY_FILL = RGBColor(0xE4, 0xDF, 0xD8)
RULE = RGBColor(0xE7, 0xDE, 0xD0)

WEATHER = r"\begin{bmatrix} 0.8 & 0.4 \\ 0.2 & 0.6 \end{bmatrix}"


# ------------------------------------------------------------------ Lesson 16.1
def lesson_16_1():
    d = Deck(COURSE, "The modeling cycle", "Week 16 · Lesson 16.1")
    secs = ["Four steps", "Round 1", "Round 2", "What goes wrong"]

    d.title_slide("The modeling cycle", TOPIC, notes="""
[0:00–0:40] Welcome to Week 16. For fifteen weeks, you have collected tools: matrices, derivatives, probabilities, simulations. Now you use them for questions from real life. How do you get from a question to mathematics, and back to an answer? There's a way, and it has four steps.""")

    d.outline(secs, notes="""
[0:40–0:55] We look at the four steps, and then we go around the cycle twice with a small problem: the line in the canteen. At the end, you see what can go wrong.""")

    d.frame("What is a mathematical model?", [
        ("bullets", [
            "A city map is not the city. It leaves out almost everything, and **that is why it is useful**.",
            "A **mathematical model** describes a part of the real world with variables, equations and probabilities.",
            "You already know some: distance = speed · time, or the Normal distribution for heights.",
        ], 25),
    ], notes="""
[0:55–2:00] Think of a city map. The map isn't the city. There are no trees on it, no noise, no people. But that's not a mistake. If the map showed everything, you couldn't use it.
A mathematical model is the same kind of thing. It describes a part of the world with variables, equations or probabilities, and it leaves out the rest. You have used models all the time. Distance equals speed times time is a model. The Normal distribution is a model for the heights of people. Now you learn how to make your own.""")

    d.frame("The modeling cycle", [
        ("flow", [("1", "Formulation", "make the model"), ("2", "Solution", "compute"), ("3", "Validation", "compare with reality"), ("4", "Interpretation", "answer the question")]),
        ("bullets", [
            "Is the validation bad? **Go back** to the formulation.",
            "That is why it is a **cycle**: two or three rounds are normal.",
        ], 25),
    ], section=secs[0], notes="""
[2:00–3:20] Here are the four steps. Formulation: turn the question into mathematics. You choose variables, you make assumptions, and you write equations. Solution: solve the mathematical problem, by hand or with a computer. Validation: compare the answers with the real world. And interpretation: say in ordinary words what the result means.
Now the important part. If the validation is bad, you don't give up. You go back to step one and make the model better. That's why we call it a cycle. Nobody gets it right in the first round.""")

    d.frame("Round 1: how long will I wait?", [
        ("text", "You stand in the canteen line. **How long will it take?**", 24),
        ("bullets", [
            "**Variables:** n people in front of you, waiting time T in minutes.",
            "**Assumptions:** one cashier, and the same time for each person.",
            "**Measured:** one person takes about 1.2 minutes.",
        ], 23),
        ("eq", r"T = 1.2 \, n", "T = 1.2 n", 32),
        ("text", "**Solution:** with 5 people, the model says 1.2 · 5 = 6 minutes.", 23),
    ], section=secs[1], notes="""
[3:20–4:40] Let's do it. You're hungry, and there's a line in the canteen. How long will you wait?
Formulation first. Two variables: n is the number of people in front of you, and T is the time in minutes. Assumptions: there's one cashier, and everybody needs about the same time. You watch for a while and measure: about 1.2 minutes per person. So the model is T equals 1.2 times n.
The solution is easy here. With 5 people in front of you, it's 6 minutes.""")

    d.frame("Validation: look at the errors", [
        ("table", ["People n", "2", "5", "8", "10"], [
            ["Measured (min)", "3.3", "6.7", "10.5", "12.7"],
            ["Model 1.2 n", "2.4", "6.0", "9.6", "12.0"],
            ["Measured − model", "0.9", "0.7", "0.9", "0.7"],
        ], [4, 2, 2, 2, 2]),
        ("block", "alert", "The errors send you a message", [
            "**All** of them are positive, and they have about the same size. So the model has forgotten something.",
        ], 23),
    ], section=secs[1], notes="""
[4:40–6:00] Now the validation. On four days, you count the people and use a stopwatch. Compare the numbers. The model isn't terrible. But look at the last row, the errors. 0.9, 0.7, 0.9, 0.7. What do you notice?
They're all positive. And they all have about the same size. If the errors were just bad luck, some would be positive and some negative. This is a pattern, and a pattern is a message. The model has forgotten something that takes a bit less than one minute, every time. What could it be? Think for a moment.""")

    pts = [(2, 3.3), (5, 6.7), (8, 10.5), (10, 12.7)]
    d.frame("Round 2: a better model", [
        ("cols", [
            ("bullets", [
                "Your **own** order takes time, too!",
                "The mean of the four errors is 0.8.",
            ], 23),
            ("eq", r"T = 0.8 + 1.2 \, n", "T = 0.8 + 1.2 n", 30),
            ("bullets", [
                "New errors: 0.1, −0.1, 0.1 and −0.1.",
            ], 23),
        ], [
            ("plot", 4.3, dict(x=(-1.6, 13), y=(-3, 16.5), axes=False,
                               paths=[([(0, 0), (12.6, 0)], MUTED, 1.5), ([(0, 0), (0, 16)], MUTED, 1.5), ([(0, 0), (12.5, 15)], GOLD, 2.5), ([(0, 0.8), (12.5, 15.8)], MAROON, 3)],
                               points=[(a, b, "", "above") for a, b in pts],
                               labels=[(k, -0.9, str(k), INK) for k in (2, 5, 8, 10)] + [(-0.8, k, str(k), INK) for k in (5, 10, 15)] + [(6, -2, "people", INK), (4, 9.4, "round 2", MAROON), (9.6, 7.6, "round 1", ORANGE_INK)], aspect=1.25)),
        ]),
    ], section=secs[2], notes="""
[6:00–7:20] It's your own order! When you reach the cashier, you also have to pay and take your food. The first model forgot you.
So we add a fixed time. The mean of the four errors is 0.8, so the new model is T equals 0.8 plus 1.2 n. In the picture, the whole line moves up a little, and now it goes through the points. The new errors are 0.1, minus 0.1, 0.1 and minus 0.1. They're small, and the signs are mixed. That looks like bad luck, not like a pattern.""")

    d.frame("One number for the quality", [
        ("block", "block", "Mean absolute error", [
            ("eq", r"\text{MAE} = \frac{\lvert \text{error}_1 \rvert + \lvert \text{error}_2 \rvert + \ldots + \lvert \text{error}_m \rvert}{m}", "MAE = mean of the sizes of the errors", 26),
        ], 22),
        ("table", ["Model", "Errors", "MAE (minutes)"], [
            ["T = 1.2 n", "0.9, 0.7, 0.9, 0.7", "0.8"],
            ["T = 0.8 + 1.2 n", "0.1, −0.1, 0.1, −0.1", "0.1"],
        ], [4, 5, 3]),
        ("text", "Without the bars, positive and negative errors **cancel**, and a bad model can look perfect.", 22),
    ], section=secs[2], notes="""
[7:20–8:30] To compare models, one number is practical. Take the size of every error, without the sign, and compute the mean. That's the mean absolute error, or MAE. It has the same unit as your data, so it's easy to read: on average, the model is wrong by so many minutes.
For the first model it's 0.8 minutes. For the second one, 0.1. Eight times better.
Why do we remove the signs? Because otherwise plus 5 and minus 5 have the mean zero, and a terrible model looks perfect.""")

    d.frame("A fair test needs new data", [
        ("text", "We used the four days to **find** the number 0.8. So a good fit there proves very little.", 23),
        ("table", ["Two new days", "n = 4", "n = 12"], [
            ["Measured (min)", "5.7", "15.1"],
            ["Model 0.8 + 1.2 n", "5.6", "15.2"],
        ], [5, 3, 3]),
        ("text", "**Interpretation:** you have 10 minutes. May you join the line?", 23),
        ("eq", r"0.8 + 1.2 \, n \le 10 \qquad n \le \frac{9.2}{1.2} \approx 7.67", "0.8 + 1.2 n ≤ 10, n ≤ 7.67", 27),
        ("text", "**Join if at most 7 people are in front of you.** This is true for one cashier.", 23),
    ], section=secs[2], notes="""
[8:30–10:10] But be careful. We used these four days to find the number 0.8. Of course the model fits them! That's like a student who has seen the exam before. A fair test needs new data. So you go to the canteen on two more days. The model says 5.6 and 15.2, and the stopwatch says 5.7 and 15.1. Very good. Now you can trust it more.
The last step is the interpretation. You have 10 minutes until the next class. Solve the inequality, and you get 7.67. But people come in whole numbers. So the answer is: join the line if there are at most 7 people in front of you. And say the limits, too: this is true for one cashier. If a second one opens, you need a new model.""")

    d.frame("The dog of 119 kilograms", [
        ("bullets", [
            "A puppy has 3 kg at 2 months, and it gains 2 kg per month. Up to 6 months, this fits very well.",
        ], 23),
        ("eq", r"W = 3 + 2(t - 2) \qquad t = 60: \quad W = 119 \text{ kg}", "W = 3 + 2(t − 2), t = 60: W = 119 kg", 27),
        ("block", "alert", "Extrapolation", [
            "Do not use a model far outside the range of its data.",
        ], 23),
        ("bullets", [
            "Start with the **simplest** model that could work. Add a detail only when the validation asks for it.",
            "George Box: “All models are wrong, but some are useful.”",
        ], 23),
    ], section=secs[3], notes="""
[10:10–11:40] What goes wrong most often? Here's a puppy. At 2 months it has 3 kilograms, and it gains 2 kilograms every month. Up to 6 months, a straight line fits perfectly. Now use the same line for a dog that is 5 years old, so 60 months. The model says 119 kilograms. That's not a dog, that's a small horse!
Using a model far outside its data is called extrapolation, and the formula never warns you.
One more piece of advice: start simple. You could add the menu, the weekday and the mood of the cashier. But add a detail only if the validation asks for it. A famous statistician, George Box, said: all models are wrong, but some are useful.""")

    d.frame("AI connection: training is one step of the cycle", [
        ("table", ["Step", "In a machine learning project"], [
            ["Formulation", "choose the inputs, the output and the type of model"],
            ["Solution", "training: find the weights that fit the data"],
            ["Validation", "test the model on data that it has never seen"],
            ["Interpretation", "decide if and where people can use it"],
        ], [3.4, 8.4]),
        ("text", "**Example:** an app predicts delivery times. MAE on old orders: 2 minutes. On new orders: **9 minutes**. It has memorized, not learned.", 22),
    ], section=secs[3], notes="""
[11:40–13:10] Machine learning is the same cycle. You choose the inputs and the type of the model. That's the formulation. Training is the solution step. Then you test on new data, and you decide where the model may be used.
Here's an example. An app predicts how long a food delivery takes. On the orders from the training, it's wrong by 2 minutes. Great! On new orders, it's wrong by 9 minutes. So the app has memorized the old orders, but it hasn't learned how deliveries work. Without new data, nobody would have noticed. That's why validation is the most important word in this lesson.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: a model for a printer.",
        ], 20),
        ("bullets", [
            "Formulation, solution, validation, interpretation. Then maybe another round.",
            "A pattern in the errors shows what the model has forgotten.",
            "Test with new data, and stay inside the range of your data.",
        ], 20),
    ], notes="""
[13:10–13:50] Now it's your turn. Answer the questions and run the cells. In the last one, you improve a model for a printer.
In the next lesson, we look closely at the first step, because it's the hardest one: how do you get from words to mathematics?""")
    return d


# ------------------------------------------------------------------ Lesson 16.2
def lesson_16_2():
    d = Deck(COURSE, "From words to a formulation", "Week 16 · Lesson 16.2")
    secs = ["Four questions", "One variable", "Two variables", "The objective"]

    d.title_slide("From words to a formulation", TOPIC, notes="""
[0:00–0:35] Real problems don't come with an x. Somebody says: we want to earn money for the school trip. What do you do now? In this lesson, you learn four questions that turn a story into mathematics.""")

    d.outline(secs, notes="""
[0:35–0:50] First the four questions. Then a problem with one variable, and a problem with two. At the end, we look at the most dangerous part: the objective.""")

    d.frame("Four questions", [
        ("table", ["Part", "Question", "Example: a bake sale"], [
            ["Variables", "What can we choose, or want to know?", "the number of trays"],
            ["Assumptions", "What do we take as true?", "everything is sold"],
            ["Objective", "What should be as large or small as possible?", "the profit"],
            ["Constraints", "What limits our choice?", "10 hours of oven time"],
        ], [2.4, 5.7, 3.9]),
        ("text", "The known numbers, such as the price of a tray, are called **parameters**.", 23),
        ("text", "A model that only predicts, like the canteen line, needs no objective.", 23),
    ], section=secs[0], notes="""
[0:50–2:20] Here are the four questions. What can we choose, or what do we want to know? Those are the variables. What do we take as true, to keep it simple? Those are the assumptions. What should be as large or as small as possible? That's the objective. And what limits our choice? Those are the constraints.
The numbers that you already know, for example the price of a tray, are called parameters.
Not every model has an objective. The canteen model from the last lesson only predicts a time. But when you have to decide something, you need an objective and constraints.""")

    d.frame("Assumptions: how many pizzas?", [
        ("text", "A party has 30 guests, and a pizza has 8 slices. **Assumption:** each guest eats 3 slices.", 23),
        ("eq", r"\frac{30 \cdot 3}{8} = 11.25", "30 · 3 / 8 = 11.25", 28),
        ("bullets", [
            "You cannot order a quarter of a pizza. Round up: **12 pizzas**.",
            "With 2.5 slices per guest, you get 9.4, so **10 pizzas**.",
            "The assumption changes the order. So ask some guests how hungry they are!",
            "Write every assumption down. Then others can check it.",
        ], 23),
    ], section=secs[0], notes="""
[2:20–3:50] Let's order pizza. 30 guests, 8 slices per pizza, and we assume that everybody eats 3 slices. 30 times 3 is 90 slices, divided by 8 is 11.25. The shop doesn't sell a quarter of a pizza, so we order 12.
But where does the 3 come from? It's an assumption. If everybody eats only two and a half slices, 10 pizzas are enough. So this assumption matters, and it's worth asking a few guests.
You can't avoid assumptions. But you must write them down. Then other people can check them, and you know what to change when the model fails.
And always check the units: guests times slices per guest, divided by slices per pizza, gives pizzas. If the unit is wrong, the formula is wrong.""")

    d.frame("The best ticket price: formulation", [
        ("bullets", [
            "Your club shows a movie. At 100 pesos, 80 people come. 10 pesos more means 5 people fewer.",
            "**Variable:** the price p. **Assumption:** the number of guests is a straight line:",
        ], 23),
        ("eq", r"N(p) = 80 - 0.5(p - 100) = 130 - 0.5p", "N(p) = 130 − 0.5p", 27),
        ("bullets", [
            "**Objective:** make the income as large as possible:",
        ], 23),
        ("eq", r"R(p) = p \cdot N(p) = 130p - 0.5p^2", "R(p) = 130p − 0.5p²", 27),
    ], section=secs[1], notes="""
[3:50–5:20] Now a decision. Your club shows a movie. If the ticket is expensive, you get more money per person, but fewer people come. Which price is the best?
The variable is the price p. You know that 80 people come at 100 pesos, and that 10 pesos more means 5 people fewer. So one peso more means half a person fewer. We assume that this is always true, so the number of guests is a straight line: 130 minus 0.5 p.
The objective is the income: the price times the number of guests. That's 130 p minus 0.5 p squared. A parabola.""")

    def income(p):
        return p * (130 - 0.5 * p)

    d.frame("The best ticket price: solution", [
        ("cols", [
            ("eq", r"R'(p) = 130 - p = 0 \qquad p = 130", "R′(p) = 130 − p = 0, p = 130", 23),
            ("text", "65 guests, income 8450 pesos.", 21),
            ("text", "**But the room has only 60 seats:**", 21),
            ("eq", r"130 - 0.5p \le 60 \qquad p \ge 140", "130 − 0.5p ≤ 60, p ≥ 140", 23),
            ("text", "Take **p = 140**: 60 guests, income 8400 pesos.", 21),
        ], [
            ("plot", 4.3, dict(x=(-34, 272), y=(-1500, 9900), axes=False, polys=[([(0, 0), (0, 9300), (140, 9300), (140, 0)], GRAY_FILL)],
                               curves=[(income, 0, 260, MAROON)], paths=[([(0, 0), (266, 0)], MUTED, 1.5), ([(140, 0), (140, income(140))], ORANGE_INK, 3)],
                               points=[(140, income(140), "", "above")], labels=[(0, -700, "0", INK), (100, -700, "100", INK), (140, -700, "140", ORANGE_INK), (200, -700, "200", INK), (66, 1400, "too many guests", INK)], aspect=1.3)),
        ]),
    ], section=secs[1], notes="""
[5:20–7:10] You know how to solve this from Week 7. The derivative is 130 minus p. Set it to zero, and you get 130 pesos. Then 65 people come, and the income is 8450 pesos. Finished?
No! The room has only 60 seats. That's a constraint. So the number of guests must be at most 60, and this means the price must be at least 140. The best price from before isn't allowed any more. In the picture, the gray area is forbidden. To the right of the top, the curve falls. So take the first price that is allowed: 140 pesos. The income is 8400.
Now the interpretation: the small room costs you only 50 pesos. So don't rent a larger one! This remark is maybe more useful than the price itself.""")

    d.frame("The bake sale: formulation", [
        ("table", ["", "Cookies (tray)", "Brownies (tray)", "Available"], [
            ["Oven (hours)", "1", "2", "10"],
            ["Flour (cups)", "3", "2", "18"],
            ["Profit (pesos)", "120", "200", ""],
        ], [3, 3, 3, 3]),
        ("text", "**Variables:** x trays of cookies, y trays of brownies. **Objective:** P = 120x + 200y, as large as possible.", 22),
        ("eq", r"x + 2y \le 10 \qquad 3x + 2y \le 18 \qquad x \ge 0 \qquad y \ge 0", "x + 2y ≤ 10, 3x + 2y ≤ 18, x ≥ 0, y ≥ 0", 26),
        ("text", "Nobody bakes −3 trays. You know that, but the computer does not.", 22),
    ], section=secs[2], notes="""
[7:10–8:50] Now two variables. Your class bakes cookies and brownies. A tray of cookies needs one hour in the oven and 3 cups of flour. A tray of brownies needs 2 hours and 2 cups. You have 10 hours and 18 cups.
The variables are x and y, the numbers of trays. The objective is the profit: 120 x plus 200 y. Every row of the table becomes one constraint. Oven: x plus 2y is at most 10. Flour: 3x plus 2y is at most 18.
And don't forget the last two: x and y can't be negative. For you, that's clear. But a computer may happily tell you to bake minus 3 trays of cookies.""")

    d.frame("The bake sale: solution", [
        ("cols", [
            ("table", ["(x, y)", "Oven", "Flour", "Profit"], [
                ["(4, 3)", "10", "18", "1080"],
                ["(2, 4)", "10", "14", "1040"],
                ["(0, 5)", "10", "10", "1000"],
                ["(3, 3)", "9", "15", "960"],
            ], [1.5, 1.3, 1.3, 1.5]),
            ("bullets", [
                "A choice that satisfies all constraints is **feasible**.",
                "Best: **4 trays of cookies, 3 trays of brownies**.",
            ], 21),
        ], [
            ("plot", 4.3, dict(x=(-0.9, 7.6), y=(-0.9, 6.3), polys=[([(0, 0), (6, 0), (4, 3), (0, 5)], GOLD_FILL)],
                               paths=[([(-0.6, 5.3), (7.4, 1.3)], MAROON, 3), ([(2, 6), (6.4, -0.6)], ORANGE_INK, 3)],
                               points=[(4, 3, "(4, 3)", "right")], labels=[(6.6, 2.35, "oven", MAROON), (3.2, 5.6, "flour", ORANGE_INK)], aspect=1.2)),
        ]),
    ], section=secs[2], notes="""
[8:50–10:20] How do we solve it? There are only a few whole numbers, so we can try them all. A choice that satisfies every constraint is called feasible. In the picture, those are the points in the shaded area.
The best one is 4 trays of cookies and 3 trays of brownies, with a profit of 1080 pesos. Look where the point is: at the corner, where both lines meet. All the oven time and all the flour are used.
On the lesson page, you can drag the point yourself and watch the profit.""")

    d.frame("Try everything in Python", [
        ("code", "best = (0, 0, 0)\nfor x in range(11):\n    for y in range(11):\n        if x + 2*y <= 10 and 3*x + 2*y <= 18:\n            best = max(best, (120*x + 200*y, x, y))\nprint(best)", "(1080, 4, 3)"),
        ("bullets", [
            "Each constraint is one condition, and the objective is one formula.",
            "Change a number, and you see at once how the best choice changes.",
        ], 22),
    ], section=secs[2], notes="""
[10:20–11:10] In Python, two loops try all pairs. The if line has the constraints, and the next line has the objective. The computer keeps the best one: 1080 pesos with 4 and 3.
That's the nice thing about a clean formulation: it becomes code almost word by word.""")

    d.frame("One objective is enough", [
        ("block", "alert", "“The cheapest and the fastest and the prettiest”", [
            "These wishes fight each other. No model can satisfy all of them.",
        ], 23),
        ("bullets", [
            "Choose **one** objective.",
            "Turn the other wishes into **constraints**.",
            "“The cheapest solution that takes at most 3 days.”",
        ], 25),
    ], section=secs[3], notes="""
[11:10–12:00] A common mistake: too many objectives. We want the cheapest and the fastest and the prettiest solution. That doesn't work, because the cheapest one is usually not the fastest one.
Choose one objective. The other wishes become constraints, with a number that you can check. For example: the cheapest solution that takes at most 3 days.""")

    d.frame("AI connection: you get what you ask for", [
        ("table", ["Video", "Minutes watched", "People who liked it", "Minutes × share"], [
            ["A", "10", "30%", "3.0"],
            ["B", "6", "90%", "5.4"],
        ], [1.8, 3.2, 3.6, 3.2]),
        ("bullets", [
            "Objective “minutes watched”: the app shows video **A**.",
            "Objective “minutes times happy people”: it shows video **B**.",
            "Same data, same computer. Only the **formulation** is different.",
        ], 23),
        ("text", "Does an AI system do something strange? Ask first: **what was its objective?**", 23),
    ], section=secs[3], notes="""
[12:00–13:30] Training an AI model also has an objective, and the computer does exactly what the objective says. Not what you wanted. What you said.
A video app has two videos. People watch A for 10 minutes, but only 30 percent like it. They watch B for 6 minutes, and 90 percent like it. If the objective is minutes watched, the app shows A, all day long. If the objective is minutes times the share of happy people, it shows B.
The data are the same. The computer is the same. Only the formulation changed. So if an AI system does something strange, don't ask first if the computer made a mistake. Ask what its objective was.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: bracelets and keychains.",
        ], 20),
        ("bullets", [
            "Variables, assumptions, objective, constraints. Write them down first.",
            "Check the units, and check that the answer is allowed.",
            "**Team project:** fill in the formulation sheet at the end of the notes this week.",
        ], 20),
    ], notes="""
[13:30–14:20] Your turn. In the last exercise, you decide how many bracelets and keychains to make.
And one more thing: your team project starts this week. Find a team, choose one question from daily life, and fill in the formulation sheet at the end of the lesson notes. One page is enough. See you in the next lesson.""")
    return d


# ------------------------------------------------------------------ Lesson 16.3
def lesson_16_3():
    d = Deck(COURSE, "Difference equations", "Week 16 · Lesson 16.3")
    secs = ["One rule for one step", "Where does it settle?", "Growth with a limit"]

    d.title_slide("Difference equations", TOPIC, notes="""
[0:00–0:35] Money on an account, a cup of cocoa, a funny video in a school. All of them change step by step. In this lesson, you describe only one step. And from this one step, you get the whole future.""")

    d.outline(secs, notes="""
[0:35–0:50] Three parts: the rule, the value where everything settles, and growth that has a limit.""")

    d.frame("One rule for one step", [
        ("block", "block", "Difference equation", [
            "A rule that gives the next value from the present one, and a **starting value**.",
        ], 23),
        ("text", "Most rules come from one sentence:", 23),
        ("eq", r"\text{next value} = \text{present value} + \text{what comes in} - \text{what goes out}", "next = present + in − out", 25),
        ("bullets", [
            "The index n counts the steps. The value after n steps is:",
        ], 23),
        ("eq", r"x_n", "xₙ", 28),
    ], section=secs[0], notes="""
[0:50–2:00] How many games will a game library lend out in ten weeks? That's hard to say. But what happens in one week is easy: some games come back, and some new ones go out.
A difference equation describes exactly one step. It gives you the next value from the present one. Then you need a starting value, and you repeat.
Most of these rules come from one simple sentence: the next value is the present value, plus what comes in, minus what goes out.""")

    d.frame("Two simple rules", [
        ("table", ["", "Savings", "Views of a video"], [
            ["Start", "1000 pesos", "500 views"],
            ["One step", "add 200 every week", "20% more every day"],
            ["After 5 steps", "2000 pesos", "about 1244 views"],
        ], [2.6, 4.6, 4.6]),
        ("eq", r"x_{n+1} = x_n + 200 \qquad x_n = 1000 + 200n", "xₙ₊₁ = xₙ + 200, xₙ = 1000 + 200n", 26),
        ("eq", r"x_{n+1} = 1.2 \, x_n \qquad x_n = 500 \cdot 1.2^n", "xₙ₊₁ = 1.2 xₙ, xₙ = 500 · 1.2ⁿ", 26),
        ("text", "The formula on the right jumps directly to step n. It is called a **solution**.", 22),
    ], section=secs[0], notes="""
[2:00–3:20] Two simple cases. You save 200 pesos every week: add the same number in every step. That's a straight line. A video gets 20 percent more views every day: multiply by 1.2 in every step. That's exponential growth, from Week 3.
On the left, you see the rule from step to step. On the right, a formula that jumps directly to step n. That formula is called the solution of the difference equation. For the video after 5 days: 500 times 1.2 to the power of 5, so about 1244 views.""")

    d.frame("Some go, some come: the game library", [
        ("text", "Every week, 30% of the borrowed games come back, and 60 others are borrowed. We start with 50.", 23),
        ("eq", r"x_{n+1} = 0.7 \, x_n + 60 \qquad x_0 = 50", "xₙ₊₁ = 0.7 xₙ + 60, x₀ = 50", 28),
        ("table", ["Week", "0", "1", "2", "3"], [
            ["Games", "50", "95", "126.5", "148.55"],
            ["Change", "", "+45", "+31.5", "+22.05"],
        ], [2.4, 2.2, 2.2, 2.2, 2.2]),
        ("text", "The number grows, but the steps get smaller. **Where does it stop?**", 23),
    ], section=secs[0], notes="""
[3:20–4:40] The most useful rule does both: it multiplies and it adds. In the game library, 30 percent of the borrowed games come back every week. So 70 percent stay out. And 60 new games are borrowed. The rule: 0.7 times x plus 60.
Start with 50 games. After one week, 0.7 times 50 is 35, plus 60 is 95. Then 126.5, then 148.55. Half a game? Don't worry, it's a model.
Look at the last row. The number still grows, but the steps get smaller. So maybe it stops somewhere. But where?""")

    d.frame("The fixed point", [
        ("block", "block", "A value that does not change any more", [
            ("eq", r"x^{\ast} = a \, x^{\ast} + b \qquad x^{\ast} = \frac{b}{1 - a} \qquad (a \ne 1)", "x* = b/(1 − a)", 27),
        ], 22),
        ("text", "**Game library:**", 23),
        ("eq", r"x^{\ast} = \frac{60}{1 - 0.7} = 200", "x* = 60/(1 − 0.7) = 200", 27),
        ("text", "With 200 games out, 60 come back and 60 go out. **Everything is in balance.**", 23),
    ], section=secs[1], notes="""
[4:40–5:50] If it stops, then the next value is the same as the present one. We call this value a fixed point, and we write x star. Put it on both sides of the rule and solve. You get b divided by 1 minus a.
For the library: 60 divided by 0.3 is 200. Check it. If 200 games are out, 30 percent of them come back, that's 60. And 60 new ones go out. In balance.
This is also useful for the library: it needs at least 200 games, or people will find empty shelves.""")

    lib = [50]
    for _ in range(14):
        lib.append(0.7 * lib[-1] + 60)
    high = [380]
    for _ in range(14):
        high.append(0.7 * high[-1] + 60)
    d.frame("The distance shrinks", [
        ("cols", [
            ("eq", r"x_{n+1} - x^{\ast} = a \, (x_n - x^{\ast})", "xₙ₊₁ − x* = a (xₙ − x*)", 24),
            ("text", "In each step, the distance to the fixed point is multiplied by a. So:", 21),
            ("eq", r"x_n = x^{\ast} + a^n (x_0 - x^{\ast})", "xₙ = x* + aⁿ (x₀ − x*)", 26),
            ("text", "If a is between −1 and 1, the values **settle there from every start**.", 21),
        ], [
            ("plot", 4.3, dict(x=(-1.9, 14.8), y=(-55, 410), axes=False,
                               paths=[([(0, 0), (14.4, 0)], MUTED, 1.5), ([(0, 200), (14.4, 200)], ORANGE_INK, 2), (list(enumerate(lib)), MAROON, 2), (list(enumerate(high)), GOLD, 2)],
                               points=[(n, v, "", "above") for n, v in enumerate(lib)] + [(n, v, "", "above") for n, v in enumerate(high)],
                               labels=[(k, -27, str(k), INK) for k in (0, 5, 10)] + [(-1, k, str(k), INK) for k in (0, 200, 400)] + [(12.4, 235, "x* = 200", ORANGE_INK)], aspect=1.25)),
        ]),
    ], section=secs[1], notes="""
[5:50–7:30] Why does it go there? Here's a nice trick. Don't look at x. Look at the distance between x and the fixed point. If you subtract the two equations, the number b disappears. What's left: the new distance is a times the old distance.
In the library, a is 0.7. So the distance shrinks to 70 percent every week. After n steps, it's multiplied by a to the power of n. That gives the solution at the bottom.
If a is between minus 1 and 1, the power goes to zero, and x settles at the fixed point. And it doesn't matter where you start. In the picture, one line starts at 50 and the other at 380. Both end at 200.""")

    d.frame("What the number a tells you", [
        ("table", ["a", "What happens"], [
            ["between 0 and 1", "settles, always from the same side"],
            ["between −1 and 0", "settles, but jumps from side to side"],
            ["equal to 1", "adds b in every step"],
            ["larger than 1", "runs away, faster and faster"],
            ["smaller than −1", "jumps from side to side, and the jumps grow"],
        ], [4, 7.8]),
        ("text", "On the lesson page, move the slider for a and watch all five cases.", 23),
    ], section=secs[1], notes="""
[7:30–8:30] So the number a decides everything. Between 0 and 1, the values settle calmly. If a is negative, but larger than minus 1, they also settle, but they jump from one side to the other. If a is 1, you just add b every time. And if a is larger than 1, the values run away from the fixed point.
Go to the lesson page and move the slider. It takes one minute, and you'll remember it.""")

    d.frame("When can I drink my cocoa?", [
        ("text", "85 °C in a room with 25 °C. Every minute, the **difference** to the room becomes 10% smaller.", 23),
        ("eq", r"T_{n+1} = 0.9 \, T_n + 2.5 \qquad T_n = 25 + 60 \cdot 0.9^n", "Tₙ₊₁ = 0.9 Tₙ + 2.5, Tₙ = 25 + 60 · 0.9ⁿ", 26),
        ("text", "You like it at 55 °C or less:", 23),
        ("eq", r"0.9^n \le 0.5 \qquad n \ge \frac{\ln 0.5}{\ln 0.9} \approx 6.6", "0.9ⁿ ≤ 0.5, n ≥ 6.6", 26),
        ("text", "**Wait 7 minutes.** Where does the 0.9 come from? Measure: 60, 54, 48.6. Then divide: 54/60 = 0.9 and 48.6/54 = 0.9.", 22),
    ], section=secs[1], notes="""
[8:30–10:10] A cup of cocoa has 85 degrees, and the room has 25. Every minute, the difference to the room becomes 10 percent smaller. That's exactly our distance rule, with a equal to 0.9. The fixed point is 25 degrees, the temperature of the room. Of course: the cocoa doesn't become colder than the room.
The difference at the start is 60, so the solution is 25 plus 60 times 0.9 to the power of n. When do we reach 55 degrees? When the difference is half of 60. With a logarithm, you get 6.6. So wait 7 minutes.
And how do you find the 0.9? With a thermometer. Subtract 25 from each value and divide neighbors. If the quotient is always about the same, the assumption is good.""")

    lim, free = [10], [10]
    for _ in range(18):
        lim.append(lim[-1] + 0.6 * lim[-1] * (1 - lim[-1] / 800))
        free.append(free[-1] * 1.6)
    d.frame("Growth with a limit", [
        ("cols", [
            ("eq", r"x_{n+1} = x_n + r \, x_n \left( 1 - \frac{x_n}{K} \right)", "xₙ₊₁ = xₙ + r xₙ (1 − xₙ/K)", 25),
            ("bullets", [
                "K is the limit, for example 800 students.",
                "Few people know the video: the bracket is almost 1. Fast growth.",
                "Almost everybody knows it: the bracket is almost 0. The growth stops.",
            ], 21),
        ], [
            ("plot", 4.3, dict(x=(-2.6, 18.8), y=(-120, 1000), axes=False,
                               paths=[([(0, 0), (18.4, 0)], MUTED, 1.5), ([(0, 800), (18.4, 800)], ORANGE_INK, 2), (list(enumerate(free))[:10], GOLD, 3), (list(enumerate(lim)), MAROON, 3)],
                               points=[(n, v, "", "above") for n, v in enumerate(lim)],
                               labels=[(k, -60, str(k), INK) for k in (0, 5, 10, 15)] + [(-1.3, k, str(k), INK) for k in (0, 400, 800)] + [(4.6, 650, "without a limit", ORANGE_INK), (13, 420, "with the limit", MAROON)], aspect=1.25)),
        ]),
    ], section=secs[2], notes="""
[10:10–11:50] 20 percent more every day can't go on forever. There aren't enough people on Earth. So growth needs a brake, and here it is: the bracket.
K is the largest possible value. In a school with 800 students, K is 800. In the beginning, only 10 students know the funny video. 10 divided by 800 is almost zero, so the bracket is almost 1, and the video spreads fast. When almost everybody knows it, the bracket is almost 0, and nothing more happens.
Look at the two curves. In the first five days, you can't see a difference! So the early data don't tell you where the limit is. Remember that when somebody shows you a curve that goes up.
And a warning: with a very large r, this model jumps above 800 students. That's impossible. Always ask if a result can be true.""")

    d.frame("AI connection: a smooth training curve", [
        ("text", "The error of an AI model in training jumps up and down. Many tools draw a **moving average**:", 22),
        ("eq", r"m_{n+1} = 0.9 \, m_n + 0.1 \, x_n", "mₙ₊₁ = 0.9 mₙ + 0.1 xₙ", 28),
        ("bullets", [
            "Keep 90% of the old value, and take 10% of the news.",
            "Suppose the error is always 5, and we start with 0. The fixed point is 0.5/0.1 = 5. Right!",
            "But after 10 steps, the value is only 3.26. The curve is **too low in the beginning**.",
            "The solution shows the repair: divide by 1 − 0.9ⁿ.",
        ], 21),
    ], section=secs[2], notes="""
[11:50–13:30] When an AI model is trained, the program shows an error after every step, and this number jumps around. You can't see if the training works. So many tools draw a smooth curve, and they use a difference equation: keep 90 percent of the old smooth value, and take 10 percent of the newest number. The program has to remember only one number.
Let's test it. Suppose the error is always exactly 5, and we start with 0. Then b is 0.5, and the fixed point is 5. Good. But after 10 steps, the smooth value is only 3.26. So the curve starts too low, and it looks better than the truth.
Because you know the solution, you can repair it: divide by 1 minus 0.9 to the power of n. Then the value is right from the first step.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: a phone on the charger.",
        ], 20),
        ("bullets", [
            "Describe one step, and repeat it.",
            "The fixed point is b/(1 − a). The distance to it is multiplied by a in each step.",
            "Real growth has a limit. Check if your result is possible.",
        ], 20),
    ], notes="""
[13:30–14:10] Your turn. In the last exercise, you charge a phone. You'll see why the last 20 percent take so long.
In this lesson, one value always gave exactly one next value. In the next lesson, the next step is random.""")
    return d


# ------------------------------------------------------------------ Lesson 16.4
def lesson_16_4():
    d = Deck(COURSE, "Markov chains", "Week 16 · Lesson 16.4")
    secs = ["States and probabilities", "Looking ahead", "The long run", "Data and text"]

    d.title_slide("Markov chains", TOPIC, notes="""
[0:00–0:35] Will it rain tomorrow? What will your cat do next? The next step is random, but it isn't completely wild. Some steps are more likely than others. A small matrix can describe this, and it can even look into the far future.""")

    d.outline(secs, notes="""
[0:35–0:50] We build the matrix, we look some days ahead, then we look at the long run. At the end, the chain writes text.""")

    d.frame("What is a Markov chain?", [
        ("bullets", [
            "A list of **states**: for example sunny and rainy.",
            "A **transition probability** for each pair: from one state to the other in one step.",
        ], 24),
        ("block", "block", "The Markov assumption", [
            "The next state depends **only on the present state**, not on how you came there.",
        ], 23),
        ("bullets", [
            "A board game with dice: exactly true. Only your square matters.",
            "The weather: a simplification.",
        ], 24),
    ], section=secs[0], notes="""
[0:50–2:10] A Markov chain has states. At each step, the system is in exactly one of them. For the weather, we take two: sunny and rainy. And it has transition probabilities: how likely is it to go from one state to another in one step?
There's one big assumption. The next state depends only on the present state, not on the past. In a board game, that's exactly true. If you stand on square 12, nobody asks how you came there. For the weather, it's a simplification. As always: write the assumption down, and check it.""")

    d.frame("The transition matrix", [
        ("bullets", [
            "After a sunny day: sunny with 0.8, rainy with 0.2.",
            "After a rainy day: sunny with 0.4, rainy with 0.6.",
        ], 24),
        ("eq", r"M = " + WEATHER, "M: columns (0.8, 0.2) and (0.4, 0.6)", 32),
        ("bullets", [
            "Each **column** is “from”, and each **row** is “to”. The order is sunny, rainy.",
            "Each column has the sum **1**, because something must happen.",
        ], 24),
    ], section=secs[0], notes="""
[2:10–3:20] Now we write the probabilities into a matrix. The first column says: from sunny. It goes to sunny with 0.8 and to rainy with 0.2. The second column says: from rainy. To sunny with 0.4, to rainy with 0.6.
So columns are from, and rows are to. Every column has the sum 1, because something must happen tomorrow. That's a good test for your matrix.
Be careful with other books: some of them write it the other way round. Then the rows have the sum 1.""")

    d.frame("One step is one multiplication", [
        ("block", "block", "Theorem", [
            ("eq", r"\mathbf{p}_{n+1} = M \mathbf{p}_n \qquad \text{so} \qquad \mathbf{p}_n = M^n \mathbf{p}_0", "pₙ₊₁ = M pₙ, so pₙ = Mⁿ p₀", 28),
        ], 22),
        ("text", "**Why?** It can be sunny tomorrow in two ways. Add both (Lesson 10.3):", 23),
        ("eq", r"P(\text{sunny tomorrow}) = 0.8 \cdot P(\text{sunny today}) + 0.4 \cdot P(\text{rainy today})", "P(sunny tomorrow) = 0.8 · P(sunny today) + 0.4 · P(rainy today)", 23),
        ("text", "This is the first row of M times the column of today.", 23),
    ], section=secs[1], notes="""
[3:20–4:30] Write the probabilities of today as a column, p. Then the probabilities of tomorrow are M times p. That's the whole theorem.
Why? How can it be sunny tomorrow? Either it's sunny today and it stays sunny, or it's rainy today and it changes. Add the two ways. You know this from Week 10: the law of total probability. And now look at the sum: it's exactly row times column.
For two days, multiply twice. For n days, take the power of the matrix.""")

    d.frame("Worked example: today is sunny", [
        ("eq", r"\mathbf{p}_1 = " + WEATHER + r" \begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 0.8 \\ 0.2 \end{bmatrix}", "p₁ = (0.8, 0.2)", 25),
        ("eq", r"\mathbf{p}_2 = " + WEATHER + r" \begin{bmatrix} 0.8 \\ 0.2 \end{bmatrix} = \begin{bmatrix} 0.64 + 0.08 \\ 0.16 + 0.12 \end{bmatrix} = \begin{bmatrix} 0.72 \\ 0.28 \end{bmatrix}", "p₂ = (0.72, 0.28)", 25),
        ("eq", r"\mathbf{p}_3 = M \mathbf{p}_2 = \begin{bmatrix} 0.688 \\ 0.312 \end{bmatrix}", "p₃ = (0.688, 0.312)", 25),
        ("text", "In three days, it is sunny with the probability **0.688**.", 23),
    ], section=secs[1], notes="""
[4:30–5:50] Let's do it. Today is sunny, so the first entry is 1 and the second is 0. Multiply: tomorrow, 0.8 and 0.2. That's just the first column.
Now the day after tomorrow. First row: 0.8 times 0.8 is 0.64, plus 0.4 times 0.2 is 0.08. Together 0.72. Second row: 0.16 plus 0.12 is 0.28. And the sum is 1. Good.
One more step gives 0.688. The numbers go down: 0.8, 0.72, 0.688. The steps get smaller. You've seen this in the last lesson!""")

    sun, rain = [1.0], [0.0]
    for _ in range(9):
        sun.append(0.8 * sun[-1] + 0.4 * (1 - sun[-1]))
        rain.append(0.8 * rain[-1] + 0.4 * (1 - rain[-1]))
    d.frame("The chain forgets its start", [
        ("cols", [
            ("bullets", [
                "Gold: today is **sunny**.",
                "Maroon: today is **rainy**.",
                "After about 5 days, both are the same: **two of three days are sunny**.",
                "This is the **steady state**.",
            ], 23),
        ], [
            ("plot", 4.4, dict(x=(-1.2, 9.6), y=(-0.16, 1.1), axes=False,
                               paths=[([(0, 0), (9.4, 0)], MUTED, 1.5), ([(0, 2 / 3), (9.4, 2 / 3)], ORANGE_INK, 1.75), (list(enumerate(sun)), GOLD, 3), (list(enumerate(rain)), MAROON, 3)],
                               points=[(n, v, "", "above") for n, v in enumerate(sun)] + [(n, v, "", "above") for n, v in enumerate(rain)],
                               labels=[(k, -0.08, str(k), INK) for k in (0, 3, 6, 9)] + [(-0.6, 0, "0", INK), (-0.6, 1, "1", INK), (-0.6, 2 / 3, "2/3", ORANGE_INK), (6.6, 0.9, "P(sunny)", INK)], aspect=1.25)),
        ]),
    ], section=secs[2], notes="""
[5:50–7:00] Here's the probability of a sunny day, day after day. The gold line starts with a sunny day, and the maroon line starts with a rainy day. They begin as far apart as possible. But after about five days, they're almost the same. The chain has forgotten how it started.
Both go to two thirds. This is called the steady state. In the long run, two of three days are sunny, no matter what the weather is today.""")

    d.frame("Find the steady state", [
        ("block", "block", "One step does not change it", [
            ("eq", r"M \mathbf{p} = \mathbf{p} \qquad \text{and the entries of } \mathbf{p} \text{ have the sum } 1", "M p = p, entries with sum 1", 26),
        ], 22),
        ("text", "It is an **eigenvector with the eigenvalue 1** (Lesson 5.4), and also a **fixed point** (Lesson 16.3).", 22),
        ("eq", r"0.8s + 0.4r = s \qquad 0.4r = 0.2s \qquad s = 2r", "0.8s + 0.4r = s, s = 2r", 26),
        ("eq", r"s + r = 1 \qquad s = \frac{2}{3} \qquad r = \frac{1}{3}", "s = 2/3, r = 1/3", 26),
    ], section=secs[2], notes="""
[7:00–8:40] How do you compute it, without many steps? In the steady state, one more step changes nothing. So M times p equals p. Do you recognize this equation? It's an eigenvector, and the eigenvalue is 1. It's also the fixed point from the last lesson. Everything comes together here.
Take the first row: 0.8 s plus 0.4 r equals s. So 0.4 r equals 0.2 s. This has a nice meaning: as many days change from rainy to sunny as from sunny to rainy. In balance. So s is 2 times r. Together they're 1, so s is two thirds and r is one third.""")

    d.frame("Does every chain forget?", [
        ("block", "block", "Theorem", [
            "If some power of M has only **positive** entries, there is exactly one steady state, and the chain goes to it **from every start**.",
        ], 22),
        ("bullets", [
            "**A trap:** you never leave the last square of a board game. Sooner or later, everybody is there.",
            "**A strict change:** a traffic light that changes at every step never settles.",
        ], 23),
        ("eq", r"M = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}", "M: columns (0, 1) and (1, 0)", 27),
    ], section=secs[2], notes="""
[8:40–9:50] Does this always work? Almost. There's a theorem: if some power of the matrix has only positive entries, there is exactly one steady state, and the chain goes there from every start. In words: in some fixed number of steps, you can get from every state to every state.
Here are two chains that behave differently. A trap: in a board game, you never leave the last square. So the long run is boring. And a strict change: a light that switches at every step. If you know the color now, you know it forever. This chain never forgets.""")

    d.frame("A day with a cat", [
        ("text", "Every hour, the cat sleeps, eats or plays:", 22),
        ("eq", r"\begin{bmatrix} 0.7 & 0.6 & 0.1 \\ 0.2 & 0.2 & 0.2 \\ 0.1 & 0.2 & 0.7 \end{bmatrix} \begin{bmatrix} 0.5 \\ 0.2 \\ 0.3 \end{bmatrix} = \begin{bmatrix} 0.5 \\ 0.2 \\ 0.3 \end{bmatrix}", "M (0.5, 0.2, 0.3) = (0.5, 0.2, 0.3)", 25),
        ("bullets", [
            "Second row: whatever it has just done, it eats next with the probability 0.2.",
            "Steady state: 12 hours of sleep, 4.8 hours of food and 7.2 hours of play per day.",
        ], 23),
    ], section=secs[2], notes="""
[9:50–11:10] Three states work in the same way. Every hour, a cat sleeps, eats or plays. The columns are from sleep, from food and from play. Look at the last column: after an hour of play, the cat plays again with probability 0.7.
And look at the second row: 0.2, 0.2, 0.2. Whatever the cat has just done, the chance that it eats next is the same. If you have a cat, you know this is realistic.
Is 0.5, 0.2, 0.3 the steady state? Multiply, and you get the same vector back. So yes. The cat sleeps half of the time: 12 hours a day.""")

    d.frame("The matrix comes from counting", [
        ("text", "Weather notes for 11 days: **S S S R R S S R S S S**. That is 10 steps.", 23),
        ("table", ["", "From S", "From R"], [["To S", "5", "2"], ["To R", "2", "1"], ["Sum", "7", "3"]], [2.6, 3, 3]),
        ("text", "Divide each column by its sum:", 23),
        ("eq", r"M \approx \begin{bmatrix} 0.71 & 0.67 \\ 0.29 & 0.33 \end{bmatrix}", "M: columns (0.71, 0.29) and (0.67, 0.33)", 27),
    ], section=secs[3], notes="""
[11:10–12:10] Where do the numbers come from? You count. Here are weather notes for 11 days. Go from day to day and count the pairs. Sunny to sunny: 5 times. Sunny to rainy: 2 times. Then divide each column by its sum.
But be honest: only 3 steps start with a rainy day. So the second column is a rough estimate. With more days, it becomes better. That's the Law of Large Numbers again.""")

    d.frame("AI connection: a tiny language model", [
        ("text", "Training text: *the cat sees the dog . the dog sees the cat . the cat sleeps .*", 21),
        ("bullets", [
            "The states are **words**. After “the” comes “cat” 3 times and “dog” 2 times.",
            "So pick “cat” with 0.6 and “dog” with 0.4. Then repeat with the new word.",
            "It can write: “the dog sees the cat sleeps .” New, but a bit strange!",
        ], 22),
        ("block", "block", "A large language model", [
            "The same loop: probabilities, pick a word, repeat. But it looks at **thousands of words** before, not only at one.",
        ], 21),
    ], section=secs[3], notes="""
[12:10–13:50] And now the chain learns to write. The states are words. Our training text has three short sentences. What comes after the word the? Three times cat, and two times dog. So the probability of cat is 3 out of 5, and of dog 2 out of 5.
Now start with the, pick the next word at random, then the next one, and so on. You can get: the dog sees the cat sleeps. That sentence isn't in the training text. The machine made it up. It's also strange, because the chain has already forgotten how the sentence began.
A large language model has the same basic loop: compute the probabilities of the next word, pick one, repeat. But it looks at thousands of words before, not only at one. That's why its sentences make sense.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: bikes at the beach.",
        ], 20),
        ("bullets", [
            "Columns are “from”, and each column has the sum 1.",
            "One step is one multiplication by M.",
            "The steady state is an eigenvector with the eigenvalue 1.",
        ], 20),
    ], notes="""
[13:50–14:40] Your turn. Do the questions, run the tutorial, and let the machine write with your own text. Then take the practice quiz.
And don't forget your team project: the formulation sheet is due this week. In Week 17, you test your model and find out which of its numbers matter most. See you then!""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]  # for example 16-2, to rebuild one deck
    for key, build, name in [("16-1", lesson_16_1, "week16-lesson16-1-the-modeling-cycle.pptx"),
                             ("16-2", lesson_16_2, "week16-lesson16-2-from-words-to-a-formulation.pptx"),
                             ("16-3", lesson_16_3, "week16-lesson16-3-difference-equations.pptx"),
                             ("16-4", lesson_16_4, "week16-lesson16-4-markov-chains.pptx")]:
        if only and key not in only:
            continue
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
