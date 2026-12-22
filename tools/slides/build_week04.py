"""Build the four Week 4 lesson decks (Topic 3, part 1: vectors and matrices).

    python tools/slides/build_week04.py

Writes weeks/week-04/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 13-18 minutes.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pptx.dml.color import RGBColor  # noqa: E402

from beamer_theme import INK, MAROON, ORANGE_INK, Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-04" / "slides"
TOPIC = "Week 4 · Linear Algebra"
GOLD_INK = RGBColor(0x8F, 0x6F, 0x10)  # gold that stays readable on white
PEACH = RGBColor(0xF8, 0xD9, 0xC2)
ROSE = RGBColor(0xE6, 0xC3, 0xC6)
O = (0, 0)


def mat(*rows):
    return r"\begin{bmatrix}" + r" \\ ".join(" & ".join(str(v) for v in r) for r in rows) + r"\end{bmatrix}"


def col(*entries):
    return mat(*[(v,) for v in entries])


# ------------------------------------------------------------------ Lesson 4.1
def lesson_4_1():
    d = Deck(COURSE, "Vectors and norms", "Week 4 · Lesson 4.1")
    secs = ["Data as vectors", "Vector operations", "Length: the norm", "Unit vectors and distance"]

    d.title_slide("Vectors and Norms", TOPIC, notes="""
[0:00–0:30] Welcome to Week 4, and to a new topic: linear algebra. This is how AI stores its data and does most of its calculations.
In this lesson we start with vectors. By the end you should be able to add and scale vectors, find their length, and measure the distance between two of them.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: data as vectors, the basic operations, the length of a vector, which is called the norm, and finally unit vectors and distance.""")

    d.frame("Data as vectors", [
        ("cols", [
            ("bullets", [
                "A **vector** is an ordered list of numbers.",
                "Each number is a **component**.",
                "The number of components is the **dimension**.",
                "In a sentence we write (5, 7, 82).",
            ], 21),
        ], [
            ("eq", r"\mathbf{v} = " + col("v_1", "v_2", "v_3") + " = " + col(5, 7, 82), "v = (v₁, v₂, v₃) = (5, 7, 82)", 28),
            ("text", "One student: 5 hours of study, 7 hours of sleep, a score of 82.", 19),
        ]),
        ("block", "alert", "Order matters", [
            "The sets {3, 2} and {2, 3} are equal, but the vectors (3, 2) and (2, 3) are **different**.",
        ], 20),
    ], section=secs[0], notes="""
[0:45–2:15] A vector is an ordered list of numbers. Each number is called a component, and the number of components is the dimension.
Here's one that describes a student: 5 hours of study, 7 hours of sleep, and a quiz score of 82. It has three components, so we say it is in R 3.
We usually write a vector as a column, in bold. To save space in a sentence, we write the same thing in parentheses, with commas.
Compare this with the sets from Week 2. In a set, order doesn't matter. In a vector it does, because every position has its own meaning. 5 hours of study and 7 hours of sleep is not the same as 7 hours of study and 5 hours of sleep.""")

    d.frame("Vectors as arrows", [
        ("cols", [
            ("bullets", [
                "Start at the origin.",
                "Go **across** by the first component.",
                "Go **up or down** by the second.",
                "Three components: an arrow in space.",
                "400 components: no picture, but the same rules.",
            ], 21),
        ], [
            ("plot", 3.7, dict(x=(-1, 5), y=(-1, 3.5), arrows=[(O, (3, 2), MAROON)],
                               dashes=[((3, 0), (3, 2)), ((0, 2), (3, 2))],
                               labels=[(1.3, 1.4, "v", MAROON), (3.7, 2.35, "(3, 2)", INK)], aspect=1.33)),
        ]),
    ], section=secs[0], notes="""
[2:15–3:00] A vector with two components has a picture: an arrow. For the vector 3, 2, start at the origin, go 3 across and 2 up, and draw the arrow to that point.
With three components, the arrow is in space. With 400 components, we can't draw it anymore. But every rule you learn today works exactly the same way, and that's what makes vectors so useful for data.""")

    d.frame("Adding, subtracting and scaling", [
        ("text", "Work **component by component**. A number that multiplies a vector is called a **scalar**.", 21),
        ("block", "example", "a = (3, 1) and b = (1, 2)", [
            ("eq", r"\mathbf{a} + \mathbf{b} = " + col(4, 3) + r" \qquad \mathbf{a} - \mathbf{b} = " + col(2, -1) + r" \qquad 2\mathbf{a} = " + col(6, 2),
             "a + b = (4, 3)   a − b = (2, −1)   2a = (6, 2)"),
            "Scale first, then add:   2a − 3b = (6, 2) − (3, 6) = **(3, −4)**",
        ], 20),
        ("block", "alert", "Dimensions must match", ["(1, 2) + (3, 4, 5) is **not defined**."], 20),
    ], section=secs[1], notes="""
[3:00–4:30] The operations are simple: work component by component. Let a be 3, 1 and b be 1, 2.
To add, combine the matching components: 3 plus 1 is 4, and 1 plus 2 is 3. To subtract: 2 and negative 1. To multiply by a number, which we call a scalar, multiply every component. Two a is 6, 2.
You can combine them. For 2a minus 3b, scale first: 6, 2 minus 3, 6. That gives 3, negative 4.
One rule: both vectors need the same dimension. You can't add a vector with two components to one with three.""")

    d.frame("What the operations look like", [
        ("cols", [
            ("plot", 3.5, dict(x=(-1, 5), y=(-1, 3.5), arrows=[(O, (4, 3), GOLD_INK), (O, (3, 1), MAROON), ((3, 1), (4, 3), ORANGE_INK)],
                               labels=[(1.8, 0.2, "a", MAROON), (3.9, 1.8, "b", ORANGE_INK), (1.5, 1.8, "a + b", GOLD_INK)], aspect=1.33)),
            ("text", "**Add**: put the second arrow at the tip of the first.", 19),
        ], [
            ("plot", 3.5, dict(x=(-3, 5), y=(-2.5, 3.5), arrows=[(O, (4, 2), GOLD_INK), (O, (2, 1), MAROON), (O, (-2, -1), ORANGE_INK)],
                               labels=[(0.9, 1.05, "v", MAROON), (3.1, 2.15, "2v", GOLD_INK), (-1.1, -1.2, "−v", ORANGE_INK)], aspect=1.33)),
            ("text", "**Scale**: stretch or shrink. A negative scalar turns it around.", 19),
        ]),
    ], section=secs[1], notes="""
[4:30–5:30] Each operation has a picture. On the left, addition: draw a, then start b at the tip of a. The arrow from the origin to where you end up is a plus b. It's like walking: first a, then b.
On the right, scaling. Two v points the same way as v and is twice as long. Negative v has the same length but points the opposite way.""")

    d.frame("Example: sales data", [
        ("text", "A shop counts the **notebooks, pens and folders** it sells each week.", 21),
        ("table", ["", "Calculation", "Result"], [
            ["Week 1, Week 2", "p and q", "(12, 5, 8) and (10, 7, 14)"],
            ["Total", "p + q", "**(22, 12, 22)**"],
            ["Change", "q − p", "**(−2, 2, 6)**"],
            ["Average", "½ (p + q)", "**(11, 6, 11)**"],
        ], [3.2, 3.4, 5.5]),
        ("text", "The change is read by position: 2 fewer notebooks, 2 more pens, 6 more folders.", 20),
    ], section=secs[1], notes="""
[5:30–6:20] Here's a quick example with data. A shop counts the notebooks, pens and folders it sells. Week 1 is 12, 5, 8. Week 2 is 10, 7, 14.
Add the vectors to get the total. Subtract week 1 from week 2 to get the change. Notebooks went down by 2, pens went up by 2, folders went up by 6. Take half of the total to get the weekly average.
One line of vector arithmetic does the work of three separate calculations.""")

    d.frame("Theorem: properties of vector operations", [
        ("table", ["Property", "Name"], [
            ["u + v = v + u", "commutative"],
            ["(u + v) + w = u + (v + w)", "associative"],
            ["v + 0 = v   and   v + (−v) = 0", "zero and opposite"],
            ["c(u + v) = cu + cv", "distributive over vectors"],
            ["(c + d)v = cv + dv", "distributive over scalars"],
        ], [6.4, 5.7]),
        ("block", "block", "Why the first one is true", [
            "Component i of u + v is uᵢ + vᵢ, and uᵢ + vᵢ = vᵢ + uᵢ for ordinary numbers.",
        ], 20),
    ], section=secs[1], notes="""
[6:20–7:30] These rules always hold, for vectors of any dimension, so we call them a theorem. You can add in any order. You can group a sum any way you like. Adding the zero vector changes nothing, and a vector plus its opposite is zero. And scalars distribute, in both directions.
Why are they true? Look at one component. Component i of u plus v is u i plus v i. Those are ordinary numbers, so you can swap them. That's the whole proof of the first rule, and the others work the same way.""")

    d.frame("Example: solving for a vector", [
        ("block", "example", "Find x if 2x + (1, −3) = (7, 5)", [
            "Subtract (1, −3) from both sides:   2x = (6, 8)",
            "Multiply both sides by ½:   **x = (3, 4)**",
            "Check:   2(3, 4) + (1, −3) = (6, 8) + (1, −3) = (7, 5)  ✓",
        ], 21),
        ("text", "The properties are what allow these steps.", 20),
    ], section=secs[1], notes="""
[7:30–8:15] Because the rules are the same as for numbers, you can solve vector equations the way you solve ordinary ones. Here x is a vector.
Subtract 1, negative 3 from both sides: 2x is 6, 8. Take half: x is 3, 4. Then check it in the original equation. It works.""")

    d.frame("The length of a vector", [
        ("cols", [
            ("eq", r"\lVert \mathbf{v} \rVert = \sqrt{v_1^2 + v_2^2 + \cdots + v_n^2}", "‖v‖ = √(v₁² + v₂² + … + vₙ²)", 26),
            ("text", "**Square** every component, **add**, take the **square root**.", 20),
            ("block", "example", "Worked examples", [
                "‖(3, 4)‖ = √(9 + 16) = √25 = **5**",
                "‖(2, −1, 2)‖ = √(4 + 1 + 4) = √9 = **3**",
            ], 20),
        ], [
            ("plot", 4.0, dict(x=(-1, 5), y=(-1, 5), arrows=[(O, (3, 4), MAROON)], dashes=[(O, (3, 0)), ((3, 0), (3, 4))],
                               labels=[(1.1, 2.3, "5", MAROON), (3.4, 2, "4", INK), (1.5, 0.35, "3", INK)], aspect=1.0)),
        ]),
    ], section=secs[2], notes="""
[8:15–10:00] How long is a vector? Look at 3, 4. It's the longest side of a right triangle with legs 3 and 4. By the Pythagorean theorem, its length is the square root of 9 plus 16. That's root 25, which is 5.
The length of a vector is called its norm, and we write it with double bars. The same formula works in every dimension: square every component, add the squares, take the square root. In sigma notation from last week, it's the square root of the sum of v i squared.
Try three components: 2, negative 1, 2. The squares are 4, 1 and 4. They add to 9, so the norm is 3. Notice that the minus sign disappears when you square.""")

    d.frame("Theorem: properties of the norm", [
        ("block", "block", "For all vectors a, b and every scalar c", [
            "**1.**  ‖a‖ ≥ 0, and ‖a‖ = 0 only when a = 0",
            "**2.**  ‖c a‖ = |c| ‖a‖",
            "**3.**  ‖a + b‖ ≤ ‖a‖ + ‖b‖     the **triangle inequality**",
        ], 21),
        ("table", ["a", "b", "‖a + b‖", "‖a‖ + ‖b‖"], [
            ["(3, 0)", "(0, 4)", "‖(3, 4)‖ = 5", "3 + 4 = 7"],
            ["(3, 4)", "(6, 8)", "‖(9, 12)‖ = 15", "5 + 10 = 15"],
        ], [2.6, 2.6, 3.5, 3.4]),
        ("text", "They are equal only when a and b point the same way, or one of them is 0.", 20),
    ], section=secs[2], notes="""
[10:00–11:45] Three properties of the norm. First, a length is never negative, and only the zero vector has length 0.
Second, scaling a vector scales its length. Multiply 3, 4 by negative 2, and the length goes from 5 to 10. The bars around c mean absolute value.
Third, the triangle inequality: the length of a sum is at most the sum of the lengths. Walk 3 east, then 4 north. You've walked 7, but you're only 5 from where you started. Going straight is never longer.
When are the two sides equal? In the second row, both vectors point the same way, so there's no shortcut: 15 and 15. A common mistake is to assume they are always equal.""")

    d.frame("Unit vectors", [
        ("bullets", [
            "A **unit vector** has length 1.",
            "**Normalize**: divide a nonzero vector by its own norm. Same direction, length 1.",
        ], 21),
        ("eq", r"\frac{\mathbf{v}}{\lVert \mathbf{v} \rVert} = \frac{1}{5}" + col(3, 4) + " = " + col("0.6", "0.8"), "v / ‖v‖ = (3, 4) / 5 = (0.6, 0.8)", 28),
        ("text", "Check:   √(0.6² + 0.8²) = √(0.36 + 0.64) = 1  ✓", 20),
        ("text", "A vector of length 10 in the same direction:   10 (0.6, 0.8) = **(6, 8)**", 20),
    ], section=secs[3], notes="""
[11:45–12:45] Sometimes we care only about direction. Then we use a unit vector, a vector of length 1.
To make one, divide the vector by its own norm. This is called normalizing. The vector 3, 4 has norm 5, so we divide both components by 5: 0.6 and 0.8.
Check it: 0.36 plus 0.64 is 1, and the square root of 1 is 1. Same direction, length 1.
Now you can make any length you like. For length 10 in the same direction, multiply the unit vector by 10: 6, 8. The only vector we can't normalize is the zero vector, because its norm is 0.""")

    d.frame("The distance between two vectors", [
        ("cols", [
            ("eq", r"\text{distance} = \lVert \mathbf{b} - \mathbf{a} \rVert", "distance = ‖b − a‖", 28),
            ("block", "example", "a = (1, 2) and b = (4, 6)", [
                "b − a = (3, 4)",
                "‖(3, 4)‖ = **5**",
            ], 21),
            ("block", "example", "(1, 0, 4) and (3, 3, −2)", [
                "‖(2, 3, −6)‖ = √49 = **7**",
            ], 21),
            ("text", "The order does not matter: a − b has the same length.", 19),
        ], [
            ("plot", 4.3, dict(x=(-1, 6), y=(-1, 7), arrows=[(O, (1, 2), MAROON), (O, (4, 6), ORANGE_INK), ((1, 2), (4, 6), GOLD_INK)],
                               labels=[(0.15, 1.4, "a", MAROON), (3.2, 3.7, "b", ORANGE_INK), (1.5, 4.4, "b − a", GOLD_INK)], aspect=0.875)),
        ]),
    ], section=secs[3], notes="""
[12:45–13:45] How far apart are two vectors? Subtract them, then take the norm. b minus a is the arrow from the tip of a to the tip of b, so its length is the distance between them.
For 1, 2 and 4, 6, the difference is 3, 4, and we already know its norm is 5. With three components, it's the same: the difference is 2, 3, negative 6. The squares add to 49, so the distance is 7.
You can subtract in either order. The arrow turns around, but its length stays the same.""")

    d.frame("AI connection: finding the closest match", [
        ("text", "A music app scores songs for energy and mood. You liked the song at **(7, 3)**.", 20),
        ("table", ["Song", "Vector", "Difference", "Distance"], [
            ["A", "(6, 5)", "(−1, 2)", "√5 ≈ **2.24**"],
            ["B", "(2, 8)", "(−5, 5)", "√50 ≈ 7.07"],
        ], [2.2, 3.0, 3.4, 3.5]),
        ("bullets", [
            "Song A is closer, so the app suggests song A.",
            "The scores are made up. Real systems use hundreds of components and the same formula.",
        ], 20),
    ], notes="""
[13:45–14:45] Here's where AI uses this. Many systems describe things as vectors, then look for the closest ones.
Suppose a music app scores every song for energy and for mood. You liked a song at 7, 3. Song A is at 6, 5. The difference is negative 1, 2, and the distance is root 5, about 2.24. Song B is at 2, 8, about 7.07 away.
A is closer, so the app plays song A next. I made up these scores, but the idea is real. Real vectors have hundreds of components, and the distance formula doesn't change.""")

    d.frame("Vectors in Python", [
        ("cols", [
            ("bullets", [
                "`np.array` makes a vector.",
                "`+`, `-` and `2*a` work component by component.",
                "`np.linalg.norm` gives the length.",
                "Counting starts at 0: v₁ is `v[0]`.",
            ], 20),
        ], [
            ("code", "import numpy as np\n\na = np.array([1, 2])\nb = np.array([4, 6])\nprint(a + b)\nprint(3 * a)\nprint(np.linalg.norm(b - a))", "[5 8]\n[3 6]\n5.0"),
        ]),
    ], notes="""
[14:45–15:30] In Python, NumPy does all of this. np dot array makes a vector. Plus, minus and multiplication by a number work component by component. And np dot linalg dot norm gives the length.
Use arrays, not plain lists. With plain lists, plus sticks the two lists together instead of adding them. You'll see that on the lesson page.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: which song should the app suggest?",
        ], 20),
        ("bullets", [
            "A vector is an ordered list of numbers. Add and scale it component by component.",
            "The usual rules of arithmetic hold, and ‖a + b‖ ≤ ‖a‖ + ‖b‖.",
            "Norm: square, add, take the square root. Distance: the norm of the difference.",
            "Divide a vector by its norm to get a unit vector.",
            "Next: **Lesson 4.2**, dot products and angles.",
        ], 20),
    ], notes="""
[15:30–16:15] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and finish the Your turn exercise, where you choose the next song for the app.
To sum up: a vector is an ordered list of numbers, and we add and scale it component by component. The norm is its length. The norm of a difference is a distance.
Next, Lesson 4.2: dot products and angles.""")
    return d


# ------------------------------------------------------------------ Lesson 4.2
def lesson_4_2():
    d = Deck(COURSE, "Dot products and angles", "Week 4 · Lesson 4.2")
    secs = ["The dot product", "The angle between vectors", "What the sign tells you"]

    d.title_slide("Dot Products and Angles", TOPIC, notes="""
[0:00–0:30] Welcome to Lesson 4.2. Last time we added vectors and measured their length. Today we multiply two vectors and get one number, the dot product.
That one number can tell you how similar two vectors are, and AI uses it everywhere.""")

    d.outline(secs, notes="""
[0:30–0:45] Three parts: how to compute a dot product, how it gives the angle between two vectors, and what its sign tells you at a glance.""")

    d.frame("The dot product", [
        ("eq", r"\mathbf{a} \cdot \mathbf{b} = a_1 b_1 + a_2 b_2 + \cdots + a_n b_n = \sum_{i=1}^{n} a_i b_i", "a · b = a₁b₁ + a₂b₂ + … + aₙbₙ", 28),
        ("bullets", ["Multiply matching components, then add. The answer is **one number**, not a vector."], 21),
        ("block", "example", "a = (2, 3, −1) and b = (4, 0, 5)", [
            "a · b = (2)(4) + (3)(0) + (−1)(5) = 8 + 0 − 5 = **3**",
        ], 21),
        ("block", "example", "Four components", [
            "(1, −2, 0, 3) · (4, 1, 7, 2) = 4 − 2 + 0 + 6 = **8**",
        ], 21),
    ], section=secs[0], notes="""
[0:45–2:15] To find the dot product of two vectors, multiply the matching components and add the results. The two vectors must have the same dimension.
You can read the sigma version from last week: the sum, from i equals 1 to n, of a i times b i.
Let's do one. 2 times 4 is 8. 3 times 0 is 0. Negative 1 times 5 is negative 5. Add them: 3.
Another one, with four components: 4, minus 2, plus 0, plus 6. That's 8. The 7 has no effect, because it's multiplied by 0.
Notice that the answer is one number. Two vectors go in, one number comes out.""")

    d.frame("A dot product is a weighted sum", [
        ("text", "Quizzes count 30%, activities 20%, the exam 50%. The scores are 80, 90 and 70.", 21),
        ("eq", r"(0.3,\; 0.2,\; 0.5) \cdot (80,\; 90,\; 70) = 24 + 18 + 35 = 77", "(0.3, 0.2, 0.5) · (80, 90, 70) = 24 + 18 + 35 = 77", 28),
        ("bullets", [
            "One vector holds the **weights**: how much each part matters.",
            "The other vector holds the **values**.",
            "The dot product gives the final grade: **77**.",
        ], 21),
    ], section=secs[0], notes="""
[2:15–3:15] You've been using dot products for years. Suppose quizzes count 30 percent, activities 20 percent, and the exam 50 percent. A student scores 80, 90 and 70.
0.3 times 80 is 24. 0.2 times 90 is 18. 0.5 times 70 is 35. The final grade is 77. That's a dot product.
One vector says how much each part matters. We call those numbers weights. The other holds the values. Remember the word weights. AI models are full of them.""")

    d.frame("Theorem: properties of the dot product", [
        ("table", ["Rule", "In words"], [
            ["a · b = b · a", "the order does not matter"],
            ["a · (b + c) = a · b + a · c", "it distributes over a sum"],
            ["(c a) · b = c (a · b)", "a scalar can move outside"],
            ["a · a = ‖a‖²", "a vector dotted with itself gives its length squared"],
        ], [4.8, 7.3]),
        ("text", "Example:   (3, 4) · (3, 4) = 9 + 16 = 25 = 5²", 21),
    ], section=secs[0], notes="""
[3:15–4:15] A few rules. The order doesn't matter. A dot product distributes over a sum, like ordinary multiplication. And a scalar can move outside.
The last rule connects to the previous lesson. Dot a vector with itself and you get the sum of its squares, which is its length squared. For 3, 4, that's 25, and its length is 5.""")

    d.frame("Example: using the properties", [
        ("text", "You know ‖a‖ = 5, ‖b‖ = 4 and a · b = 4, but not the components. Find ‖a + b‖.", 21),
        ("eq", r"\lVert \mathbf{a} + \mathbf{b} \rVert^2 = (\mathbf{a} + \mathbf{b}) \cdot (\mathbf{a} + \mathbf{b}) = \lVert \mathbf{a} \rVert^2 + 2(\mathbf{a} \cdot \mathbf{b}) + \lVert \mathbf{b} \rVert^2",
         "‖a + b‖² = (a + b) · (a + b) = ‖a‖² + 2(a · b) + ‖b‖²", 26),
        ("eq", r"= 25 + 8 + 16 = 49", "= 25 + 8 + 16 = 49", 26),
        ("text", "So ‖a + b‖ = **7**.", 22),
    ], section=secs[0], notes="""
[4:15–5:15] What are these rules good for? Here's a problem you can't do without them. You know the lengths of a and b, 5 and 4, and their dot product, 4. You don't know any components. How long is a plus b?
Start with the last rule: the length squared is the vector dotted with itself. Then distribute, just like multiplying out a square in algebra. You get a squared length, plus twice the dot product, plus the other squared length.
25 plus 8 plus 16 is 49. So the length is 7.""")

    d.frame("The angle between two vectors", [
        ("cols", [
            ("eq", r"\mathbf{a} \cdot \mathbf{b} = \lVert \mathbf{a} \rVert \, \lVert \mathbf{b} \rVert \cos\theta", "a · b = ‖a‖ ‖b‖ cos θ", 26),
            ("eq", r"\cos\theta = \frac{\mathbf{a} \cdot \mathbf{b}}{\lVert \mathbf{a} \rVert \, \lVert \mathbf{b} \rVert}", "cos θ = a · b / (‖a‖ ‖b‖)", 28),
            ("table", ["Angle θ", "0°", "90°", "180°"], [["cos θ", "1", "0", "−1"]], [2.0, 1.2, 1.2, 1.4]),
        ], [
            ("plot", 3.9, dict(x=(-1, 5), y=(-1, 4.5), arrows=[(O, (4, 2), MAROON), (O, (1.5, 3.5), ORANGE_INK)],
                               arcs=[(26.6, 66.8, 1.1)], tick=0,
                               labels=[(2.6, 0.75, "a", MAROON), (0.45, 2.3, "b", ORANGE_INK), (1.15, 1.2, "θ", INK)], aspect=1.09)),
        ]),
    ], section=secs[1], notes="""
[5:15–6:45] Now the geometry. Put two vectors at the same starting point. The angle between them is theta, somewhere from 0 to 180 degrees.
The dot product equals the length of a, times the length of b, times the cosine of theta. Divide by the two lengths and you get a formula for the cosine. That's the version we use most.
You only need to remember three values. When the vectors point the same way, the angle is 0 and the cosine is 1. At a right angle, the cosine is 0. When they point in opposite directions, it's negative 1. Everything else is in between.""")

    d.frame("Finding an angle", [
        ("block", "example", "The angle between a = (4, 3) and b = (3, 4)", [
            "Dot product:   (4)(3) + (3)(4) = 24",
            "Norms:   ‖a‖ = 5 and ‖b‖ = 5",
            ("eq", r"\cos\theta = \frac{24}{(5)(5)} = 0.96", "cos θ = 24 / 25 = 0.96"),
            "Inverse cosine on a calculator:   **θ ≈ 16.3°**",
        ], 21),
        ("text", "The cosine is close to 1, so the angle is small.", 20),
    ], section=secs[1], notes="""
[6:45–7:45] Let's find the angle between 4, 3 and 3, 4. Three steps.
The dot product: 12 plus 12 is 24. The norms: both are 5. So the cosine is 24 over 25, which is 0.96.
To get the angle, use the inverse cosine on your calculator, in degree mode. It's about 16.3 degrees. The cosine is close to 1, so a small angle is what we expected.""")

    pic = lambda a, b, d0, d1, la, lb: ("plot", 2.3, dict(  # noqa: E731
        x=(-3, 4), y=(-1, 3.2), arrows=[(O, a, MAROON), (O, b, ORANGE_INK)], arcs=[(d0, d1, 0.8)], tick=0,
        labels=[(*la, "a", MAROON), (*lb, "b", ORANGE_INK)], aspect=1.67))
    d.frame("Theorem: the Cauchy–Schwarz inequality", [
        ("eq", r"|\mathbf{a} \cdot \mathbf{b}| \le \lVert \mathbf{a} \rVert \, \lVert \mathbf{b} \rVert", "|a · b| ≤ ‖a‖ ‖b‖", 30),
        ("text", "So cos θ is always between −1 and 1, in any dimension.", 21),
        ("table", ["a", "b", "|a · b|", "‖a‖ ‖b‖"], [
            ["(1, 2, 2)", "(2, −1, 2)", "4", "(3)(3) = 9"],
            ["(1, 2)", "(−3, −6)", "15", "√5 √45 = 15"],
        ], [2.8, 2.8, 2.8, 3.7]),
        ("text", "They are equal only when one vector is a multiple of the other.", 20),
    ], section=secs[1], notes="""
[7:45–9:00] How do we know the cosine formula always gives a number between negative 1 and 1? That's a famous theorem, the Cauchy–Schwarz inequality. The size of the dot product is never more than the product of the two lengths.
Check it with three components. 1, 2, 2 dot 2, negative 1, 2 is 2 minus 2 plus 4, which is 4. Both lengths are 3, so the right side is 9. And 4 is at most 9. The angle here is about 64 degrees.
In the second row, b is negative 3 times a. The dot product is negative 15, its size is 15, and the right side is also 15. They're equal, because the two vectors lie on one line.""")

    d.frame("What the sign tells you", [
        ("table", ["Dot product", "Angle", "The vectors", "Example"], [
            ["positive", "less than 90°", "point in broadly the same direction", "(3, 1) · (1, 2) = 5"],
            ["zero", "exactly 90°", "are **perpendicular** (orthogonal)", "(2, 1) · (−1, 2) = 0"],
            ["negative", "more than 90°", "point in broadly opposite directions", "(3, 1) · (−2, 1) = −5"],
        ], [1.8, 2.3, 4.7, 3.3]),
        ("cols", [
            ("cols", [pic((3, 1), (1, 2), 18.4, 63.4, (2.2, 0.2), (0.2, 1.5))],
                     [pic((2, 1), (-1, 2), 26.6, 116.6, (1.6, 0.25), (-1.1, 1.3))]),
        ], [
            ("cols", [pic((3, 1), (-2, 1), 18.4, 153.4, (2.2, 0.2), (-1.4, 1.3))],
                     [("text", "Norms are never negative, so the sign comes from cos θ.", 18)]),
        ]),
    ], section=secs[2], notes="""
[9:00–10:30] Often you don't need the exact angle. The sign is enough. Norms are never negative, so the sign of the dot product comes from the cosine.
Positive means the angle is less than 90 degrees: the vectors point in broadly the same direction. That's the first picture.
Zero means exactly 90 degrees. We say the vectors are perpendicular, or orthogonal. Check the second one: 2 times negative 1 plus 1 times 2 is 0.
Negative means more than 90 degrees: they point in broadly opposite directions, like the third picture.""")

    d.frame("Making vectors perpendicular", [
        ("block", "example", "For which k is (2, k) perpendicular to (3, −4)?", [
            "The dot product must be 0:",
            ("eq", r"(2)(3) + (k)(-4) = 0", "(2)(3) + (k)(−4) = 0"),
            "6 − 4k = 0, so **k = 1.5**",
        ], 21),
        ("block", "alert", "A big dot product does not mean a small angle", [
            "(4, 3) · (3, 4) = 24   and   (8, 6) · (3, 4) = 48, but the angle is the same.",
            "To compare directions only, use cos θ. It divides the lengths out.",
        ], 20),
    ], section=secs[2], notes="""
[10:30–11:45] We can use this to solve for a missing component. For which k is 2, k perpendicular to 3, negative 4? The dot product must be 0. So 6 minus 4k equals 0, and k is 1.5. That's a linear equation, like the ones in Week 3.
And a warning. A bigger dot product does not mean a smaller angle. If you double the first vector, 24 becomes 48, but the direction hasn't changed, so the angle hasn't changed either.
If you want to compare directions only, use the cosine. It divides the lengths out.""")

    d.frame("The Pythagorean theorem for vectors", [
        ("block", "block", "a and b are perpendicular exactly when", [
            ("eq", r"\lVert \mathbf{a} + \mathbf{b} \rVert^2 = \lVert \mathbf{a} \rVert^2 + \lVert \mathbf{b} \rVert^2", "‖a + b‖² = ‖a‖² + ‖b‖²"),
        ], 20),
        ("bullets", [
            "**Why**: ‖a + b‖² = ‖a‖² + 2(a · b) + ‖b‖². The middle term is 0 exactly when a · b = 0.",
        ], 21),
        ("block", "example", "(2, 1) and (−1, 2)", [
            "a · b = 0 and a + b = (1, 3).   ‖(1, 3)‖² = **10**,   and   5 + 5 = **10**  ✓",
        ], 21),
    ], section=secs[2], notes="""
[11:45–12:40] You know the Pythagorean theorem for right triangles. Here it is for vectors: a and b are perpendicular exactly when the squared length of the sum is the sum of the squared lengths.
And we can prove it in one line. We already multiplied out the length of a plus b. There's a middle term, twice the dot product. If the vectors are perpendicular, that term is 0 and it disappears. If they aren't, it stays.
Check it with 2, 1 and negative 1, 2. The sum is 1, 3, with squared length 10. And 5 plus 5 is 10.""")

    d.frame("AI connection: comparing texts", [
        ("cols", [
            ("text", "Turn each text into a vector by **counting words**.", 20),
            ("table", ["Article", "goal", "team", "vote"], [
                ["P: long sports", "4", "2", "0"], ["Q: short sports", "2", "1", "0"], ["R: election", "0", "1", "3"],
            ], [2.6, 1.05, 1.1, 1.05]),
            ("text", "cos θ between data vectors is called the **cosine similarity**.", 20),
        ], [
            ("eq", r"\cos\theta_{PQ} = \frac{10}{\sqrt{20}\,\sqrt{5}} = 1", "cos θ (P, Q) = 10 / (√20 √5) = 1", 26),
            ("text", "Same direction: same topic, even though P is twice as long.", 19),
            ("eq", r"\cos\theta_{PR} = \frac{2}{\sqrt{20}\,\sqrt{10}} \approx 0.14", "cos θ (P, R) = 2 / (√20 √10) ≈ 0.14", 26),
            ("text", "Nearly perpendicular: little in common.", 19),
        ]),
    ], notes="""
[12:40–14:25] How can a computer tell that two texts are about the same topic? A simple way is to count words, and make each text a vector.
Take three words: goal, team, vote. A long sports report has the counts 4, 2, 0. A short one has 2, 1, 0. An election report has 0, 1, 3.
Compare the two sports reports. The dot product is 8 plus 2, 10. The norms are root 20 and root 5, and their product is also 10. The cosine is 1. They point in exactly the same direction, even though one text is twice as long.
Now the long sports report and the election report. The cosine is about 0.14, nearly perpendicular. They have little in common.
Used this way, the cosine is called cosine similarity. Search engines and recommendation systems use the same idea with much longer vectors.""")

    d.frame("Dot products in Python", [
        ("cols", [
            ("bullets", [
                "`a @ b` is the dot product.",
                "`a * b` only multiplies matching components. It is still a vector.",
                "`np.arccos` answers in radians. `np.degrees` converts.",
            ], 20),
        ], [
            ("code", "import numpy as np\n\na = np.array([4, 3])\nb = np.array([3, 4])\nprint(a * b)\nprint(a @ b)\nn = np.linalg.norm\ncos = (a @ b) / (n(a) * n(b))\nprint(cos)", "[12 12]\n24\n0.96"),
        ]),
    ], notes="""
[14:25–15:10] In NumPy, the at sign is the dot product. Be careful: the star only multiplies the matching components, so you still have a vector. The at sign also adds them, so you get one number.
Then the cosine is one line: the dot product divided by the product of the two norms.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: whose movie taste is closest to yours?",
        ], 20),
        ("bullets", [
            "Dot product: multiply matching components, then add. The answer is one number.",
            "cos θ is the dot product divided by the two norms.",
            "Positive: less than 90°. Zero: perpendicular. Negative: more than 90°.",
            "Cauchy–Schwarz: |a · b| is never more than ‖a‖ ‖b‖.",
            "Next: **Lesson 4.3**, matrices and matrix operations.",
        ], 20),
    ], notes="""
[15:10–15:55] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and find out which friend has the taste in movies closest to yours.
To sum up: multiply the matching components and add. Divide by the two norms to get the cosine of the angle. And the sign alone tells you if the vectors roughly agree, are perpendicular, or point opposite ways.
Next, Lesson 4.3: matrices.""")
    return d


# ------------------------------------------------------------------ Lesson 4.3
def lesson_4_3():
    d = Deck(COURSE, "Matrices and matrix operations", "Week 4 · Lesson 4.3")
    secs = ["Data as a matrix", "Add, subtract, scale", "Theorems", "The transpose"]

    d.title_slide("Matrices and Matrix Operations", TOPIC, notes="""
[0:00–0:30] Welcome to Lesson 4.3. A vector describes one thing. A matrix describes many things at once.
By the end you should be able to store data in a matrix, add, subtract, scale and transpose matrices, and use the rules these operations follow.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: data as a matrix, the basic operations, the theorems about them, and the transpose.""")

    d.frame("Data as a matrix", [
        ("cols", [
            ("eq", "X = " + mat((2, 8), (5, 6), (4, 7)), "X = [2 8; 5 6; 4 7]", 28),
            ("text", "Rows: three students. Columns: hours of study, hours of sleep.", 19),
        ], [
            ("bullets", [
                "Each **row** is one example.",
                "Each **column** is one measurement.",
                "**Size**: rows × columns. X is 3 × 2.",
                "**Entry** xᵢⱼ: row i, column j. Here x₂₁ = 5.",
            ], 21),
        ]),
        ("block", "alert", "Rows first, then columns", ["This order is the same for the size and for the entries."], 20),
    ], section=secs[0], notes="""
[0:45–2:00] A matrix is a rectangle of numbers in rows and columns. A data table becomes a matrix when each row is one example and each column is one measurement.
Here we have three students. The first column is hours of study, the second is hours of sleep. The first student studied 2 hours and slept 8.
The size is rows by columns, always in that order. X is 3 by 2. To name one entry, use two small numbers: the row, then the column. So x 2 1 is the entry in row 2, column 1. That's 5.""")

    d.frame("Matrices with special names", [
        ("cols", [
            ("eq", mat((0, 0, 0), (0, 0, 0)), "[0 0 0; 0 0 0]", 26),
            ("text", "**Zero matrix** 0: every entry is 0.", 19),
            ("eq", mat((5, 0), (0, -2)), "[5 0; 0 −2]", 26),
            ("text", "**Diagonal**: square, with 0 everywhere off the main diagonal.", 19),
        ], [
            ("eq", mat((1, 2), (3, 4)), "[1 2; 3 4]", 26),
            ("text", "**Square**: as many rows as columns.", 19),
            ("eq", "I = " + mat((1, 0), (0, 1)), "I = [1 0; 0 1]", 26),
            ("text", "**Identity** I: diagonal, with 1s on the diagonal.", 19),
        ]),
    ], section=secs[0], notes="""
[2:00–2:50] A few matrices have names. In the zero matrix, every entry is 0. A square matrix has as many rows as columns.
The main diagonal of a square matrix runs from the top left to the bottom right. If everything off that diagonal is 0, we call the matrix diagonal.
And if the diagonal is all 1s, it's the identity matrix, I. You'll see in the next lesson why it works like the number 1.""")

    d.frame("Equal matrices", [
        ("text", "**Equal** means the same size, with all matching entries equal.", 21),
        ("block", "example", "Find x and y", [
            ("eq", mat(("x + 1", 3), (2, "2y")) + " = " + mat((5, 3), (2, 6)), "[x + 1  3; 2  2y] = [5 3; 2 6]"),
            "x + 1 = 5, so **x = 4**",
            "2y = 6, so **y = 3**",
        ], 21),
    ], section=secs[0], notes="""
[2:50–3:30] Two matrices are equal when they have the same size and every pair of matching entries is equal.
So one matrix equation can hold several ordinary equations. Match the top left entries: x plus 1 equals 5, so x is 4. Match the bottom right: 2y equals 6, so y is 3. The other two entries already agree.""")

    d.frame("Adding, subtracting and scaling", [
        ("eq", "A = " + mat((1, 2), (3, 4)) + r" \qquad B = " + mat((0, -1), (5, 2)), "A = [1 2; 3 4]   B = [0 −1; 5 2]", 24),
        ("eq", "A + B = " + mat((1, 1), (8, 6)) + r" \qquad A - B = " + mat((1, 3), (-2, 2)), "A + B = [1 1; 8 6]   A − B = [1 3; −2 2]", 24),
        ("eq", "2A - 3B = " + mat((2, 4), (6, 8)) + " - " + mat((0, -3), (15, 6)) + " = " + mat((2, 7), (-9, 2)), "2A − 3B = [2 4; 6 8] − [0 −3; 15 6] = [2 7; −9 2]", 24),
        ("block", "alert", "Sizes must match", ["Work entry by entry. A 2 × 2 matrix plus a 2 × 3 matrix is **not defined**."], 20),
    ], section=secs[1], notes="""
[3:30–4:50] Adding, subtracting and scaling work entry by entry, just as they do for vectors.
A plus B: 1 plus 0 is 1. 2 plus negative 1 is 1. 3 plus 5 is 8. 4 plus 2 is 6. A minus B: 1, 3, negative 2, 2. Careful with 2 minus negative 1. That's 3.
To combine operations, scale first. Two A is 2, 4, 6, 8. Three B is 0, negative 3, 15, 6. Subtract, and you get 2, 7, negative 9, 2.
The two matrices must have the same size. Otherwise some entries have no partner, and the sum is not defined.""")

    d.frame("Example: sales of two branches", [
        ("text", "Rows: two branches. Columns: notebooks, pens, folders. P is Week 1, Q is Week 2.", 20),
        ("eq", "P = " + mat((10, 4, 6), (8, 7, 5)) + r" \qquad Q = " + mat((12, 6, 2), (10, 5, 9)), "P = [10 4 6; 8 7 5]   Q = [12 6 2; 10 5 9]", 24),
        ("eq", r"P + Q = " + mat((22, 10, 8), (18, 12, 14)) + r" \qquad Q - P = " + mat((2, 2, -4), (2, -2, 4)), "P + Q = [22 10 8; 18 12 14]   Q − P = [2 2 −4; 2 −2 4]", 24),
        ("eq", r"\frac{1}{2}(P + Q) = " + mat((11, 5, 4), (9, 6, 7)), "½(P + Q) = [11 5 4; 9 6 7]", 24),
    ], section=secs[1], notes="""
[4:50–5:55] Here's the same idea with data. Each row is a branch of a shop. Each column is a product: notebooks, pens and folders. P is week 1 and Q is week 2.
P plus Q is the total for both weeks. Q minus P is the change. Look at the last column: the first branch sold 4 fewer folders, and the second branch sold 4 more.
Half of the total is the weekly average. Three questions about the data, three short matrix expressions.""")

    d.frame("Theorem: adding and scaling matrices", [
        ("table", ["Property (A, B, C of the same size)", "Name"], [
            ["A + B = B + A", "commutative"],
            ["(A + B) + C = A + (B + C)", "associative"],
            ["A + 0 = A   and   A + (−A) = 0", "zero and opposite"],
            ["c(A + B) = cA + cB", "distributive over matrices"],
            ["(c + d)A = cA + dA", "distributive over scalars"],
            ["c(dA) = (cd)A", "scalars combine"],
        ], [6.4, 5.7]),
        ("block", "block", "Why the first one is true", [
            "The entry in row i, column j of A + B is aᵢⱼ + bᵢⱼ = bᵢⱼ + aᵢⱼ, an ordinary sum of numbers.",
        ], 20),
    ], section=secs[2], notes="""
[5:55–7:05] These are the same rules you saw for vectors. You can add in any order and group in any way. The zero matrix changes nothing. Scalars distribute, and two scalars combine into one.
The proof is short. Look at one entry, in row i and column j. In A plus B it's a i j plus b i j. Those are ordinary numbers, so you can swap them, and you get the same entry of B plus A. Since that works for every entry, the matrices are equal. The other rules are proved the same way.""")

    d.frame("Example: solving for a matrix", [
        ("eq", "2X + " + mat((1, 2), (3, 4)) + " = " + mat((5, 0), (1, 10)), "2X + [1 2; 3 4] = [5 0; 1 10]", 26),
        ("text", "Subtract the first matrix from both sides:", 20),
        ("eq", "2X = " + mat((4, -2), (-2, 6)), "2X = [4 −2; −2 6]", 26),
        ("text", "Multiply both sides by ½:", 20),
        ("eq", "X = " + mat((2, -1), (-1, 3)), "X = [2 −1; −1 3]", 26),
    ], section=secs[2], notes="""
[7:05–7:55] Because the rules match ordinary arithmetic, you can solve for an unknown matrix.
Two X plus this matrix equals that one. Subtract from both sides: 5 minus 1 is 4, 0 minus 2 is negative 2, 1 minus 3 is negative 2, 10 minus 4 is 6. Then take half of every entry. X is 2, negative 1, negative 1, 3.
To check, double it and add the first matrix again.""")

    d.frame("The transpose", [
        ("eq", "X = " + mat((2, 8), (5, 6), (4, 7)) + r" \qquad X^T = " + mat((2, 5, 4), (8, 6, 7)), "X = [2 8; 5 6; 4 7]   Xᵀ = [2 5 4; 8 6 7]", 26),
        ("bullets", ["Rows become columns, so m × n becomes n × m."], 21),
        ("block", "block", "Theorem: properties of the transpose", [
            "**1.**  (Aᵀ)ᵀ = A",
            "**2.**  (A + B)ᵀ = Aᵀ + Bᵀ",
            "**3.**  (cA)ᵀ = c Aᵀ",
        ], 21),
    ], section=secs[3], notes="""
[7:55–9:00] One new operation: the transpose, written with a small T. It turns rows into columns. The first row of X is 2, 8. In the transpose, that's the first column. A 3 by 2 matrix becomes 2 by 3.
In X each row is a student. In X transpose, each column is a student. The data is the same.
Three properties. Transpose twice and you're back where you started. The transpose of a sum is the sum of the transposes. And a scalar can move outside.""")

    d.frame("Symmetric matrices", [
        ("text", "A matrix is **symmetric** when Aᵀ = A. It mirrors itself across the main diagonal.", 21),
        ("block", "block", "Theorem: for every square matrix A, the matrix A + Aᵀ is symmetric", [
            "**Proof:**   (A + Aᵀ)ᵀ = Aᵀ + (Aᵀ)ᵀ = Aᵀ + A = A + Aᵀ",
        ], 21),
        ("eq", mat((1, 2), (3, 4)) + " + " + mat((1, 3), (2, 4)) + " = " + mat((2, 5), (5, 8)), "[1 2; 3 4] + [1 3; 2 4] = [2 5; 5 8]", 26),
    ], section=secs[3], notes="""
[9:00–10:10] A matrix is symmetric when it equals its own transpose. If you flip it across the main diagonal, nothing changes.
Here's a theorem we can prove with the rules we just learned. Take any square matrix and add its transpose. The result is always symmetric.
The proof is one line. Take the transpose of A plus A transpose. By property 2, transpose each part. By property 1, A transposed twice is A. Then swap the order. We're back at A plus A transpose, so it equals its own transpose.
In the example, the two 5s mirror each other.""")

    d.frame("AI connection: images are matrices", [
        ("text", "A gray image is a matrix of brightness values, from 0 (black) to 255 (white).", 21),
        ("eq", "P = " + mat((0, 100, 200), (50, 150, 250)) + r" \qquad \frac{1}{2}P = " + mat((0, 50, 100), (25, 75, 125)), "P = [0 100 200; 50 150 250]   ½P = [0 50 100; 25 75 125]", 26),
        ("bullets", [
            "½P is a **darker** image.",
            "½P + ½Q **blends** two images of the same size.",
            "Pᵀ **flips** the image across its main diagonal.",
        ], 21),
    ], notes="""
[10:10–11:20] Where does AI use this? A computer can store a gray image as a matrix. Each entry is the brightness of one small square, from 0 for black to 255 for white. AI systems that work with images start from numbers like these.
Now the operations change the picture. Multiply by one half and the image gets darker. Take half of one image plus half of another, and you've blended them. Transpose it, and the image flips across its main diagonal.
You'll do this with a small image in the Python tutorial.""")

    d.frame("Matrix operations in Python", [
        ("cols", [
            ("bullets", [
                "One list for each row.",
                "`.shape` gives the size, `.T` the transpose.",
                "Counting starts at 0: x₂₁ is `X[1, 0]`.",
                "`np.eye(2)` is the identity matrix.",
            ], 20),
        ], [
            ("code", "import numpy as np\n\nA = np.array([[1, 2], [3, 4]])\nB = np.array([[0, -1], [5, 2]])\nprint(A.shape)\nprint(2*A - 3*B)\nprint(A + A.T)", "(2, 2)\n[[ 2  7]\n [-9  2]]\n[[2 5]\n [5 8]]"),
        ]),
    ], notes="""
[11:20–12:10] In NumPy, write a matrix as a list of rows. Plus, minus and multiplication by a number work entry by entry. Dot shape gives the size and dot T gives the transpose.
Here are two answers from this lesson: 2A minus 3B, and A plus its transpose, which is symmetric, just as the theorem says.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: total and compare the sales of two branches.",
        ], 20),
        ("bullets", [
            "A matrix has rows and columns. Its size is rows × columns.",
            "Add, subtract and scale entry by entry. The usual rules hold.",
            "The transpose turns rows into columns, and (A + B)ᵀ = Aᵀ + Bᵀ.",
            "Next: **Lesson 4.4**, matrix multiplication.",
        ], 20),
    ], notes="""
[12:10–12:55] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and compare the sales of two branches in the Your turn exercise.
To sum up: a matrix stores data in rows and columns. Add, subtract and scale it entry by entry, and the usual rules hold. The transpose turns rows into columns.
Next, Lesson 4.4: matrix multiplication, where the usual rules don't always hold.""")
    return d


# ------------------------------------------------------------------ Lesson 4.4
def lesson_4_4():
    d = Deck(COURSE, "Matrix multiplication", "Week 4 · Lesson 4.4")
    secs = ["Matrix times vector", "What a matrix does", "Matrix times matrix", "Theorems"]

    d.title_slide("Matrix Multiplication", TOPIC, notes="""
[0:00–0:30] Welcome to Lesson 4.4, the last lesson this week. You can add matrices and scale them. Now we multiply them.
By the end you should be able to multiply matrices, explain what a matrix does to a vector, and say which rules of arithmetic still hold.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: multiplying a matrix by a vector, what that does to the vector, multiplying two matrices, and the theorems.""")

    d.frame("A matrix times a vector", [
        ("text", "Take the **dot product of each row with the vector**.", 22),
        ("eq", mat((2, 1), (0, 3)) + col(4, -1) + " = " + col("(2)(4) + (1)(-1)", "(0)(4) + (3)(-1)") + " = " + col(7, -3),
         "[2 1; 0 3] (4, −1) = (7, −3)", 28),
        ("bullets", ["Sizes: an m × n matrix times a vector with n components gives m components."], 20),
        ("text", "The same answer, as a **mix of the columns**:", 20),
        ("eq", "4" + col(2, 0) + " + (-1)" + col(1, 3) + " = " + col(7, -3), "4 (2, 0) + (−1)(1, 3) = (7, −3)", 26),
    ], section=secs[0], notes="""
[0:45–2:30] Now the key operation. To multiply a matrix by a vector, take the dot product of each row with the vector.
First row: 2, 1 dot 4, negative 1. That's 8 minus 1, 7. Second row: 0, 3 dot 4, negative 1. That's 0 minus 3, negative 3. The answer is the vector 7, negative 3.
Each row must be as long as the vector, or the dot product doesn't exist. And there's one answer for each row.
There's a second way to see it. The components of the vector tell you how much of each column to take. 4 of the first column, minus 1 of the second. You get the same answer: 7, negative 3.""")

    def act(A, title):
        w = (A[0][0] * 2 + A[0][1], A[1][0] * 2 + A[1][1])
        return [
            ("eq", mat(*A), "[{} {}; {} {}]".format(*A[0], *A[1]).replace("-", "\u2212"), 22),
            ("plot", 2.35, dict(x=(-2.5, 5), y=(-2, 3), arrows=[(O, w, ORANGE_INK), (O, (2, 1), MAROON)], tick=0,
                                labels=[(0.9, 1.0, "v", MAROON), (w[0] + (0.5 if w[0] > 0 else -0.65), w[1] + (0.45 if w[1] > 0 else -0.45), "Av", ORANGE_INK)], aspect=1.5)),
            ("text", title, 18),
        ]
    d.frame("What a matrix does to a vector", [
        ("text", "A matrix is a machine: v goes in, Av comes out. Here **v = (2, 1)**.", 20),
        ("cols", [("cols", act(((2, 0), (0, 2)), "**Scales** by 2"), act(((1, 0), (0, -1)), "**Reflects** across the x-axis"))],
                 [("cols", act(((0, -1), (1, 0)), "**Rotates** a quarter turn"), act(((1, 0), (0, 1)), "**Changes nothing**: the identity I"))]),
    ], section=secs[1], notes="""
[2:30–4:15] So what does a matrix do to a vector? Think of the function machine from Week 3. A vector goes in, and a new vector comes out. It may have a new length, a new direction, or both.
Here are four matrices, each acting on the vector 2, 1. The first one, with 2s on the diagonal, makes every vector twice as long.
The second one changes the sign of the second component. That's a mirror image across the x-axis.
The third one sends 2, 1 to negative 1, 2. That's a quarter turn, counterclockwise. You can check with the dot product: 2 times negative 1 plus 1 times 2 is 0, so the two arrows are perpendicular.
The last one changes nothing. It's called the identity matrix, I, and it works like the number 1. In that picture, v and A v are the same arrow.""")

    d.frame("Read the columns", [
        ("cols", [
            ("eq", "A = " + mat((2, 1), (0, 2)), "A = [2 1; 0 2]", 28),
            ("bullets", [
                "First column (2, 0): where **(1, 0)** lands.",
                "Second column (1, 2): where **(0, 1)** lands.",
                "A(u + v) = Au + Av and A(cv) = c(Av), so those two tell you what A does to the whole plane: the square becomes a slanted shape.",
            ], 20),
        ], [
            ("plot", 3.9, dict(x=(-1, 4), y=(-1, 3), polys=[([(0, 0), (2, 0), (3, 2), (1, 2)], PEACH), ([(0, 0), (1, 0), (1, 1), (0, 1)], ROSE)],
                               arrows=[(O, (2, 0), ORANGE_INK), (O, (1, 2), ORANGE_INK), (O, (1, 0), MAROON), (O, (0, 1), MAROON)], tick=0,
                               labels=[(2.2, -0.3, "(2, 0)", ORANGE_INK), (0.8, 2.3, "(1, 2)", ORANGE_INK)], aspect=1.25)),
        ]),
    ], section=secs[1], notes="""
[4:15–5:15] Here's a shortcut for reading a matrix. Look at its columns. The first column is where the vector 1, 0 lands. The second column is where 0, 1 lands.
For this matrix, 1, 0 goes to 2, 0, and 0, 1 goes to 1, 2. The small square between them becomes the slanted shape.
Once you know where those two vectors go, you know what the matrix does to every vector, because every vector is a mix of the two, and a matrix respects sums and scalars. A of u plus v is A u plus A v. A of c v is c times A v.""")

    d.frame("A matrix times a matrix", [
        ("text", "Entry (i, j) of AB is **row i of A** dotted with **column j of B**.", 22),
        ("eq", mat((1, 2), (3, 4)) + mat((2, 0), (1, 5)) + " = " + mat(("2 + 2", "0 + 10"), ("6 + 4", "0 + 20")) + " = " + mat((4, 10), (10, 20)),
         "[1 2; 3 4] [2 0; 1 5] = [4 10; 10 20]", 28),
        ("block", "block", "The size rule", [
            ("eq", r"(m \times n)(n \times p) = m \times p", "(m × n)(n × p) = m × p"),
            "**Inner** numbers must match. **Outer** numbers give the size.   (2 × 3)(3 × 4) = 2 × 4",
        ], 20),
    ], section=secs[2], notes="""
[5:15–7:00] To multiply two matrices, multiply the first one by each column of the second. The entry in row i, column j is row i of A dotted with column j of B.
Follow along. Row 1, column 1: 1 times 2 plus 2 times 1 is 4. Row 1, column 2: 1 times 0 plus 2 times 5 is 10. Row 2, column 1: 3 times 2 plus 4 times 1 is 10. Row 2, column 2: 0 plus 4 times 5 is 20.
Before you start, check the sizes. Write them side by side. The two inner numbers must match, or there is no product. The two outer numbers are the size of the answer. So 2 by 3 times 3 by 4 gives 2 by 4.""")

    d.frame("More examples", [
        ("text", "Different sizes:   (2 × 3)(3 × 2) = 2 × 2", 21),
        ("eq", mat((1, 0, 2), (-1, 3, 1)) + mat((3, 1), (2, 1), (1, 0)) + " = " + mat(("3 + 0 + 2", "1 + 0 + 0"), ("-3 + 6 + 1", "-1 + 3 + 0")) + " = " + mat((5, 1), (4, 2)),
         "[1 0 2; −1 3 1] [3 1; 2 1; 1 0] = [5 1; 4 2]", 26),
        ("text", "A power means repeated multiplication, not the square of each entry:", 21),
        ("eq", mat((1, 1), (0, 1)) + "^2 = " + mat((1, 1), (0, 1)) + mat((1, 1), (0, 1)) + " = " + mat((1, 2), (0, 1)),
         "[1 1; 0 1]² = [1 1; 0 1] [1 1; 0 1] = [1 2; 0 1]", 26),
    ], section=secs[2], notes="""
[7:00–8:15] Two more examples. The first matrix is 2 by 3 and the second is 3 by 2. The inner numbers match, and the answer is 2 by 2.
Row 1 with column 1: 3 plus 0 plus 2 is 5. Row 1 with column 2: 1 plus 0 plus 0 is 1. Row 2 with column 1: negative 3 plus 6 plus 1 is 4. Row 2 with column 2: negative 1 plus 3 plus 0 is 2.
Below, a power. A squared means A times A. It does not mean squaring each entry. If you squared the entries here, the top right would be 1. The correct answer is 2.""")

    d.frame("Order matters", [
        ("cols", [
            ("eq", "AB = " + mat((4, 10), (10, 20)), "AB = [4 10; 10 20]", 28),
        ], [
            ("eq", "BA = " + mat((2, 4), (16, 22)), "BA = [2 4; 16 22]", 28),
        ]),
        ("block", "alert", "In general, AB ≠ BA", [
            "ABv means: do **B first**, then **A**. The other order can end somewhere else.",
            "Sometimes only one of the two products exists: (2 × 3)(3 × 4) is fine, but (3 × 4)(2 × 3) is not defined.",
        ], 20),
    ], section=secs[2], notes="""
[8:15–9:15] With numbers, 3 times 5 equals 5 times 3. With matrices, the order matters. Take the same two matrices, swap them, and you get a completely different answer.
It makes sense if you think of matrices as actions. A B v means: first do B to the vector, then do A. Putting on your socks and then your shoes isn't the same as shoes and then socks.
Sometimes the swapped product doesn't even exist, because the inner numbers don't match.""")

    d.frame("Theorem: properties of products", [
        ("table", ["Property (when the sizes fit)", "Name"], [
            ["(AB)C = A(BC)", "associative"],
            ["A(B + C) = AB + AC", "distributive, from the left"],
            ["(A + B)C = AC + BC", "distributive, from the right"],
            ["c(AB) = (cA)B = A(cB)", "a scalar can move"],
            ["IA = A   and   AI = A", "the identity changes nothing"],
        ], [6.4, 5.7]),
        ("block", "alert", "Two rules that fail", [
            "AB = BA is not true in general, and AB = 0 does not mean that A or B is 0.",
        ], 20),
    ], section=secs[3], notes="""
[9:15–10:25] The order matters, but most other rules survive. You can group a product any way you like. That's the associative property. Multiplication distributes over addition, but keep the sides straight: A stays on the left, or C stays on the right. A scalar can move anywhere. And the identity matrix changes nothing, on either side.
Two rules you know from numbers fail. A B is not B A in general. And if A B is the zero matrix, you can't conclude that A or B is zero. There's an example on the lesson page.""")

    d.frame("Example: the associative property", [
        ("eq", "A = " + mat((1, 2), (0, 1)) + r" \qquad B = " + mat((3, 0), (1, 2)) + r" \qquad \mathbf{v} = " + col(1, 1), "A = [1 2; 0 1]   B = [3 0; 1 2]   v = (1, 1)", 24),
        ("cols", [
            ("block", "example", "(AB)v", [
                ("eq", "AB = " + mat((5, 4), (1, 2)), "AB = [5 4; 1 2]"),
                "(AB)v = **(9, 3)**",
            ], 20),
        ], [
            ("block", "example", "A(Bv)", [
                ("eq", r"B\mathbf{v} = " + col(3, 3), "Bv = (3, 3)"),
                "A(Bv) = **(9, 3)**",
            ], 20),
        ]),
        ("text", "Same answer, and the right side needs less work.", 20),
    ], section=secs[3], notes="""
[10:25–11:25] Let's check the associative property on an example. A vector is a matrix with one column, so the rule covers it too.
On the left, multiply A and B first. You get 5, 4, 1, 2. Then multiply by v: 9 and 3.
On the right, multiply B by v first. That's 3, 3. Then multiply by A: 3 plus 6 is 9, and 3. The same answer.
The right side needed fewer multiplications. With the huge matrices inside AI systems, choosing a good grouping can save a lot of work.""")

    d.frame("Theorem: the transpose of a product", [
        ("eq", r"(AB)^T = B^T A^T", "(AB)ᵀ = BᵀAᵀ", 32),
        ("text", "The order **reverses**. With the same A and B:", 21),
        ("eq", "(AB)^T = " + mat((5, 1), (4, 2)) + r" \qquad B^T A^T = " + mat((3, 1), (0, 2)) + mat((1, 0), (2, 1)) + " = " + mat((5, 1), (4, 2)),
         "(AB)ᵀ = [5 1; 4 2]   BᵀAᵀ = [3 1; 0 2] [1 0; 2 1] = [5 1; 4 2]", 26),
        ("bullets", ["The sizes agree: if A is 2 × 3 and B is 3 × 4, then BᵀAᵀ is (4 × 3)(3 × 2) = 4 × 2."], 20),
    ], section=secs[3], notes="""
[11:25–12:20] One more theorem, about the transpose. The transpose of a product is the product of the transposes, in the reverse order.
Check it with the same matrices. A B was 5, 4, 1, 2, so its transpose is 5, 1, 4, 2. Now B transpose times A transpose. You get the same matrix.
The sizes help you remember it. If A is 2 by 3 and B is 3 by 4, then A transpose times B transpose doesn't even fit. In the reverse order, it does.""")

    d.frame("AI connection: scoring many at once", [
        ("text", "Made-up weights: 6 points per hour of study, 4 per hour of sleep.", 20),
        ("eq", r"X\mathbf{w} = " + mat((2, 8), (5, 6), (4, 7)) + col(6, 4) + " = " + col("12 + 32", "30 + 24", "24 + 28") + " = " + col(44, 54, 52),
         "Xw = [2 8; 5 6; 4 7] (6, 4) = (44, 54, 52)", 28),
        ("bullets", [
            "One dot product scores one student. **One matrix product scores them all.**",
            "Several kinds of score? Give each its own column of weights: **XW**.",
            "Much of the work inside today's AI models is this kind of product, with far larger matrices.",
        ], 20),
    ], notes="""
[12:20–13:35] In Lesson 4.2, a dot product with a vector of weights gave one score. Now put many examples in the rows of a matrix. One multiplication gives every score.
Here are the three students from Lesson 4.3. Suppose each hour of study is worth 6 points and each hour of sleep is worth 4. I made up those weights. The first student gets 12 plus 32, 44. Then 54, and 52.
If you want several kinds of score, give each one its own column of weights, and multiply by a matrix instead of a vector.
Much of the work inside today's AI models is exactly this kind of product, with far larger matrices.""")

    d.frame("Matrices in Python", [
        ("cols", [
            ("bullets", [
                "One list for each row.",
                "`A @ B` is the matrix product.",
                "`A * B` multiplies matching entries. That is a **different** operation.",
                "`.shape` gives the size, `.T` the transpose.",
            ], 20),
        ], [
            ("code", "import numpy as np\n\nA = np.array([[1, 2], [3, 4]])\nB = np.array([[2, 0], [1, 5]])\nprint(A.shape)\nprint(A @ B)\nprint(B @ A)", "(2, 2)\n[[ 4 10]\n [10 20]]\n[[ 2  4]\n [16 22]]"),
        ]),
    ], notes="""
[13:35–14:20] In NumPy, write a matrix as a list of rows. The at sign multiplies matrices, just as it did for dot products. The star does not. It multiplies matching entries, and that's a common source of wrong answers.
Here you can see that A times B and B times A are different. And shape tells you the size, which is the first thing to check when something goes wrong.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: score three messages with one matrix product.",
        ], 20),
        ("bullets", [
            "Multiply rows with columns. The inner sizes must match.",
            "A matrix can scale, reflect or rotate a vector. Its columns show where (1, 0) and (0, 1) land.",
            "Products can be regrouped and distributed, but in general AB ≠ BA. And (AB)ᵀ = BᵀAᵀ.",
            "Then take the **Week 4 practice quiz**. Next week: systems of equations, inverses and eigenvectors.",
        ], 20),
    ], notes="""
[14:20–15:05] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and score three messages with a single matrix product.
To sum up: multiply rows with columns, and check that the inner sizes match. A matrix acts on a vector: it can scale it, reflect it, or rotate it. The order of multiplication matters, but you can regroup and distribute.
Then take the Week 4 practice quiz. Next week we finish linear algebra with systems of equations, inverses, and eigenvectors. See you there.""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for build, name in [(lesson_4_1, "week04-lesson4-1-vectors-and-norms.pptx"),
                        (lesson_4_2, "week04-lesson4-2-dot-products-and-angles.pptx"),
                        (lesson_4_3, "week04-lesson4-3-matrices-and-matrix-operations.pptx"),
                        (lesson_4_4, "week04-lesson4-4-matrix-multiplication.pptx")]:
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
