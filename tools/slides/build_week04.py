"""Build the three Week 4 lesson decks (Topic 3, part 1: vectors and matrices).

    python tools/slides/build_week04.py

Writes weeks/week-04/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 11-13 minutes.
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
[5:30–7:15] How long is a vector? Look at 3, 4. It's the longest side of a right triangle with legs 3 and 4. By the Pythagorean theorem, its length is the square root of 9 plus 16. That's root 25, which is 5.
The length of a vector is called its norm, and we write it with double bars. The same formula works in every dimension: square every component, add the squares, take the square root. In sigma notation from last week, it's the square root of the sum of v i squared.
Try three components: 2, negative 1, 2. The squares are 4, 1 and 4. They add to 9, so the norm is 3. Notice that the minus sign disappears when you square.""")

    d.frame("Two facts about norms", [
        ("block", "block", "Scaling a vector scales its length", [
            ("eq", r"\lVert c\,\mathbf{v} \rVert = |c| \, \lVert \mathbf{v} \rVert", "‖c v‖ = |c| ‖v‖"),
            "‖−2 (3, 4)‖ = 2 · 5 = 10. A length is never negative.",
        ], 20),
        ("block", "alert", "Norms do not simply add", [
            "For a = (3, 0) and b = (0, 4):   ‖a‖ + ‖b‖ = 3 + 4 = **7**,   but   ‖a + b‖ = ‖(3, 4)‖ = **5**.",
        ], 20),
    ], section=secs[2], notes="""
[7:15–8:15] Two facts to remember. First, scaling a vector scales its length. Multiply by negative 2, and the length doubles. The bars around c mean absolute value, because a length is never negative.
Second, a common mistake: the norm of a sum is usually not the sum of the norms. Walk 3 east and then 4 north, and you've walked 7. But you are only 5 away from where you started.""")

    d.frame("Unit vectors", [
        ("bullets", [
            "A **unit vector** has length 1.",
            "**Normalize**: divide a nonzero vector by its own norm. Same direction, length 1.",
        ], 21),
        ("eq", r"\frac{\mathbf{v}}{\lVert \mathbf{v} \rVert} = \frac{1}{5}" + col(3, 4) + " = " + col("0.6", "0.8"), "v / ‖v‖ = (3, 4) / 5 = (0.6, 0.8)", 28),
        ("text", "Check:   √(0.6² + 0.8²) = √(0.36 + 0.64) = 1  ✓", 20),
    ], section=secs[3], notes="""
[8:15–9:15] Sometimes we care only about direction. Then we use a unit vector, a vector of length 1.
To make one, divide the vector by its own norm. This is called normalizing. The vector 3, 4 has norm 5, so we divide both components by 5: 0.6 and 0.8.
Check it: 0.36 plus 0.64 is 1, and the square root of 1 is 1. Same direction, length 1. The only vector we can't normalize is the zero vector, because its norm is 0.""")

    d.frame("The distance between two vectors", [
        ("cols", [
            ("eq", r"\text{distance} = \lVert \mathbf{b} - \mathbf{a} \rVert", "distance = ‖b − a‖", 28),
            ("block", "example", "a = (1, 2) and b = (4, 6)", [
                "b − a = (3, 4)",
                "‖(3, 4)‖ = **5**",
            ], 21),
            ("text", "The order does not matter: a − b has the same length.", 19),
        ], [
            ("plot", 4.3, dict(x=(-1, 6), y=(-1, 7), arrows=[(O, (1, 2), MAROON), (O, (4, 6), ORANGE_INK), ((1, 2), (4, 6), GOLD_INK)],
                               labels=[(0.15, 1.4, "a", MAROON), (3.2, 3.7, "b", ORANGE_INK), (1.5, 4.4, "b − a", GOLD_INK)], aspect=0.875)),
        ]),
    ], section=secs[3], notes="""
[9:15–10:15] How far apart are two vectors? Subtract them, then take the norm. b minus a is the arrow from the tip of a to the tip of b, so its length is the distance between them.
For 1, 2 and 4, 6, the difference is 3, 4, and we already know its norm is 5.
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
[10:15–11:15] Here's where AI uses this. Many systems describe things as vectors, then look for the closest ones.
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
[11:15–12:00] In Python, NumPy does all of this. np dot array makes a vector. Plus, minus and multiplication by a number work component by component. And np dot linalg dot norm gives the length.
Use arrays, not plain lists. With plain lists, plus sticks the two lists together instead of adding them. You'll see that on the lesson page.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: which song should the app suggest?",
        ], 20),
        ("bullets", [
            "A vector is an ordered list of numbers. Add and scale it component by component.",
            "Norm: square, add, take the square root. Distance: the norm of the difference.",
            "Divide a vector by its norm to get a unit vector.",
            "Next: **Lesson 4.2**, dot products and angles.",
        ], 20),
    ], notes="""
[12:00–12:45] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and finish the Your turn exercise, where you choose the next song for the app.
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
    ], section=secs[0], notes="""
[0:45–2:15] To find the dot product of two vectors, multiply the matching components and add the results. The two vectors must have the same dimension.
You can read the sigma version from last week: the sum, from i equals 1 to n, of a i times b i.
Let's do one. 2 times 4 is 8. 3 times 0 is 0. Negative 1 times 5 is negative 5. Add them: 3.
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

    d.frame("Rules for dot products", [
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
[4:15–5:45] Now the geometry. Put two vectors at the same starting point. The angle between them is theta, somewhere from 0 to 180 degrees.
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
[5:45–6:45] Let's find the angle between 4, 3 and 3, 4. Three steps.
The dot product: 12 plus 12 is 24. The norms: both are 5. So the cosine is 24 over 25, which is 0.96.
To get the angle, use the inverse cosine on your calculator, in degree mode. It's about 16.3 degrees. The cosine is close to 1, so a small angle is what we expected.""")

    pic = lambda a, b, d0, d1, la, lb: ("plot", 2.3, dict(  # noqa: E731
        x=(-3, 4), y=(-1, 3.2), arrows=[(O, a, MAROON), (O, b, ORANGE_INK)], arcs=[(d0, d1, 0.8)], tick=0,
        labels=[(*la, "a", MAROON), (*lb, "b", ORANGE_INK)], aspect=1.67))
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
[6:45–8:15] Often you don't need the exact angle. The sign is enough. Norms are never negative, so the sign of the dot product comes from the cosine.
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
[8:15–9:30] We can use this to solve for a missing component. For which k is 2, k perpendicular to 3, negative 4? The dot product must be 0. So 6 minus 4k equals 0, and k is 1.5. That's a linear equation, like the ones in Week 3.
And a warning. A bigger dot product does not mean a smaller angle. If you double the first vector, 24 becomes 48, but the direction hasn't changed, so the angle hasn't changed either.
If you want to compare directions only, use the cosine. It divides the lengths out.""")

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
[9:30–11:15] How can a computer tell that two texts are about the same topic? A simple way is to count words, and make each text a vector.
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
[11:15–12:00] In NumPy, the at sign is the dot product. Be careful: the star only multiplies the matching components, so you still have a vector. The at sign also adds them, so you get one number.
Then the cosine is one line: the dot product divided by the product of the two norms.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: whose movie taste is closest to yours?",
        ], 20),
        ("bullets", [
            "Dot product: multiply matching components, then add. The answer is one number.",
            "cos θ is the dot product divided by the two norms.",
            "Positive: less than 90°. Zero: perpendicular. Negative: more than 90°.",
            "Next: **Lesson 4.3**, matrices and matrix multiplication.",
        ], 20),
    ], notes="""
[12:00–12:45] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and find out which friend has the taste in movies closest to yours.
To sum up: multiply the matching components and add. Divide by the two norms to get the cosine of the angle. And the sign alone tells you if the vectors roughly agree, are perpendicular, or point opposite ways.
Next, Lesson 4.3: matrices.""")
    return d


# ------------------------------------------------------------------ Lesson 4.3
def lesson_4_3():
    d = Deck(COURSE, "Matrices and matrix multiplication", "Week 4 · Lesson 4.3")
    secs = ["Data as a matrix", "Matrix times vector", "What a matrix does", "Matrix times matrix"]

    d.title_slide("Matrices and Matrix Multiplication", TOPIC, notes="""
[0:00–0:30] Welcome to Lesson 4.3, the last lesson this week. A vector describes one thing. A matrix describes many things at once.
By the end you should be able to multiply matrices, and explain what a matrix does to a vector.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: data as a matrix, multiplying a matrix by a vector, what that does to the vector, and multiplying two matrices.""")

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

    d.frame("Basic operations", [
        ("eq", mat((1, 2), (3, 4)) + " + " + mat((0, -1), (5, 2)) + " = " + mat((1, 1), (8, 6)) + r" \qquad 2" + mat((1, 2), (3, 4)) + " = " + mat((2, 4), (6, 8)),
         "[1 2; 3 4] + [0 −1; 5 2] = [1 1; 8 6]    2 [1 2; 3 4] = [2 4; 6 8]", 26),
        ("bullets", ["Add and scale **entry by entry**, as with vectors. To add, the sizes must be the same."], 20),
        ("eq", "X = " + mat((2, 8), (5, 6), (4, 7)) + r" \qquad X^T = " + mat((2, 5, 4), (8, 6, 7)), "Xᵀ = [2 5 4; 8 6 7]", 26),
        ("bullets", ["The **transpose** Xᵀ turns rows into columns: 3 × 2 becomes 2 × 3."], 20),
    ], section=secs[0], notes="""
[2:00–3:15] Adding matrices and multiplying by a scalar work entry by entry, just like vectors. 1 plus 0 is 1. 2 plus negative 1 is 1. 3 plus 5 is 8. 4 plus 2 is 6. To add two matrices, they must have the same size.
One new operation: the transpose, written with a small T. It turns the rows into columns. The first row of X was 2, 8. In the transpose, that's the first column. A 3 by 2 matrix becomes a 2 by 3 matrix.""")

    d.frame("A matrix times a vector", [
        ("text", "Take the **dot product of each row with the vector**.", 22),
        ("eq", mat((2, 1), (0, 3)) + col(4, -1) + " = " + col("(2)(4) + (1)(-1)", "(0)(4) + (3)(-1)") + " = " + col(7, -3),
         "[2 1; 0 3] (4, −1) = (7, −3)", 28),
        ("bullets", ["Sizes: an m × n matrix times a vector with n components gives m components."], 20),
        ("text", "The same answer, as a **mix of the columns**:", 20),
        ("eq", "4" + col(2, 0) + " + (-1)" + col(1, 3) + " = " + col(7, -3), "4 (2, 0) + (−1)(1, 3) = (7, −3)", 26),
    ], section=secs[1], notes="""
[3:15–5:00] Now the key operation. To multiply a matrix by a vector, take the dot product of each row with the vector.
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
    ], section=secs[2], notes="""
[5:00–6:45] So what does a matrix do to a vector? Think of the function machine from Week 3. A vector goes in, and a new vector comes out. It may have a new length, a new direction, or both.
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
                "Those two tell you what A does to the whole plane: the square becomes a slanted shape.",
            ], 20),
        ], [
            ("plot", 3.9, dict(x=(-1, 4), y=(-1, 3), polys=[([(0, 0), (2, 0), (3, 2), (1, 2)], PEACH), ([(0, 0), (1, 0), (1, 1), (0, 1)], ROSE)],
                               arrows=[(O, (2, 0), ORANGE_INK), (O, (1, 2), ORANGE_INK), (O, (1, 0), MAROON), (O, (0, 1), MAROON)], tick=0,
                               labels=[(2.2, -0.3, "(2, 0)", ORANGE_INK), (0.8, 2.3, "(1, 2)", ORANGE_INK)], aspect=1.25)),
        ]),
    ], section=secs[2], notes="""
[6:45–7:45] Here's a shortcut for reading a matrix. Look at its columns. The first column is where the vector 1, 0 lands. The second column is where 0, 1 lands.
For this matrix, 1, 0 goes to 2, 0, and 0, 1 goes to 1, 2. The small square between them becomes the slanted shape.
Once you know where those two vectors go, you know what the matrix does to every vector, because every vector is a mix of the two.""")

    d.frame("A matrix times a matrix", [
        ("text", "Entry (i, j) of AB is **row i of A** dotted with **column j of B**.", 22),
        ("eq", mat((1, 2), (3, 4)) + mat((2, 0), (1, 5)) + " = " + mat(("2 + 2", "0 + 10"), ("6 + 4", "0 + 20")) + " = " + mat((4, 10), (10, 20)),
         "[1 2; 3 4] [2 0; 1 5] = [4 10; 10 20]", 28),
        ("block", "block", "The size rule", [
            ("eq", r"(m \times n)(n \times p) = m \times p", "(m × n)(n × p) = m × p"),
            "**Inner** numbers must match. **Outer** numbers give the size.   (2 × 3)(3 × 4) = 2 × 4",
        ], 20),
    ], section=secs[3], notes="""
[7:45–9:30] To multiply two matrices, multiply the first one by each column of the second. The entry in row i, column j is row i of A dotted with column j of B.
Follow along. Row 1, column 1: 1 times 2 plus 2 times 1 is 4. Row 1, column 2: 1 times 0 plus 2 times 5 is 10. Row 2, column 1: 3 times 2 plus 4 times 1 is 10. Row 2, column 2: 0 plus 4 times 5 is 20.
Before you start, check the sizes. Write them side by side. The two inner numbers must match, or there is no product. The two outer numbers are the size of the answer. So 2 by 3 times 3 by 4 gives 2 by 4.""")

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
    ], section=secs[3], notes="""
[9:30–10:30] With numbers, 3 times 5 equals 5 times 3. With matrices, the order matters. Take the same two matrices, swap them, and you get a completely different answer.
It makes sense if you think of matrices as actions. A B v means: first do B to the vector, then do A. Putting on your socks and then your shoes isn't the same as shoes and then socks.
Sometimes the swapped product doesn't even exist, because the inner numbers don't match.""")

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
[10:30–11:45] In the last lesson, a dot product with a vector of weights gave one score. Now put many examples in the rows of a matrix. One multiplication gives every score.
Here are our three students. Suppose each hour of study is worth 6 points and each hour of sleep is worth 4. I made up those weights. The first student gets 12 plus 32, 44. Then 54, and 52.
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
[11:45–12:30] In NumPy, write a matrix as a list of rows. The at sign multiplies matrices, just as it did for dot products. The star does not. It multiplies matching entries, and that's a common source of wrong answers.
Here you can see that A times B and B times A are different. And shape tells you the size, which is the first thing to check when something goes wrong.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: score three messages with one matrix product.",
        ], 20),
        ("bullets", [
            "Multiply rows with columns. The inner sizes must match.",
            "A matrix can scale, reflect or rotate a vector. Its columns show where (1, 0) and (0, 1) land.",
            "In general, AB ≠ BA.",
            "Then take the **Week 4 practice quiz**. Next week: systems of equations, inverses and eigenvectors.",
        ], 20),
    ], notes="""
[12:30–13:15] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and score three messages with a single matrix product.
To sum up: multiply rows with columns, and check that the inner sizes match. A matrix acts on a vector: it can scale it, reflect it, or rotate it. And the order of multiplication matters.
Then take the Week 4 practice quiz. Next week we finish linear algebra with systems of equations, inverses, and eigenvectors. See you there.""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for build, name in [(lesson_4_1, "week04-lesson4-1-vectors-and-norms.pptx"),
                        (lesson_4_2, "week04-lesson4-2-dot-products-and-angles.pptx"),
                        (lesson_4_3, "week04-lesson4-3-matrices-and-matrix-multiplication.pptx")]:
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
