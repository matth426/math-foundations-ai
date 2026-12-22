"""Build the four Week 5 lesson decks (Topic 3, part 2: systems, determinants, inverses, eigenvectors).

    python tools/slides/build_week05.py

Writes weeks/week-05/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 13-17 minutes.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pptx.dml.color import RGBColor  # noqa: E402

from beamer_theme import INK, MAROON, ORANGE_INK, Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-05" / "slides"
TOPIC = "Week 5 · Linear Algebra"
GOLD_INK = RGBColor(0x8F, 0x6F, 0x10)  # gold that stays readable on white
PEACH = RGBColor(0xF8, 0xD9, 0xC2)
ROSE = RGBColor(0xE6, 0xC3, 0xC6)
O = (0, 0)
TO = r" \longrightarrow "
SQUARE = [(0, 0), (1, 0), (1, 1), (0, 1)]


def mat(*rows, kind="bmatrix"):
    """Rows of a matrix; a string such as "ab" is one row with the entries a and b."""
    return rf"\begin{{{kind}}}" + r" \\ ".join(" & ".join(str(v) for v in r) for r in rows) + rf"\end{{{kind}}}"


def det(*rows):
    return mat(*rows, kind="vmatrix")


def col(*entries):
    return mat(*[(v,) for v in entries])


def system(*equations):
    """Equations written with & before the equals sign, one per line."""
    return r"\begin{aligned}" + r" \\ ".join(equations) + r"\end{aligned}"


# ------------------------------------------------------------------ Lesson 5.1
def lesson_5_1():
    d = Deck(COURSE, "Systems of linear equations", "Week 5 · Lesson 5.1")
    secs = ["What a system is", "Elimination", "How many solutions?"]

    d.title_slide("Systems of Linear Equations", TOPIC, notes="""
[0:00–0:30] Welcome to Week 5, the second half of linear algebra. Last week, you had a matrix and a vector, and you computed the product. This week we go backwards.
In this lesson you'll solve systems of linear equations. By the end you should be able to solve a small system by elimination, and say whether it has one solution, none, or infinitely many.""")

    d.outline(secs, notes="""
[0:30–0:45] Three parts: what a system is, a method called elimination, and how many solutions a system can have.""")

    d.frame("Several conditions at once", [
        ("cols", [
            ("eq", system("x + y &= 5", "x - y &= 1"), "x + y = 5 and x − y = 1", 28),
            ("bullets", [
                "A **system** is a set of linear equations that must all be true for the same values.",
                "(3, 2) is a **solution**: 3 + 2 = 5 and 3 − 2 = 1.",
                "(4, 1) is not: it fails the second equation.",
            ], 20),
        ], [
            ("plot", 3.9, dict(x=(-1, 6), y=(-1, 5), curves=[(lambda x: 5 - x, -1, 6, MAROON), (lambda x: x - 1, -1, 6, ORANGE_INK)],
                               points=[(3, 2, "(3, 2)", "right")],
                               labels=[(1.7, 4.4, "x + y = 5", MAROON), (4.9, 2.9, "x − y = 1", ORANGE_INK)], aspect=1.17)),
        ]),
    ], section=secs[0], notes="""
[0:45–2:00] One linear equation in x and y has many solutions, a whole line of them. A system asks for more: several equations that must all be true for the same values.
Here are two. x plus y is 5, and x minus y is 1. Try 3 and 2. 3 plus 2 is 5, and 3 minus 2 is 1. Both are true, so it's a solution. Now try 4 and 1. The first equation works, but 4 minus 1 is 3, not 1. So it's not a solution of the system.
In the picture, each equation is a line, and the solution is the point where they meet.""")

    d.frame("A system is one matrix equation", [
        ("eq", mat((1, 1), (1, -1)) + col("x", "y") + " = " + col(5, 1) + r" \qquad A\mathbf{x} = \mathbf{b}", "Ax = b", 28),
        ("text", "Solving the system means: **which vector does A send to b?**", 21),
        ("block", "alert", "Line up the unknowns first", [
            "For 2y + x = 7 and 3x = 9, write x first and use 0 for the missing y:",
            ("eq", mat((1, 2), (3, 0)) + col("x", "y") + " = " + col(7, 9), "Ax = b"),
        ], 20),
    ], section=secs[0], notes="""
[2:00–3:15] Put the coefficients in a matrix, the unknowns in a vector, and the right-hand sides in another vector. The whole system becomes one equation: A x equals b. Multiply out the left side, rows with columns, and you get the two equations back.
So a system asks a question about a matrix. Last week: here's x, what is A x? This week: here's A x, what was x?
Be careful when you set it up. The unknowns must be in the same order in every equation, and a missing unknown gets a 0.""")

    d.frame("Three moves that are always safe", [
        ("block", "block", "Theorem: row operations keep the solutions", [
            "**1.**  **Swap** two equations.",
            "**2.**  **Multiply** an equation by a number that is not 0.",
            "**3.**  **Add** a multiple of one equation to another.",
        ], 21),
        ("bullets", [
            "**Why**: values that make the old equations true also make the new ones true.",
            "Each move can be undone by a move of the same kind, so no new solutions appear.",
        ], 20),
    ], section=secs[1], notes="""
[3:15–4:15] To solve a system, we replace it with an easier one that has the same solutions. Three moves are always safe. You can swap two equations. You can multiply an equation by any number except 0. And you can add a multiple of one equation to another.
Why are they safe? If your values made the old equations true, they make the new ones true. And every move can be undone, so you can't gain solutions either. We call these row operations.""")

    d.frame("Elimination with two unknowns", [
        ("cols", [
            ("eq", system("x + 2y &= 8", "3x - y &= 3"), "x + 2y = 8 and 3x − y = 3", 28),
            ("eq", mat((1, 2, 8), (3, -1, 3)) + TO + mat((1, 2, 8), (0, -7, -21)), "augmented matrix, before and after", 24),
            ("text", "The last column holds the right-hand sides.", 18),
        ], [
            ("block", "example", "Steps", [
                "Row 2 minus 3 times row 1: **−7y = −21**",
                "So y = 3.",
                "Row 1: x + 6 = 8, so x = 2.",
                "Check: 2 + 6 = 8 and 6 − 3 = 3  ✓",
            ], 20),
            ("text", "The solution is **(2, 3)**.", 20),
        ]),
    ], section=secs[1], notes="""
[4:15–6:00] Let's use the moves. The goal is to make one unknown disappear. The first equation has x, the second has 3x. So subtract 3 times the first from the second. The x's cancel. Negative 1 minus 6 is negative 7, and 3 minus 24 is negative 21. So negative 7y is negative 21, and y is 3.
Now go back to the first equation. x plus 6 is 8, so x is 2. This going back up is called back substitution. Always check in both original equations.
The letters never change, so we can leave them out. Write only the numbers in one matrix, with the right-hand sides in the last column. This is called the augmented matrix. What we want is a 0 below the diagonal.""")

    d.frame("Elimination with three unknowns", [
        ("eq", system("x + y + z &= 6", "2x + 3y + z &= 11", "x - y + 2z &= 5"), "three equations in x, y and z", 22),
        ("eq", mat((1, 1, 1, 6), (2, 3, 1, 11), (1, -1, 2, 5)) + TO + mat((1, 1, 1, 6), (0, 1, -1, -1), (0, -2, 1, -1)) + TO
         + mat((1, 1, 1, 6), (0, 1, -1, -1), (0, 0, -1, -3)), "elimination in two steps", 22),
        ("bullets", [
            "**First column**: row 2 − 2 × row 1, and row 3 − row 1.",
            "**Second column**: row 3 + 2 × row 2.",
            "**Back up**: z = 3, then y = −1 + 3 = 2, then x = 6 − 2 − 3 = 1. The solution is **(1, 2, 3)**.",
        ], 19),
    ], section=secs[1], notes="""
[6:00–8:00] With three unknowns, do the same thing, one column at a time.
First column: we want zeros under the 1. Row 2 minus 2 times row 1. Row 3 minus row 1. That's the middle matrix. Pause and check a few entries.
Second column: we want a 0 under the 1 in row 2. Add 2 times row 2 to row 3. Negative 2 plus 2 is 0. 1 minus 2 is negative 1. Negative 1 minus 2 is negative 3.
Now read from the bottom. Negative z is negative 3, so z is 3. Row 2: y minus 3 is negative 1, so y is 2. Row 1: x plus 2 plus 3 is 6, so x is 1. The solution is 1, 2, 3. Put it into all three original equations to check.""")

    d.frame("Two more examples", [
        ("cols", [
            ("block", "example", "When you need a swap", [
                ("eq", mat((0, 2, 6), (1, 1, 5)) + TO + mat((1, 1, 5), (0, 2, 6)), "swap the rows"),
                "2y = 6 gives y = 3.",
                "x + 3 = 5 gives x = 2.",
            ], 19),
        ], [
            ("block", "example", "Prices: 3x + 2y = 190 and x + 4y = 130", [
                ("eq", mat((1, 4, 130), (3, 2, 190)) + TO + mat((1, 4, 130), (0, -10, -200)), "elimination"),
                "Pen: y = ₱20.",
                "Notebook: x = 130 − 80 = ₱50.",
            ], 19),
        ]),
        ("text", "Put the simplest equation first. A 1 in the corner keeps the numbers easy.", 20),
    ], section=secs[1], notes="""
[8:00–9:30] Two more. On the left, the first entry is 0, so you can't use it to eliminate anything. Swap the rows. Now 2y is 6, y is 3, and x is 2.
On the right, a word problem. Three notebooks and two pens cost 190 pesos. One notebook and four pens cost 130. Let x be the price of a notebook and y the price of a pen. I put the second sentence first, because it starts with a 1.
Row 2 minus 3 times row 1: negative 10y is negative 200. A pen costs 20 pesos, and a notebook costs 130 minus 80, which is 50. Check: 150 plus 40 is 190.""")

    def lines(f, g, pts=()):
        return ("plot", 2.6, dict(x=(-1, 5), y=(-1, 5), curves=[(f, -1, 5, MAROON), (g, -1, 5, ORANGE_INK)], points=list(pts), tick=0, aspect=1.0))
    d.frame("One solution, none, or infinitely many", [
        ("cols", [
            ("cols", [lines(lambda x: 3 - x, lambda x: x - 1, [(2, 1, "", "right")]), ("text", "**One**: the lines cross.", 18)],
                     [lines(lambda x: 2 - x, lambda x: 4 - x), ("text", "**None**: they are parallel.", 18)]),
        ], [
            ("cols", [lines(lambda x: 2 - x, lambda x: 2 - x), ("text", "**Infinitely many**: they are the same line.", 18)],
                     [("text", "Two lines can do nothing else. The same three cases are the only ones for systems of **any** size.", 19)]),
        ]),
        ("block", "block", "Theorem: how many solutions?", [
            "Every system of linear equations has **exactly one** solution, **no** solution, or **infinitely many**.",
        ], 20),
    ], section=secs[2], notes="""
[9:30–10:30] How many solutions can a system have? Think of two lines. They can cross at one point. They can be parallel and never meet. Or they can be the same line, and then every point on it is a solution.
There's no other possibility for lines. The theorem says the same three cases are the only ones for any system, even with a thousand unknowns.""")

    d.frame("Why never exactly two?", [
        ("text", "Suppose u and v are different solutions, so Au = b and Av = b.", 21),
        ("text", "A matrix respects sums and scalars (Lesson 4.4), so for every number t:", 21),
        ("eq", r"A\big(\mathbf{u} + t(\mathbf{v} - \mathbf{u})\big) = \mathbf{b} + t(\mathbf{b} - \mathbf{b}) = \mathbf{b}", "A(u + t(v − u)) = b + t(b − b) = b", 28),
        ("bullets", ["Every point on the line through u and v is also a solution.", "So two solutions already give **infinitely many**."], 21),
    ], section=secs[2], notes="""
[10:30–11:30] Why can't there be exactly two? Here's a short proof. Suppose u and v both solve the system. Start at u and move any amount t toward v. Multiply by A. Last week you saw that a matrix respects sums and scalars, so you get b plus t times b minus b. That's b.
So every point on the line through u and v is a solution too. The moment you have two, you have infinitely many.""")

    d.frame("What the last row tells you", [
        ("cols", [
            ("block", "example", "x + y = 2 and 2x + 2y = 8", [
                ("eq", mat((1, 1, 2), (2, 2, 8)) + TO + mat((1, 1, 2), (0, 0, 4)), "elimination"),
                "0 = 4 is never true: **no solution**.",
            ], 19),
        ], [
            ("block", "example", "x + y = 2 and 2x + 2y = 4", [
                ("eq", mat((1, 1, 2), (2, 2, 4)) + TO + mat((1, 1, 2), (0, 0, 0)), "elimination"),
                "0 = 0 is always true: **infinitely many**.",
            ], 19),
        ]),
        ("text", "On the right, choose any y and set x = 2 − y:   (2, 0), (1, 1), (−3, 5), …", 20),
        ("block", "alert", "A zero can be a perfectly good answer", [
            "A last row that says 5y = 0 means y = 0. That is **one** solution, not none.",
        ], 20),
    ], section=secs[2], notes="""
[11:30–12:50] You don't need a picture to tell the cases apart. Elimination shows you.
On the left, subtract 2 times row 1. The last row says 0 equals 4. That can never be true, so there's no solution.
On the right, the last row says 0 equals 0. That's always true, so it tells you nothing new. Only x plus y equals 2 is left. Choose any y you like, and x is 2 minus y. Infinitely many solutions.
And don't mix these up with a row that says 5y equals 0. That just means y is 0, which is a perfectly good value.""")

    d.frame("AI connection: finding weights from examples", [
        ("text", "Two students. We know their hours of study and sleep, and their scores. What are the weights?", 20),
        ("eq", mat((2, 8), (5, 6)) + col("w_1", "w_2") + " = " + col(44, 54) + r" \quad\Rightarrow\quad " + col("w_1", "w_2") + " = " + col(6, 4), "weights 6 and 4", 28),
        ("bullets", [
            "6 points per hour of study, 4 per hour of sleep: the weights from Lesson 4.4.",
            "Finding weights from examples is what it means to **train** a model.",
            "Real data has far more examples than weights, so models look for the **best fit**.",
        ], 20),
    ], notes="""
[12:50–14:00] Here's why AI cares. Last week I gave you the weights, 6 points per hour of study and 4 per hour of sleep, and you computed the scores. Now suppose you only have the data: the hours and the scores. What were the weights?
That's a system of equations, and the weights are the unknowns. Solve it, and you get 6 and 4 back.
Finding weights from examples is what we mean by training a model. In practice there are far more examples than weights, and no weights fit all of them exactly. So a model looks for the weights that fit best.""")

    d.frame("Systems in Python", [
        ("cols", [
            ("bullets", [
                "`np.linalg.solve(A, b)` solves Ax = b.",
                "Check with `A @ x`. It must give b.",
                "It needs a square matrix and **exactly one** solution.",
            ], 20),
        ], [
            ("code", "import numpy as np\n\nA = np.array([[1, 2], [3, -1]])\nb = np.array([8, 3])\nx = np.linalg.solve(A, b)\nprint(x)\nprint(A @ x)", "[2. 3.]\n[8. 3.]"),
        ]),
    ], notes="""
[14:00–14:40] In Python, one function does the elimination for you: np dot linalg dot solve. Give it the matrix and the right-hand side. Then check: A times x should give b.
It works only when there is exactly one solution. In the next lesson, you'll learn a quick test for that.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: find a canteen's prices from three receipts.",
        ], 20),
        ("bullets", [
            "A system of linear equations is one matrix equation, Ax = b.",
            "Eliminate until there are zeros below the diagonal, then work back up.",
            "There is one solution, none (0 = 4), or infinitely many (0 = 0).",
            "Next: **Lesson 5.2**, determinants.",
        ], 20),
    ], notes="""
[14:40–15:20] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and find a canteen's prices from three receipts.
To sum up: a system is one matrix equation. Use row operations to get zeros below the diagonal, then work back up. And there are only three cases: one solution, none, or infinitely many.
Next, Lesson 5.2: one number that tells you which case you're in.""")
    return d


# ------------------------------------------------------------------ Lesson 5.2
def lesson_5_2():
    d = Deck(COURSE, "Determinants", "Week 5 · Lesson 5.2")
    secs = ["The 2 × 2 determinant", "What it measures", "3 × 3 determinants", "Theorems and systems"]

    d.title_slide("Determinants", TOPIC, notes="""
[0:00–0:30] Welcome to Lesson 5.2. Today you'll compute a single number from a square matrix: the determinant. It tells you how the matrix changes area, and it tells you whether a system has exactly one solution, before you solve it.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: the 2 by 2 determinant, what it measures, the 3 by 3 case, and the main theorems, including the link to systems.""")

    d.frame("The determinant of a 2 × 2 matrix", [
        ("eq", r"\det " + mat("ab", "cd") + " = " + det("ab", "cd") + " = ad - bc", "det A = ad − bc", 28),
        ("block", "example", "Worked examples", [
            ("eq", det((3, 1), (2, 4)) + r" = 12 - 2 = 10 \qquad " + det((2, -3), (4, 5)) + " = 10 - (-12) = 22", "10 and 22"),
        ], 20),
        ("block", "alert", "Straight bars are not absolute value here", [
            ("eq", det((1, 2), (3, 4)) + " = 4 - 6 = -2", "4 − 6 = −2"),
            "A determinant can be negative. Only **square** matrices have one.",
        ], 19),
    ], section=secs[0], notes="""
[0:45–2:15] For a 2 by 2 matrix, multiply down the main diagonal, a times d. Then subtract the other diagonal, b times c. We write it as det A, or with straight bars around the entries.
First example: 3 times 4 is 12, minus 1 times 2. That's 10. Second example: 2 times 5 is 10. The other diagonal is negative 3 times 4, negative 12. Subtracting negative 12 adds 12, so 22. The signs are where most mistakes happen.
The bars look like absolute value, but they aren't. This last one is 4 minus 6, negative 2. A determinant can be negative. And the matrix must be square.""")

    d.frame("What the determinant measures", [
        ("cols", [
            ("eq", "A = " + mat((3, 1), (1, 2)) + r" \qquad \det A = 5", "det A = 5", 26),
            ("bullets", [
                "The columns (3, 1) and (1, 2) are two sides of the new shape.",
                "The unit square has area 1. The new shape has area **5**.",
                "Check: a 4 × 3 rectangle, minus the parts outside: 12 − 3 − 2 − 2 = 5.",
            ], 20),
        ], [
            ("plot", 4.0, dict(x=(-1, 5), y=(-1, 4), polys=[([O, (3, 1), (4, 3), (1, 2)], PEACH), (SQUARE, ROSE)],
                               arrows=[(O, (3, 1), ORANGE_INK), (O, (1, 2), ORANGE_INK)], tick=0,
                               labels=[(3.55, 0.65, "(3, 1)", ORANGE_INK), (0.6, 2.45, "(1, 2)", ORANGE_INK)], aspect=1.2)),
        ]),
    ], section=secs[1], notes="""
[2:15–3:45] So what does this number mean? Last week you saw a matrix turn the unit square into a slanted shape. The columns of the matrix are two sides of that shape. The determinant is its area.
Here the columns are 3, 1 and 1, 2. The determinant is 6 minus 1, which is 5. The little square has area 1, and the slanted shape has area 5.
You can check it without the formula. The shape fits in a 4 by 3 rectangle, with area 12. Cut away the two triangles below and above, 3 in total, the two triangles at the sides, 2 in total, and the two small squares, another 2. 5 is left.""")

    d.frame("Theorem: determinant and area", [
        ("block", "block", "A matrix multiplies every area by |det A|", [
            "In three dimensions, a 3 × 3 matrix does the same to volume. A **negative** determinant also flips the shape, like a mirror.",
        ], 20),
        ("cols", [
            ("cols", [("eq", mat((2, 0), (0, 2)), "scaling by 2", 24), ("text", "det = **4**: both directions double.", 18)],
                     [("eq", mat((1, 0), (0, -1)), "reflection", 24), ("text", "det = **−1**: same area, flipped.", 18)]),
        ], [
            ("cols", [("eq", mat((0, -1), (1, 0)), "quarter turn", 24), ("text", "det = **1**: same area, turned.", 18)],
                     [("eq", mat((1, 2), (2, 4)), "columns on one line", 24), ("text", "det = **0**: flattened to a line.", 18)]),
        ]),
        ("block", "example", "A logo covers 6 cm² and the matrix has determinant 3", ["The new logo covers 3 × 6 = **18 cm²**."], 20),
    ], section=secs[1], notes="""
[3:45–5:15] It's not only the unit square. A matrix multiplies every area by the size of its determinant. A negative sign means that the shape is also flipped over.
Look at matrices you know. Scaling by 2 has determinant 4, not 2, because both directions double. The reflection has negative 1: same area, but flipped. The quarter turn has 1: nothing about the area changes.
The last one has determinant 0. We'll look at that more closely in a moment.
And a quick use: a logo covers 6 square centimeters, and you apply a matrix with determinant 3. The new logo covers 18.""")

    d.frame("When the determinant is 0", [
        ("cols", [
            ("eq", det((1, 2), (2, 4)) + " = 4 - 4 = 0", "4 − 4 = 0", 28),
            ("bullets", [
                "The columns (1, 2) and (2, 4) lie on **one line**.",
                "The whole plane is flattened onto that line, so every area becomes 0.",
                "Different vectors land on the same point. You cannot tell where they came from.",
            ], 20),
        ], [
            ("plot", 4.2, dict(x=(-1, 4), y=(-1, 5), polys=[(SQUARE, ROSE)], curves=[(lambda x: 2 * x, -0.5, 2.5, GOLD_INK)],
                               arrows=[(O, (2, 4), ORANGE_INK), (O, (1, 2), ORANGE_INK)], tick=0,
                               labels=[(2.7, 3.8, "(2, 4)", ORANGE_INK), (1.7, 1.8, "(1, 2)", ORANGE_INK)], aspect=0.83)),
        ]),
    ], section=secs[1], notes="""
[5:15–6:15] A determinant of 0 is the special case. Here the second column is twice the first, so both point along the same line. The slanted shape has collapsed. It has no area.
The matrix flattens the whole plane onto that line. And that loses information: many different vectors land on the same point, so afterwards you can't tell where they came from. Remember that. It explains the rest of this lesson, and the next one.""")

    d.frame("The determinant of a 3 × 3 matrix", [
        ("eq", det("abc", "def", "ghi") + " = a" + det("ef", "hi") + " - b" + det("df", "gi") + " + c" + det("de", "gh"), "expand along the first row", 24),
        ("text", "Cross out the row and column of each entry. The signs go **plus, minus, plus**.", 20),
        ("eq", det((1, 2, 3), (0, 4, 5), (1, 0, 6)) + " = 1(24) - 2(-5) + 3(-4) = 22", "1(24) − 2(−5) + 3(−4) = 22", 24),
        ("eq", det((2, -1, 0), (3, 1, 4), (1, 2, -2)) + " = 2(-10) - (-1)(-10) + 0 = -30", "2(−10) − (−1)(−10) + 0 = −30", 24),
    ], section=secs[2], notes="""
[6:15–8:15] For a 3 by 3 matrix, go along the first row. Take the first entry, a. Cross out its row and its column. A 2 by 2 matrix is left. Multiply a by its determinant. Do the same for b and c. The signs alternate: plus, minus, plus.
First example. 1 times 24, because 4 times 6 minus 5 times 0 is 24. Minus 2 times negative 5, because 0 times 6 minus 5 times 1 is negative 5. Plus 3 times negative 4. That's 24 plus 10 minus 12, so 22.
Second example: 2 times negative 10 is negative 20. Then minus negative 1 times negative 10: that's another negative 10. The last entry is 0, so you can skip it. The total is negative 30.""")

    d.frame("Theorem: properties of determinants", [
        ("table", ["Property (n × n matrices)", "In words"], [
            ["det I = 1", "the identity changes no area"],
            ["det(AB) = (det A)(det B)", "two actions multiply their effects"],
            ["det(Aᵀ) = det A", "transposing changes nothing"],
            ["det(cA) = cⁿ det A", "each of the n rows gives one factor c"],
            ["zeros below the diagonal", "multiply the diagonal entries"],
        ], [5.4, 6.7]),
        ("block", "alert", "Determinants do not add", [
            "det(A + B) is not det A + det B in general. For 2 × 2 identities: det(2I) = 4, but 1 + 1 = 2.",
        ], 20),
    ], section=secs[3], notes="""
[8:15–9:30] Now the theorems. The identity has determinant 1. The determinant of a product is the product of the determinants. That makes sense with areas: if one matrix triples every area and the next one doubles it, together they multiply it by 6.
Transposing changes nothing. If you multiply a whole n by n matrix by c, every row gives one factor c, so you get c to the power n. And if everything below the diagonal is 0, just multiply the diagonal.
One rule that does not hold: determinants don't add. Two 2 by 2 identity matrices show it: 4 on one side, 2 on the other.""")

    d.frame("Example: the product rule", [
        ("eq", "A = " + mat((3, 1), (2, 4)) + r" \qquad B = " + mat((1, 2), (0, 3)) + r" \qquad AB = " + mat((3, 9), (2, 16)), "A, B and AB", 26),
        ("table", ["", "Calculation", "Determinant"], [
            ["A", "12 − 2", "10"],
            ["B", "3 − 0", "3"],
            ["AB", "48 − 18", "**30** = (10)(3)  ✓"],
        ], [2.6, 4.8, 4.7]),
    ], section=secs[3], notes="""
[9:30–10:10] Let's check the product rule. The determinant of A is 10, and of B it's 3. Multiply the matrices: 3, 9 in the first row, 2, 16 in the second. The determinant of that is 48 minus 18, which is 30. And 10 times 3 is 30.""")

    d.frame("Theorem: row operations and determinants", [
        ("bullets", [
            "**Swapping** two rows changes the sign.",
            "**Multiplying** a row by c multiplies the determinant by c.",
            "**Adding** a multiple of one row to another changes nothing.",
        ], 21),
        ("block", "example", "The matrix from Lesson 5.1", [
            ("eq", det((1, 1, 1), (2, 3, 1), (1, -1, 2)) + " = " + det((1, 1, 1), (0, 1, -1), (0, 0, -1)) + " = (1)(1)(-1) = -1", "(1)(1)(−1) = −1"),
            "The elimination only added multiples of rows, so the determinant stayed the same.",
        ], 20),
    ], section=secs[3], notes="""
[10:10–11:20] What do row operations do to the determinant? A swap changes its sign. Multiplying a row by c multiplies it by c. And adding a multiple of one row to another changes nothing.
That gives a fast method. This is the 3 by 3 matrix from the last lesson. We only added multiples of rows, so the determinant is the same before and after. Afterwards there are zeros below the diagonal, so multiply the diagonal: 1 times 1 times negative 1. Negative 1.
For big matrices, this is far less work, and it's how computers do it.""")

    d.frame("Theorem: exactly one solution?", [
        ("block", "block", "For a square matrix A", [
            "**det A ≠ 0**:  Ax = b has **exactly one** solution, for every b.",
            "**det A = 0**:  Ax = b has **no** solution or **infinitely many**, depending on b.",
        ], 21),
        ("table", ["System", "Determinant", "Solutions"], [
            ["x + 2y = 8,  3x − y = 3", "−1 − 6 = −7", "exactly one"],
            ["x + y = 2,  2x + 2y = 8", "2 − 2 = 0", "none (0 = 4)"],
            ["x + y = 2,  2x + 2y = 4", "2 − 2 = 0", "infinitely many (0 = 0)"],
        ], [5.0, 3.4, 3.7]),
        ("text", "Determinant 0 flattens the plane: some b are never reached, the others in many ways.", 19),
    ], section=secs[3], notes="""
[11:20–12:50] Here's the main theorem of the lesson. If the determinant is not 0, the system has exactly one solution, whatever the right-hand side is. If it is 0, there's either no solution or infinitely many.
Why? Row operations never turn a nonzero determinant into 0. So elimination ends with no zeros on the diagonal, and you can solve for each unknown in turn. But if the determinant is 0, the matrix flattens the plane. Some points b are never reached. The others are reached in infinitely many ways.
Look at the systems from Lesson 5.1. The first has determinant negative 7: one solution. The other two have determinant 0. To tell those two apart, you still need elimination.""")

    d.frame("Example: a system with a letter in it", [
        ("block", "example", "For which k does x + 2y = 3, 3x + ky = 5 have exactly one solution?", [
            ("eq", det((1, 2), (3, "k")) + r" = k - 6 \ne 0", "k − 6 ≠ 0"),
            "So there is exactly one solution for every **k ≠ 6**.",
            "For k = 6, row 2 minus 3 times row 1 says 0 = −4: no solution.",
        ], 21),
    ], section=secs[3], notes="""
[12:50–13:35] A typical problem: a system with an unknown number k in it. For which k is there exactly one solution? You don't have to solve anything. The determinant is k minus 6, and it must not be 0. So any k except 6.
And when k is 6? Subtract 3 times the first row, and you get 0 equals negative 4. No solution.""")

    d.frame("AI connection: columns that repeat", [
        ("text", "A data set records study time twice: in **hours** and in **minutes**.", 21),
        ("eq", "X = " + mat((1, 60), (2, 120)) + r" \qquad \det X = 120 - 120 = 0", "det X = 0", 28),
        ("bullets", [
            "The second column is 60 times the first. It adds no information.",
            "So the weights are not unique: 6 per hour and 0 per minute gives the same scores as 0 per hour and 0.1 per minute.",
            "Such columns are called **redundant features**, and are often removed before training.",
        ], 20),
    ], notes="""
[13:35–14:40] In data, a determinant of 0 often means that two columns say the same thing. Suppose a data set has study time in hours and also in minutes. The second column is just 60 times the first. The determinant is 0.
Now try to find the weights, like last time. There's no single answer. 6 points per hour and nothing per minute gives exactly the same scores as nothing per hour and 0.1 per minute.
Data scientists call these redundant features, and they often remove one before they train a model.""")

    d.frame("Determinants in Python", [
        ("cols", [
            ("bullets", [
                "`np.linalg.det(A)` works for any square matrix.",
                "The answer can have a tiny rounding error, so round it.",
                "Test for 0 with `np.isclose(..., 0)`, not with `== 0`.",
            ], 20),
        ], [
            ("code", "import numpy as np\n\nA = np.array([[3, 1], [2, 4]])\nB = np.array([[1, 2], [2, 4]])\nprint(round(np.linalg.det(A), 6))\nd = np.linalg.det(B)\nprint(np.isclose(d, 0))", "10.0\nTrue"),
        ]),
    ], notes="""
[14:40–15:15] In Python, it's np dot linalg dot det. It works with decimals, so instead of 10 you may see 10 point, many zeros, and a 2. Round it. And when you test whether a determinant is 0, use is close, not the double equals sign.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: find the system without a single solution.",
        ], 20),
        ("bullets", [
            "For a 2 × 2 matrix, det A = ad − bc. For 3 × 3, go along the first row: plus, minus, plus.",
            "|det A| tells how areas change. A minus sign means a flip.",
            "det(AB) = (det A)(det B), but determinants do not add.",
            "Exactly one solution for every b: det A ≠ 0. Next: **Lesson 5.3**, inverses.",
        ], 20),
    ], notes="""
[15:15–16:00] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and write your own determinant function to find the system without a single solution.
To sum up: a d minus b c for a 2 by 2 matrix. It tells you how areas change. And if it's not 0, the system has exactly one solution.
Next, Lesson 5.3: how to undo a matrix.""")
    return d


# ------------------------------------------------------------------ Lesson 5.3
def lesson_5_3():
    d = Deck(COURSE, "Matrix inverses", "Week 5 · Lesson 5.3")
    secs = ["Undoing a matrix", "Finding the inverse", "Solving with the inverse", "Theorems"]
    A, A_inv = mat((3, 1), (4, 2)), mat((1, "-0.5"), (-2, "1.5"))

    d.title_slide("Matrix Inverses", TOPIC, notes="""
[0:00–0:30] Welcome to Lesson 5.3. A matrix does something to a vector. Today we ask: can we undo it? The matrix that undoes another one is called its inverse. By the end you should be able to find the inverse of a small matrix and use it to solve a system.""")

    d.outline(secs, notes="""
[0:30–0:45] Four parts: what it means to undo a matrix, how to find the inverse, how to use it to solve systems, and the theorems.""")

    d.frame("Undoing a matrix", [
        ("cols", [
            ("block", "block", "The inverse of A", [
                ("eq", r"A^{-1}A = I \qquad AA^{-1} = I", "A⁻¹A = I and AA⁻¹ = I"),
                "If A sends v to w, then A⁻¹ sends w **back to v**.",
            ], 20),
            ("bullets", [
                "Numbers: ⅕ undoes 5, because ⅕ · 5 = 1.",
                "Matrices: the identity I plays the part of 1.",
                "A matrix with an inverse is **invertible**.",
            ], 20),
        ], [
            ("plot", 3.4, dict(x=(-2.5, 3.5), y=(-1, 3), arrows=[(O, (2, 1), MAROON), (O, (-1, 2), ORANGE_INK)], arcs=[(26.6, 116.6, 1.2)], tick=0,
                               labels=[(2.5, 1.2, "v", MAROON), (-1.5, 2.35, "Av", ORANGE_INK), (0.75, 1.6, "A", INK)], aspect=1.5)),
            ("text", "A turns v into Av. The inverse turns it back.", 18),
        ]),
    ], section=secs[0], notes="""
[0:45–2:15] Start with numbers. To undo multiplying by 5, multiply by one fifth. It works because one fifth times 5 is 1.
For matrices, the identity matrix I plays the part of 1. The inverse of A, written A to the minus 1, is the matrix with A inverse times A equals I, and A times A inverse equals I.
In the picture, A turns v a quarter turn. The inverse turns it back. If A sends v to w, A inverse sends w back to v.
One warning about the notation. A to the minus 1 does not mean 1 divided by A. You can't divide by a matrix.""")

    d.frame("Inverses you can see", [
        ("cols", [
            ("eq", "A = " + mat((2, 0), (0, 2)) + r" \qquad A^{-1} = " + mat(("0.5", 0), (0, "0.5")), "doubling and halving", 24),
            ("eq", "A = " + mat((0, -1), (1, 0)) + r" \qquad A^{-1} = " + mat((0, 1), (-1, 0)), "two quarter turns", 24),
            ("eq", "A = " + mat((1, 0), (0, -1)) + r" \qquad A^{-1} = " + mat((1, 0), (0, -1)), "a reflection", 24),
        ], [
            ("gap", 0.25),
            ("text", "**Doubling** is undone by **halving**.", 20),
            ("gap", 0.72),
            ("text", "A turn **counterclockwise** is undone by a turn **clockwise**.", 20),
            ("gap", 0.42),
            ("text", "A **reflection** undoes **itself**.", 20),
        ]),
    ], section=secs[0], notes="""
[2:15–3:15] For some matrices you can just see the inverse. The first one doubles everything, so its inverse halves everything. A quarter turn counterclockwise is undone by a quarter turn clockwise. And a reflection undoes itself: reflect twice, and you're back where you started.
You can check each pair by multiplying. You always get the identity.""")

    d.frame("The inverse of a 2 × 2 matrix", [
        ("eq", mat("ab", "cd") + r"^{-1} = \frac{1}{ad - bc}" + mat(("d", "-b"), ("-c", "a")), "divide by ad − bc", 28),
        ("text", "**Swap** a and d.   **Change the signs** of b and c.   **Divide** by the determinant.", 21),
        ("block", "example", "Worked example: the determinant is 6 − 4 = 2", [
            ("eq", A + r"^{-1} = \frac{1}{2}" + mat((2, -1), (-4, 3)) + " = " + A_inv, "the inverse"),
        ], 20),
        ("block", "alert", "Do not invert each entry", ["That works only for diagonal matrices with no 0 on the diagonal."], 20),
    ], section=secs[1], notes="""
[3:15–4:45] For a 2 by 2 matrix, there's a formula. Swap the two entries on the diagonal. Change the signs of the other two. Then divide everything by the determinant.
Example: 3, 1, 4, 2. The determinant is 6 minus 4, which is 2. Swap 3 and 2. Change the signs of 1 and 4. Then take half of everything: 1, negative 0.5, negative 2, 1.5.
A common mistake is to write one over each entry. That's not the inverse, unless the matrix is diagonal.""")

    d.frame("Checking the inverse", [
        ("eq", A + A_inv + " = " + mat(("3 - 2", "-1.5 + 1.5"), ("4 - 4", "-2 + 3")) + " = " + mat((1, 0), (0, 1)), "the product is I", 26),
        ("text", "**Why the formula always works:**", 21),
        ("eq", mat("ab", "cd") + mat(("d", "-b"), ("-c", "a")) + " = " + mat(("ad - bc", 0), (0, "ad - bc")) + r" = (ad - bc)\,I", "(ad − bc) I", 26),
        ("text", "Dividing by ad − bc leaves I. If ad − bc = 0, you cannot divide.", 21),
    ], section=secs[1], notes="""
[4:45–5:45] Always check by multiplying. 3 minus 2 is 1. Negative 1.5 plus 1.5 is 0. 4 minus 4 is 0. Negative 2 plus 3 is 1. It's the identity, so the inverse is right.
Why does the formula always work? Multiply the letters. On the diagonal you get a d minus b c, and the other two entries cancel. So the product is the determinant times I. Divide by it, and I is left.
And you can see what goes wrong when the determinant is 0. You can't divide.""")

    d.frame("Theorem: when does an inverse exist?", [
        ("block", "block", "A square matrix A has an inverse exactly when det A ≠ 0", [
            "It has only **one**: if B and C both undo A, then B = B(AC) = (BA)C = C.",
        ], 20),
        ("block", "example", "A matrix with no inverse", [
            ("eq", mat((1, 2), (2, 4)) + col(2, -1) + " = " + col(0, 0) + r" \qquad " + mat((1, 2), (2, 4)) + col(0, 0) + " = " + col(0, 0), "both go to zero"),
            "The determinant is 0. Two different vectors land on the same point, so nothing can undo it.",
            "Such a matrix is called **singular**.",
        ], 20),
    ], section=secs[1], notes="""
[5:45–7:00] So here's the theorem. A square matrix has an inverse exactly when its determinant is not 0. And there's only one inverse. If B and C both undo A, a short calculation shows that they're equal.
Here's a matrix with determinant 0. It sends 2, negative 1 to the zero vector. It also sends the zero vector to the zero vector. If I give you the answer 0, 0, can you tell me where I started? No. So nothing can undo this matrix. It's called singular.""")

    d.frame("Inverses by row operations", [
        ("text", "Write A and I next to each other. Use row operations until the left half is I.", 20),
        ("eq", mat((1, 2, 1, 0), (3, 7, 0, 1)) + TO + mat((1, 2, 1, 0), (0, 1, -3, 1)) + TO + mat((1, 0, 7, -2), (0, 1, -3, 1)), "row 2 − 3 × row 1, then row 1 − 2 × row 2", 24),
        ("text", "Row 2 − 3 × row 1, then row 1 − 2 × row 2. The right half is the inverse:", 20),
        ("eq", mat((1, 2), (3, 7)) + "^{-1} = " + mat((7, -2), (-3, 1)), "the inverse", 26),
        ("text", "If a row of zeros appears on the left, there is no inverse.", 20),
    ], section=secs[1], notes="""
[7:00–8:30] The formula is only for 2 by 2 matrices. For larger ones, use elimination. Write A on the left and the identity on the right. Then use row operations until the left half becomes the identity. The right half is then the inverse.
Subtract 3 times row 1 from row 2. That gives a 0 in the corner. Now clear the 2 above the diagonal: subtract 2 times row 2 from row 1. The left half is I, so read the inverse on the right: 7, negative 2, negative 3, 1.
If you ever get a row of zeros on the left, stop. The matrix has no inverse.""")

    d.frame("Example: a 3 × 3 inverse", [
        ("eq", mat((1, 2, 0, 1, 0, 0), (0, 1, 3, 0, 1, 0), (0, 0, 1, 0, 0, 1)) + TO + mat((1, 0, 0, 1, -2, 6), (0, 1, 0, 0, 1, -3), (0, 0, 1, 0, 0, 1)), "row operations", 24),
        ("bullets", [
            "Row 2 − 3 × row 3, then row 1 − 2 × row 2.",
        ], 20),
        ("eq", mat((1, 2, 0), (0, 1, 3), (0, 0, 1)) + "^{-1} = " + mat((1, -2, 6), (0, 1, -3), (0, 0, 1)), "the inverse", 24),
    ], section=secs[1], notes="""
[8:30–9:30] A 3 by 3 example. Everything below the diagonal is already 0, so we only clear the entries above it. Start from the bottom. Row 2 minus 3 times row 3. Then row 1 minus 2 times the new row 2. On the right side, 0 minus 2 times negative 3 is 6.
The left half is the identity, and the inverse is on the right. Pause here and check the product yourself.""")

    d.frame("Solving a system with the inverse", [
        ("eq", r"A\mathbf{x} = \mathbf{b} \quad\Rightarrow\quad A^{-1}A\mathbf{x} = A^{-1}\mathbf{b} \quad\Rightarrow\quad \mathbf{x} = A^{-1}\mathbf{b}", "x = A⁻¹b", 28),
        ("block", "example", "3x + y = 5 and 4x + 2y = 8", [
            ("eq", col("x", "y") + " = " + A_inv + col(5, 8) + " = " + col("5 - 4", "-10 + 12") + " = " + col(1, 2), "x = 1, y = 2"),
        ], 20),
        ("block", "example", "New right-hand sides, 7 and 10", [
            ("eq", A_inv + col(7, 10) + " = " + col("7 - 5", "-14 + 15") + " = " + col(2, 1), "x = 2, y = 1"),
        ], 20),
    ], section=secs[2], notes="""
[9:30–11:00] Now use the inverse to solve a system. Start with A x equals b. Multiply both sides by A inverse, on the left. A inverse times A is the identity, so x is alone.
This is the matrix from before, so we know its inverse. Multiply by 5, 8. You get 1 and 2. Check: 3 plus 2 is 5, and 4 plus 4 is 8.
Now suppose the right-hand sides change to 7 and 10. No new elimination: just multiply again. 2 and 1.
For one system, elimination is usually less work. The inverse helps when the same matrix comes back again and again.""")

    d.frame("Theorem: properties of inverses", [
        ("table", ["Property (A and B invertible)", "In words"], [
            ["(A⁻¹)⁻¹ = A", "undoing the undo"],
            ["(AB)⁻¹ = B⁻¹A⁻¹", "the order **reverses**: socks, then shoes"],
            ["(Aᵀ)⁻¹ = (A⁻¹)ᵀ", "transpose and inverse can trade places"],
            ["det(A⁻¹) = 1 / det A", "the area changes back"],
        ], [5.4, 6.7]),
        ("block", "block", "Why the order reverses", [
            "(AB)(B⁻¹A⁻¹) = A(BB⁻¹)A⁻¹ = A I A⁻¹ = AA⁻¹ = I",
        ], 20),
        ("block", "alert", "Two mistakes to avoid", [
            "From AX = B you get X = A⁻¹B, not BA⁻¹. And (A + B)⁻¹ is not A⁻¹ + B⁻¹ in general.",
        ], 20),
    ], section=secs[3], notes="""
[11:00–12:30] Four properties. The inverse of the inverse is the original matrix. The inverse of a product reverses the order. Think of socks and shoes: you put on socks, then shoes. To undo that, the shoes come off first. The proof is one line: put B times B inverse together in the middle, it becomes the identity, and then A times A inverse is left.
Transpose and inverse can trade places. And the determinant of the inverse is one over the determinant.
Two mistakes to avoid. Keep the side: from A X equals B, multiply on the left, so X is A inverse B. And there's no rule for the inverse of a sum.""")

    d.frame("Example: the order reverses", [
        ("eq", "A = " + A + r" \qquad B = " + mat((1, 2), (3, 7)) + r" \qquad AB = " + mat((6, 13), (10, 22)), "A, B and AB", 25),
        ("text", "The determinant of AB is 132 − 130 = 2:", 20),
        ("eq", r"(AB)^{-1} = \frac{1}{2}" + mat((22, -13), (-10, 6)) + " = " + mat((11, "-6.5"), (-5, 3)), "from the formula", 25),
        ("eq", "B^{-1}A^{-1} = " + mat((7, -2), (-3, 1)) + A_inv + " = " + mat((11, "-6.5"), (-5, 3)), "the same matrix", 25),
    ], section=secs[3], notes="""
[12:30–13:20] Let's check it with the two matrices whose inverses we know. Multiply A and B first, then use the formula: 11, negative 6.5, negative 5, 3.
Now multiply the two inverses, B inverse first. You get the same matrix. In the other order, you'd get something else. Try it on the lesson page.""")

    d.frame("Theorem: four ways to say the same thing", [
        ("block", "block", "For a square matrix A, these are all true or all false together", [
            "**1.**  det A ≠ 0",
            "**2.**  A has an inverse",
            "**3.**  Ax = b has exactly one solution for every b",
            "**4.**  The only solution of Ax = 0 is x = 0",
        ], 21),
        ("text", "This connects Lessons 5.1, 5.2 and 5.3. Statement 4 comes back in Lesson 5.4.", 20),
    ], section=secs[3], notes="""
[13:20–14:10] This theorem ties the week together. For a square matrix, these four statements stand or fall together. The determinant is not 0. The matrix has an inverse. Every system with that matrix has exactly one solution. And only the zero vector is sent to zero.
If you know one of them, you know all four. Keep the last one in mind. It's the key to the next lesson.""")

    d.frame("AI connection: turning pictures", [
        ("bullets", [
            "Programs turn and tilt pictures, for example to make more **training pictures** for an AI model.",
            "Moving the old pixels one by one can leave **gaps** in the new picture.",
            "So they work backwards: for each **new** pixel, A⁻¹ tells which old point to copy.",
        ], 20),
        ("block", "example", "A quarter turn: where does the new pixel at (−1, 2) come from?", [
            ("eq", mat((0, 1), (-1, 0)) + col(-1, 2) + " = " + col(2, 1), "from (2, 1)"),
        ], 20),
    ], notes="""
[14:10–15:10] Here's a real use. To train a model that recognizes objects, people often make extra pictures by turning, stretching or tilting the ones they have. That's a matrix acting on every point.
But if you move the old pixels one by one, some places in the new picture may get no pixel at all. So programs work backwards. For every pixel of the new picture, they use the inverse to ask: which point of the old picture landed here? Then they copy that color.
For a quarter turn, the new pixel at negative 1, 2 comes from 2, 1.""")

    d.frame("Inverses in Python", [
        ("cols", [
            ("bullets", [
                "`np.linalg.inv(A)` gives the inverse.",
                "Compare with `np.allclose`, because of rounding.",
                "To solve one system, `np.linalg.solve` is faster and more accurate.",
            ], 20),
        ], [
            ("code", "import numpy as np\n\nA = np.array([[3, 1], [4, 2]])\nA_inv = np.linalg.inv(A)\nprint(np.round(A_inv, 6))\nprint(np.allclose(A @ A_inv, np.eye(2)))\nprint(np.round(A_inv @ np.array([5, 8]), 6))", "[[ 1.  -0.5]\n [-2.   1.5]]\nTrue\n[1. 2.]"),
        ]),
    ], notes="""
[15:10–15:45] In Python, np dot linalg dot inv finds the inverse. Because of rounding, compare matrices with all close, not with the double equals sign.
If you only want the solution of one system, use solve instead. It's faster and more accurate than computing the inverse.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: decode a secret word with an inverse.",
        ], 20),
        ("bullets", [
            "A⁻¹ undoes A. It exists exactly when det A ≠ 0.",
            "For 2 × 2: swap, change signs, divide by the determinant. For larger matrices: row operations.",
            "The solution of Ax = b is A⁻¹b, and (AB)⁻¹ = B⁻¹A⁻¹.",
            "Next: **Lesson 5.4**, eigenvalues and eigenvectors.",
        ], 20),
    ], notes="""
[15:45–16:25] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and use an inverse to decode a secret word.
To sum up: the inverse undoes a matrix, and it exists exactly when the determinant is not 0. Swap, change signs, divide. And the inverse of a product reverses the order.
Next is the last lesson on linear algebra: eigenvalues and eigenvectors.""")
    return d


# ------------------------------------------------------------------ Lesson 5.4
def lesson_5_4():
    d = Deck(COURSE, "Eigenvalues and eigenvectors", "Week 5 · Lesson 5.4")
    secs = ["Directions that do not turn", "Finding eigenvalues", "Repeating the same step"]
    S = mat((2, 1), (1, 2))

    d.title_slide("Eigenvalues and Eigenvectors", TOPIC, notes="""
[0:00–0:30] Welcome to Lesson 5.4, the last lesson on linear algebra. The names sound difficult, but the idea is simple. Most vectors change direction when a matrix acts on them. A few don't. Those few tell you a lot about the matrix.
By the end you should be able to explain, in your own words, what an eigenvector and an eigenvalue are.""")

    d.outline(secs, notes="""
[0:30–0:45] Three parts: what eigenvectors and eigenvalues mean, how to find them for a small matrix, and what happens when you repeat the same step many times.""")

    d.frame("Directions that do not turn", [
        ("cols", [
            ("plot", 3.2, dict(x=(-1, 4), y=(-1.5, 3.5), arrows=[(O, (2, 1), ORANGE_INK), (O, (1, 0), MAROON)], tick=0,
                               labels=[(0.75, -0.45, "v", MAROON), (2.5, 1.25, "Av", ORANGE_INK)], aspect=1.0)),
            ("text", "v = (1, 0) goes to (2, 1). It is **turned**.", 19),
        ], [
            ("plot", 3.2, dict(x=(-1, 4), y=(-1.5, 3.5), dashes=[((-1, -1), (3.5, 3.5))], arrows=[(O, (3, 3), ORANGE_INK), (O, (1, 1), MAROON)], tick=0,
                               labels=[(1.3, 0.6, "v", MAROON), (3.3, 2.4, "Av", ORANGE_INK)], aspect=1.0)),
            ("text", "v = (1, 1) goes to (3, 3). It **stays on its line**, 3 times as long.", 19),
        ]),
        ("eq", "A = " + S, "the matrix A", 24),
    ], section=secs[0], notes="""
[0:45–2:00] Take the matrix 2, 1, 1, 2, and let it act on two vectors.
On the left, the vector 1, 0 goes to 2, 1. It gets longer, and it also turns. That's what usually happens.
On the right, the vector 1, 1 goes to 3, 3. It's 3 times as long, but it points in exactly the same direction. It stays on its own line. For this vector, the whole matrix does the same as multiplying by the number 3.
That's a special direction, and it has a name.""")

    d.frame("Eigenvector and eigenvalue", [
        ("block", "block", "A nonzero vector v is an eigenvector of A if", [
            ("eq", r"A\mathbf{v} = \lambda\mathbf{v}", "Av = λv"),
            "for some number λ (*lambda*). That number is its **eigenvalue**: how much A stretches that direction.",
        ], 21),
        ("bullets", [
            "For the matrix on the last slide, (1, 1) has eigenvalue **3**.",
            "(1, −1) goes to (1, −1), so it has eigenvalue **1**.",
            "The German word *eigen* means “own”: these are the matrix's own directions.",
        ], 20),
    ], section=secs[0], notes="""
[2:00–3:15] A nonzero vector v is an eigenvector of A if A v equals lambda times v, for some number lambda. Lambda is a Greek letter, and that number is called the eigenvalue. It tells you how much the matrix stretches that direction.
So for our matrix, 1, 1 is an eigenvector with eigenvalue 3. And there's another one. The vector 1, negative 1 goes to itself. That's also an eigenvector, with eigenvalue 1.
Eigen is German for own. These are the matrix's own directions.""")

    d.frame("Is it an eigenvector?", [
        ("eq", "A = " + mat((4, 1), (2, 3)), "the matrix A", 26),
        ("table", ["v", "Av", "A multiple of v?", "Eigenvalue"], [
            ["(1, 1)", "(5, 5)", "yes: 5 (1, 1)", "**5**"],
            ["(1, −2)", "(2, −4)", "yes: 2 (1, −2)", "**2**"],
            ["(1, 0)", "(4, 2)", "no", "none"],
        ], [2.4, 2.8, 4.2, 2.7]),
        ("text", "Multiply, then ask: is the result a multiple of v?", 21),
    ], section=secs[0], notes="""
[3:15–4:15] To test a vector, just multiply and look. Here's a new matrix: 4, 1, 2, 3.
1, 1 goes to 5, 5. That's 5 times 1, 1. Yes, with eigenvalue 5.
1, negative 2 goes to 2, negative 4. That's 2 times the vector. Yes, with eigenvalue 2.
1, 0 goes to 4, 2. No number times 1, 0 gives 4, 2. So it's not an eigenvector.""")

    d.frame("Reading an eigenvalue", [
        ("table", ["Eigenvalue", "What happens to the eigenvector"], [
            ["λ > 1", "it is stretched"],
            ["λ = 1", "it does not change"],
            ["0 < λ < 1", "it shrinks"],
            ["λ = 0", "it is sent to the zero vector"],
            ["λ < 0", "it points the opposite way, scaled by the size of λ"],
        ], [3.6, 8.5]),
        ("block", "alert", "The zero vector does not count", [
            "A0 = λ0 is true for every λ, so an eigen**vector** is never 0. An eigen**value** may be 0.",
        ], 20),
    ], section=secs[0], notes="""
[4:15–5:15] The eigenvalue tells you what happens along that direction. Bigger than 1: it's stretched. Exactly 1: nothing changes. Between 0 and 1: it shrinks. 0: it's sent to the zero vector. Negative: it flips around and points the opposite way.
One rule to remember. The zero vector is never an eigenvector, because it would work for every lambda and tell you nothing. But the number 0 can be an eigenvalue.""")

    d.frame("Matrices you already know", [
        ("cols", [
            ("cols", [("eq", mat((2, 0), (0, 2)), "scaling", 26)], [("text", "**Scaling**: every nonzero vector is an eigenvector, λ = 2.", 19)]),
            ("cols", [("eq", mat((1, 0), (0, -1)), "reflection", 26)], [("text", "**Reflection**: the x-axis stays (λ = 1), the y-axis flips (λ = −1).", 19)]),
        ], [
            ("cols", [("eq", mat((0, -1), (1, 0)), "rotation", 26)], [("text", "**Quarter turn**: everything turns. No real eigenvectors.", 19)]),
        ]),
        ("block", "block", "Theorem: an eigenvector is really a direction", [
            "If v is an eigenvector, so is cv for every c ≠ 0, with the same eigenvalue.",
            "**Why**: A(cv) = c(Av) = c(λv) = λ(cv)",
        ], 20),
    ], section=secs[0], notes="""
[5:15–6:45] Test your understanding on matrices from last week. Scaling by 2: every vector keeps its direction, so every nonzero vector is an eigenvector, with eigenvalue 2.
The reflection across the x-axis: vectors on the x-axis stay where they are, eigenvalue 1. Vectors on the y-axis flip, eigenvalue negative 1.
The quarter turn: every vector turns. So there are no real eigenvectors at all.
And a small theorem. If v is an eigenvector, so is any multiple of it, with the same eigenvalue. So 1, 1 and 2, 2 and negative 5, negative 5 are all the same answer. An eigenvector is really a direction.""")

    d.frame("Theorem: where eigenvalues come from", [
        ("eq", r"A\mathbf{v} = \lambda\mathbf{v} \quad\Rightarrow\quad (A - \lambda I)\mathbf{v} = \mathbf{0}", "(A − λI)v = 0", 28),
        ("text", "We need a solution v that is **not** 0. By Lesson 5.3, one exists exactly when", 21),
        ("eq", r"\det(A - \lambda I) = 0", "det(A − λI) = 0", 30),
        ("text", "For a 2 × 2 matrix this is a quadratic equation:", 21),
        ("eq", r"\lambda^2 - (a + d)\lambda + (ad - bc) = 0", "λ² − (a + d)λ + (ad − bc) = 0", 28),
    ], section=secs[1], notes="""
[6:45–8:00] How do you find eigenvalues without guessing? Move everything to one side. A minus lambda I, times v, equals zero.
The zero vector always solves that, but we don't want it. We want another solution. Remember the four statements from the last lesson. A nonzero solution exists exactly when the determinant is 0.
So: the eigenvalues are the numbers that make the determinant of A minus lambda I equal to 0. For a 2 by 2 matrix, that's a quadratic equation, and you can solve those since Week 3.
For anything larger, let the computer do it. What matters most in this lesson is what the numbers mean.""")

    d.frame("Example: eigenvalues, then eigenvectors", [
        ("eq", det((r"4 - \lambda", 1), (2, r"3 - \lambda")) + r" = (4 - \lambda)(3 - \lambda) - 2 = \lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2)", "(λ − 5)(λ − 2)", 24),
        ("cols", [
            ("block", "example", "λ = 5", [
                ("eq", mat((-1, 1), (2, -2)) + col("x", "y") + " = " + col(0, 0), "−x + y = 0"),
                "y = x.   Take **(1, 1)**.",
            ], 20),
        ], [
            ("block", "example", "λ = 2", [
                ("eq", mat((2, 1), (2, 1)) + col("x", "y") + " = " + col(0, 0), "2x + y = 0"),
                "y = −2x.   Take **(1, −2)**.",
            ], 20),
        ]),
        ("text", "These are the two eigenvectors we found by testing.", 20),
    ], section=secs[1], notes="""
[8:00–9:45] Here's the matrix 4, 1, 2, 3 again. Subtract lambda from the diagonal entries and take the determinant. 4 minus lambda times 3 minus lambda, minus 2. Multiply out: lambda squared minus 7 lambda plus 10. That factors, so the eigenvalues are 5 and 2.
Now find a vector for each one. For lambda equals 5, both rows say that y equals x. Any vector like that will do, so take 1, 1. For lambda equals 2, both rows say y is negative 2x. Take 1, negative 2.
Those are the same vectors we tested before. Notice that the two rows always say the same thing. If they don't, check your eigenvalue.""")

    d.frame("Theorem: quick checks", [
        ("bullets", [
            "2 × 2: the eigenvalues **add up** to a + d and **multiply** to det A.",
            "Zeros below the diagonal: the eigenvalues are the **diagonal entries**.",
            "0 is an eigenvalue exactly when A has **no inverse**.",
            "Symmetric matrix: the eigenvalues are real, and eigenvectors with different eigenvalues are **perpendicular**.",
        ], 20),
        ("cols", [
            ("eq", mat((4, 1), (2, 3)), "first matrix", 24),
            ("text", "5 + 2 = 4 + 3   and   5 · 2 = 12 − 2", 19),
        ], [
            ("eq", S, "symmetric matrix", 24),
            ("text", "Symmetric:   (1, 1) · (1, −1) = 0", 19),
        ]),
    ], section=secs[1], notes="""
[9:45–11:00] Some quick checks. For a 2 by 2 matrix, the eigenvalues add up to the sum of the diagonal, and they multiply to the determinant. 5 plus 2 is 7, and so is 4 plus 3. 5 times 2 is 10, the determinant.
If there are zeros below the diagonal, you can read the eigenvalues off the diagonal.
0 is an eigenvalue exactly when the matrix has no inverse.
And symmetric matrices are especially nice. Their eigenvalues are always real, and eigenvectors with different eigenvalues are perpendicular. Our first matrix is symmetric, and 1, 1 dot 1, negative 1 is 0.""")

    d.frame("Theorem: powers of a matrix", [
        ("block", "block", "If Av = λv, then", [
            ("eq", r"A^k\mathbf{v} = \lambda^k\mathbf{v} \qquad k = 1, 2, 3, \dots", "Aᵏv = λᵏv"),
            "**Why**: each multiplication by A gives one more factor λ.",
        ], 21),
        ("block", "example", "A high power without the work", [
            ("eq", S + "^4" + col(1, 1) + " = 3^4" + col(1, 1) + " = " + col(81, 81), "(81, 81)"),
        ], 20),
    ], section=secs[2], notes="""
[11:00–11:50] Eigenvectors are most useful when you repeat a step. Apply A once to an eigenvector, and it's multiplied by lambda. Apply it again, and it's multiplied by lambda again. After k steps, lambda to the k.
So the fourth power of this matrix, applied to 1, 1, is just 3 to the fourth, 81, times 1, 1. You never have to multiply the matrices.""")

    d.frame("Example: where does it settle?", [
        ("cols", [
            ("text", "Each month, app X keeps 90% of its users and loses 10% to app Y. App Y keeps 80% and loses 20% to app X.", 19),
            ("eq", mat(("0.9", "0.2"), ("0.1", "0.8")) + col(200, 100) + " = " + col(200, 100), "(200, 100) does not change", 26),
            ("text", "(200, 100) is an eigenvector with **λ = 1**: it never changes.", 19),
        ], [
            ("table", ["Month", "App X", "App Y"], [
                ["0", "150", "150"],
                ["1", "165", "135"],
                ["2", "175.5", "124.5"],
                ["12", "199.3", "100.7"],
            ], [1.8, 1.95, 1.95]),
        ]),
        ("eq", r"\begin{bmatrix} 150 \\ 150 \end{bmatrix} = \begin{bmatrix} 200 \\ 100 \end{bmatrix} + \begin{bmatrix} -50 \\ 50 \end{bmatrix} \qquad \text{after } k \text{ months:} \quad \begin{bmatrix} 200 \\ 100 \end{bmatrix} + 0.7^k \begin{bmatrix} -50 \\ 50 \end{bmatrix}", "the second part shrinks", 22),
        ("text", "The second part has eigenvalue 0.7, so it fades away. The apps settle at **200 and 100**.", 19),
    ], section=secs[2], notes="""
[11:50–13:30] Here's a full example. 300 people use one of two apps. Every month, app X keeps 90 percent of its users, and 10 percent move to app Y. App Y keeps 80 percent, and 20 percent move to X. One month is one multiplication by this matrix.
Start with 150 each. After a month, 165 and 135. Then about 175 and 125. After a year, almost exactly 200 and 100. Why there?
Because 200, 100 is an eigenvector with eigenvalue 1. Once you're there, nothing changes.
And why does it get there? Split the start into two eigenvectors. The second part has eigenvalue 0.7. Every month it shrinks to 70 percent of its size, so it fades away. Only 200, 100 is left.""")

    d.frame("AI connection: ranking web pages", [
        ("cols", [
            ("text", "A person clicks links at random. Page A links to B and C, B links to C, and C links to A.", 20),
            ("eq", mat((0, 0, 1), ("0.5", 0, 0), ("0.5", 1, 0)) + col(2, 1, 2) + " = " + col(2, 1, 2), "(2, 1, 2) does not change", 26),
            ("text", "Each column shows where the clicks from one page go.", 18),
        ], [
            ("bullets", [
                "(2, 1, 2) is an eigenvector with λ = 1.",
                "In the long run, A and C get twice as many visits as B, so they **rank higher**.",
                "Google's original PageRank used this idea, with a few additions, on millions of pages.",
            ], 20),
        ]),
    ], notes="""
[13:30–14:40] This idea was behind early web search. Imagine a person who keeps clicking links at random. Page A links to B and C, so half of its clicks go to each. Page B links only to C. Page C links only to A. Put that in a matrix, one column per page.
Now look for the vector that doesn't change. It's 2, 1, 2. That's an eigenvector with eigenvalue 1. In the long run, pages A and C get twice as many visits as page B, so they rank higher.
Google's original PageRank used this idea, with a few additions, on a matrix with millions of pages.""")

    d.frame("Eigenvalues in Python", [
        ("cols", [
            ("bullets", [
                "`np.linalg.eig` returns the eigenvalues and the eigenvectors.",
                "Each eigenvector is a **column**, scaled to length 1.",
                "Divide by its first entry to see the familiar vector.",
            ], 20),
        ], [
            ("code", "import numpy as np\n\nA = np.array([[4, 1], [2, 3]])\nvalues, vectors = np.linalg.eig(A)\nprint(values.real)\nfor i in range(2):\n    v = vectors[:, i].real\n    print(v / v[0])", "[5. 2.]\n[1. 1.]\n[ 1. -2.]"),
        ]),
    ], notes="""
[14:40–15:20] In Python, np dot linalg dot eig gives you both: the eigenvalues, and a matrix with the eigenvectors in its columns. Columns, not rows. Newer versions of NumPy write the answers as complex numbers, so dot real keeps just the real part.
NumPy scales each eigenvector to length 1, so the numbers can look strange. Divide by the first entry, and you see 1, 1 and 1, negative 2 again.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: rank three web pages.",
        ], 20),
        ("bullets", [
            "An eigenvector keeps its direction: Av = λv. The eigenvalue λ tells how much it is stretched.",
            "The eigenvalues solve det(A − λI) = 0.",
            "Repeating a step k times multiplies an eigenvector by λᵏ.",
            "Then take the **Week 5 practice quiz**. Next week: calculus.",
        ], 20),
    ], notes="""
[15:20–16:00] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and rank three web pages with an eigenvector.
To sum up: an eigenvector is a direction that a matrix doesn't turn, and the eigenvalue says how much it's stretched. When you repeat a step, eigenvectors show you where things are going.
Then take the Week 5 practice quiz. That completes linear algebra. Next week we start calculus. See you there.""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for build, name in [(lesson_5_1, "week05-lesson5-1-systems-of-linear-equations.pptx"),
                        (lesson_5_2, "week05-lesson5-2-determinants.pptx"),
                        (lesson_5_3, "week05-lesson5-3-matrix-inverses.pptx"),
                        (lesson_5_4, "week05-lesson5-4-eigenvalues-and-eigenvectors.pptx")]:
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
