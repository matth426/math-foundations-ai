"""Build the three Week 2 lesson decks (Topic 2, part 1: sets and logic).

    python tools/slides/build_week02.py

Writes weeks/week-02/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 9-12 minutes.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from beamer_theme import Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-02" / "slides"
TOPIC = "Week 2 · Discrete and Algebraic Foundations"


# ------------------------------------------------------------------ Lesson 2.1
def lesson_2_1():
    d = Deck(COURSE, "Sets and subsets", "Week 2 · Lesson 2.1")
    secs = ["What is a set?", "Describing sets", "Empty set, universal set, cardinality",
            "Subsets", "How many subsets?"]

    d.title_slide("Sets and Subsets", TOPIC, notes="""
[0:00–0:30] Welcome to Week 2. We're starting Topic 2, Discrete and Algebraic Foundations, and the very first idea is the set.
Sets are the simplest way to say "these things belong together", and AI systems use them everywhere: vocabularies, labels, groups of features.
By the end of this video you should be able to describe sets and subsets using correct notation.""")

    d.outline(secs, notes="""
[0:30–0:45] Five parts: what a set is, two ways to describe one, three special ideas (the empty set, the universal set and cardinality), subsets, and how many subsets a set has.""")

    d.frame("What is a set?", [
        ("bullets", [
            "A **set** is a well-defined collection of distinct objects, called its **elements**.",
            "**Well-defined**: we can always tell whether an object belongs. \"The even numbers from 1 to 10\" is a set; \"the good numbers\" is not.",
        ], 21),
        ("eq", r"A = \{2, 4, 6, 8, 10\} \qquad 6 \in A \qquad 7 \notin A", "A = {2, 4, 6, 8, 10}   6 ∈ A   7 ∉ A", 28),
        ("block", "block", "Two rules", [
            "**Order does not matter** and **repeats do not count**:",
            ("eq", r"\{1, 2, 3\} = \{3, 1, 2\} = \{1, 1, 2, 3, 3\}", "{1, 2, 3} = {3, 1, 2} = {1, 1, 2, 3, 3}"),
        ]),
    ], section=secs[0], notes="""
[0:45–2:00] A set is a well-defined collection of distinct objects. The objects are called elements, or members.
Well-defined means that for any object, we can say clearly whether it's in the set or not. The even numbers from 1 to 10: clear. The good numbers: that's opinion, so it's not a set.
We name sets with capital letters and list elements in braces. A is 2, 4, 6, 8, 10.
The symbol that looks like a rounded E means "is an element of". 6 is an element of A. With a slash through it, "is not an element of": 7 is not in A.
Two rules to remember: order does not matter, and repeats do not count. 1, 2, 3 is the same set as 3, 1, 2, and the same as 1, 1, 2, 3, 3.""")

    d.frame("Two ways to describe a set", [
        ("cols", [
            ("block", "block", "Roster form", ["List every element:", ("eq", r"E = \{2, 4, 6, 8\}", "E = {2, 4, 6, 8}")], 20),
        ], [
            ("block", "block", "Set-builder form", ["State the rule. Read | as \"such that\":",
                                                    ("eq", r"E = \{\, x \mid x \text{ even},\ 0 < x < 10 \,\}", "E = {x | x even, 0 < x < 10}")], 20),
        ]),
        ("table", ["Symbol", "Set", "Elements"], [
            ["ℕ", "Natural numbers", "1, 2, 3, …"],
            ["ℤ", "Integers", "…, −2, −1, 0, 1, 2, …"],
            ["ℚ", "Rational numbers", "fractions such as 1/2 and −3/4"],
            ["ℝ", "Real numbers", "every point on the number line, including √2 and π"],
        ], [1.6, 3.4, 7.1]),
    ], section=secs[1], notes="""
[2:00–3:15] There are two ways to describe a set. Roster form lists every element: E is 2, 4, 6, 8.
Set-builder form states the rule the elements follow: E is the set of x such that x is even and between 0 and 10. The vertical bar is read "such that".
Set-builder form is handy when a set is large or infinite, like all real numbers greater than 5.
Here are four number sets you'll see all semester: the natural numbers N, the integers Z, the rationals Q, which are fractions, and the real numbers R, every point on the number line.""")

    d.frame("Empty set, universal set and cardinality", [
        ("bullets", [
            "The **empty set** ∅ has no elements. Example: the months with 32 days.",
            "The **universal set** U contains every object under discussion. For the digits, U = {0, 1, …, 9}.",
            "The **cardinality** |A| is the number of elements in A.",
        ], 21),
        ("eq", r"|\{2, 4, 6, 8, 10\}| = 5 \qquad |\varnothing| = 0 \qquad |\{a, b, b, c\}| = 3", "|{2, 4, 6, 8, 10}| = 5   |∅| = 0   |{a, b, b, c}| = 3", 26),
        ("block", "alert", "Watch out", ["Repeats do not count, so |{a, b, b, c}| is 3, not 4. And {∅} is **not** empty: it has one element."], 19),
    ], section=secs[2], notes="""
[3:15–4:30] Three special ideas. The empty set, written as a circle with a slash, has no elements at all. The set of months with 32 days is empty.
The universal set U contains everything we're talking about. If we're talking about digits, U is 0 through 9.
And the cardinality of A, written with vertical bars, is the number of elements in A. This set has 5 elements. The empty set has cardinality 0.
Watch out: a, b, b, c has cardinality 3, because the repeated b doesn't count. And a set containing the empty set is not empty. It has one element.""")

    d.frame("Subsets", [
        ("bullets", [
            "A ⊆ B (**subset**): **every** element of A is also in B.",
            "A ⊂ B (**proper subset**): A ⊆ B and B has at least one element not in A.",
            "**Equal sets**: A = B exactly when A ⊆ B and B ⊆ A.",
        ], 21),
        ("block", "example", "Worked example: B = {1, 2, 3, 4}", [
            "{1, 3} ⊆ B, and in fact {1, 3} ⊂ B.        {1, 5} ⊄ B, because 5 ∉ B.",
            "B ⊆ B: every set is a subset of itself.     ∅ ⊆ B: the empty set is a subset of every set.",
        ], 19),
    ], section=secs[3], notes="""
[4:30–6:15] A is a subset of B when every element of A is also an element of B. We write it with this rounded symbol with a line under it.
If, on top of that, B has at least one element that A doesn't, A is a proper subset, written without the line.
Two sets are equal exactly when each is a subset of the other.
Take B equals 1, 2, 3, 4. 1, 3 is a subset, and a proper one. 1, 5 is not a subset, because 5 isn't in B. One missing element is enough to fail.
B is a subset of itself, but not a proper subset. And the empty set is a subset of every set: it has no element that could fail the test.""")

    d.frame("How many subsets?", [
        ("bullets", ["Each element is either **in** or **out** of a subset: two choices per element."], 21),
        ("eq", r"2 \times 2 \times \cdots \times 2 = 2^n \text{ subsets}", "2 × 2 × … × 2 = 2ⁿ subsets", 28),
        ("block", "example", "Example: {a, b, c} has 2³ = 8 subsets", [
            "∅,  {a},  {b},  {c},  {a, b},  {a, c},  {b, c},  {a, b, c}",
        ], 20),
        ("text", "The set of all subsets of A is called the **power set** of A.", 19),
    ], section=secs[4], notes="""
[6:15–7:30] How many subsets does a set have? Each element has two choices: it's either in the subset or out. With n elements, that's 2 times 2 times 2, n times: 2 to the n.
For a, b, c, that's 2 cubed, 8 subsets: the empty set, three single elements, three pairs, and the whole set.
The set of all subsets is called the power set.""")

    d.frame("AI connection: sets of words, sets of labels", [
        ("bullets", [
            "A text classifier keeps a **vocabulary**: the set of words it knows.",
            "A message becomes the **set of words** it contains. Is it a subset of the vocabulary?",
            "The possible answers form a set too: {spam, not spam}.",
            "Choosing which **features** a model uses = choosing a subset. 10 features give 2¹⁰ = 1024 choices.",
        ], 21),
    ], notes="""
[7:30–8:30] Where do sets show up in AI? A text classifier keeps a vocabulary, the set of words it knows. Each message becomes the set of words it contains, and we can ask whether that set is a subset of the vocabulary.
The answers the classifier can give form a set too: spam or not spam.
And when we choose which input features a model should use, every possible choice is a subset of the features. With 10 features, there are 2 to the 10, 1024, possible choices.""")

    d.frame("Python sets", [
        ("cols", [
            ("bullets", [
                "Braces make a set; repeats vanish.",
                "`in` is ∈, `len` is |A|.",
                "`<=` is ⊆ and `<` is ⊂.",
                "`set()` is the empty set.",
            ], 20),
        ], [
            ("code", "A = {2, 4, 6, 8, 10}\nprint(6 in A, 7 in A)\nprint(len({\"a\", \"b\", \"b\", \"c\"}))\nprint({1, 3} <= {1, 2, 3, 4})", "True False\n3\nTrue"),
        ]),
    ], notes="""
[8:30–9:30] On the lesson page, the Python tutorial uses Python's built-in sets. Braces make a set, and repeated elements disappear automatically.
The keyword in tests membership, len gives the cardinality, less-than-or-equal tests subset, and less-than tests proper subset. set with empty parentheses is the empty set.
Here: 6 is in A, 7 is not; a, b, b, c has 3 elements; and 1, 3 is a subset of 1, 2, 3, 4.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Answer **Check your understanding**, then run the **Python tutorial** and finish **Your turn**: is a message a subset of a vocabulary?",
        ], 20),
        ("bullets", [
            "Sets: elements, roster and set-builder form, ∅, U and |A|.",
            "Subsets ⊆ and proper subsets ⊂; a set with n elements has 2ⁿ subsets.",
            "Next: **Lesson 2.2**, combining sets with operations and Venn diagrams.",
        ], 20),
    ], notes="""
[9:30–10:15] Now it's your turn. On the lesson page, answer the check questions, then run the Python tutorial. The Your turn exercise asks whether a message's words form a subset of a vocabulary.
To sum up: a set is a well-defined collection; we write it in roster or set-builder form; we met the empty set, the universal set and cardinality; and we saw subsets and the 2 to the n rule.
Next, in Lesson 2.2, we'll combine sets with operations and draw them with Venn diagrams.""")
    return d


# ------------------------------------------------------------------ Lesson 2.2
def lesson_2_2():
    d = Deck(COURSE, "Set operations and Venn diagrams", "Week 2 · Lesson 2.2")
    secs = ["Venn diagrams", "Union and intersection", "Difference and complement",
            "Combining operations", "Counting with Venn diagrams"]
    ex = {"A-B": "2, 4, 8, 10", "AB": "6", "B-A": "3, 9", "out": "1, 5, 7"}

    d.title_slide("Set Operations and Venn Diagrams", TOPIC, notes="""
[0:00–0:30] Welcome to Lesson 2.2. Last time we described sets. Today we combine them, with union, intersection, difference and complement, and we draw each one with a Venn diagram.
By the end you should be able to perform these operations and represent them with Venn diagrams.""")

    d.outline(secs, notes="""
[0:30–0:45] Five parts: Venn diagrams, union and intersection, difference and complement, combining operations, and counting with Venn diagrams.""")

    d.frame("Venn diagrams", [
        ("cols", [
            ("bullets", [
                "The rectangle is the universal set U; each set is a circle.",
                "The overlap holds the elements in **both** sets.",
                "Running example:",
            ], 20),
            ("eq", r"U = \{1, \ldots, 10\}", "U = {1, …, 10}", 24),
            ("eq", r"A = \{2, 4, 6, 8, 10\}", "A = {2, 4, 6, 8, 10}", 24),
            ("eq", r"B = \{3, 6, 9\}", "B = {3, 6, 9}", 24),
        ], [
            ("venn", "", 3.3, ex),
        ]),
    ], section=secs[0], notes="""
[0:45–2:00] A Venn diagram draws the universal set as a rectangle, and each set as a circle inside it. Where two circles overlap, the elements belong to both.
Our running example: U is 1 to 10. A is the even numbers, 2, 4, 6, 8, 10. B is the multiples of 3: 3, 6, 9.
Let's place each number. 6 is in both, so it goes in the overlap. 2, 4, 8, 10 are only in A. 3 and 9 are only in B. And 1, 5 and 7 are in neither, so they sit outside both circles.""")

    d.frame("Union and intersection", [
        ("cols", [
            ("venn", "AuB", 2.3),
            ("eq", r"A \cup B = \{2, 3, 4, 6, 8, 9, 10\}", "A ∪ B = {2, 3, 4, 6, 8, 9, 10}", 22),
            ("text", "**Union**: in A **or** in B (or both).", 19),
        ], [
            ("venn", "AB", 2.3),
            ("eq", r"A \cap B = \{6\}", "A ∩ B = {6}", 22),
            ("text", "**Intersection**: in A **and** in B.", 19),
        ]),
    ], section=secs[1], notes="""
[2:00–3:15] The union of A and B, written with a cup, contains everything in A or in B, or both. In the diagram, both circles are shaded. For our example: 2, 3, 4, 6, 8, 9, 10. Notice that 6 appears only once.
The intersection, written with an upside-down cup, contains only the elements in A and in B. Only the overlap is shaded. Here, that's just 6.
A memory trick: union is the U shape, like a cup that holds everything.""")

    d.frame("Difference and complement", [
        ("cols", [
            ("venn", "A-B", 2.3),
            ("eq", r"A - B = \{2, 4, 8, 10\}", "A − B = {2, 4, 8, 10}", 22),
            ("text", "**Difference**: in A but **not** in B. Note B − A = {3, 9}.", 19),
        ], [
            ("venn", "A'", 2.3),
            ("eq", r"A' = \{1, 3, 5, 7, 9\}", "A′ = {1, 3, 5, 7, 9}", 22),
            ("text", "**Complement**: in U but **not** in A.", 19),
        ]),
        ("text", "Sets with no common element are **disjoint**: A ∩ B = ∅.", 19),
    ], section=secs[2], notes="""
[3:15–4:45] The difference A minus B contains what's in A but not in B: take circle A and remove the overlap. Here: 2, 4, 8, 10. Be careful: B minus A is different. It's 3 and 9.
The complement of A, written A prime, is everything in the universal set that's not in A. Everything outside circle A is shaded: 1, 3, 5, 7, 9. The complement always depends on what U is.
And one more word: two sets with no elements in common are called disjoint. Their intersection is the empty set. The even digits and the odd digits are disjoint.""")

    d.frame("De Morgan's laws for sets", [
        ("bullets", ["Work inside parentheses first. With the running example:"], 20),
        ("eq", r"(A \cup B)' = \{1, 5, 7\} \qquad A' \cap B' = \{1, 5, 7\}", "(A ∪ B)′ = {1, 5, 7}   A′ ∩ B′ = {1, 5, 7}", 26),
        ("block", "block", "De Morgan's laws for sets", [
            ("eq", r"(A \cup B)' = A' \cap B' \qquad (A \cap B)' = A' \cup B'", "(A ∪ B)′ = A′ ∩ B′   (A ∩ B)′ = A′ ∪ B′"),
            "\"Not in (A or B)\" is the same as \"not in A and not in B.\" We meet these laws again in logic.",
        ], 19),
    ], section=secs[3], notes="""
[4:45–6:00] We can chain operations. As in arithmetic, work inside parentheses first.
The complement of A union B: the union is 2, 3, 4, 6, 8, 9, 10, so what's left in U is 1, 5, 7.
A prime intersect B prime: the odd numbers, intersected with the non-multiples of 3. Also 1, 5, 7. Both give the region outside both circles.
That's no accident. It's De Morgan's law: the complement of a union is the intersection of the complements, and the complement of an intersection is the union of the complements. In words: not in A or B means not in A and not in B. We'll see the same law in logic next lesson.""")

    d.frame("Counting with Venn diagrams", [
        ("bullets", ["Adding |A| and |B| counts the overlap twice, so subtract it once:"], 20),
        ("eq", r"|A \cup B| = |A| + |B| - |A \cap B|", "|A ∪ B| = |A| + |B| − |A ∩ B|", 30),
        ("text", "Running example: |A ∪ B| = 5 + 3 − 1 = 7. ✓", 20),
    ], section=secs[4], notes="""
[6:00–6:45] Venn diagrams also help us count. If we add the sizes of A and B, the elements in the overlap get counted twice. So we subtract the overlap once.
The size of A union B equals size of A plus size of B minus size of A intersect B.
Check: 5 plus 3 minus 1 is 7, and A union B does have 7 elements.""")

    d.frame("Worked example: a viewing survey", [
        ("cols", [
            ("text", "50 users: 30 watched a comedy (C), 20 a drama (D), 8 both. Fill from the **inside out**:", 19),
            ("bullets", [
                "Both: 8",
                "Comedy only: 30 − 8 = 22",
                "Drama only: 20 − 8 = 12",
                "At least one: 30 + 20 − 8 = 42",
                "Neither: 50 − 42 = 8",
            ], 19),
        ], [
            ("venn", "", 3.0, {"A-B": "22", "AB": "8", "B-A": "12", "out": "8 neither"}),
            ("text", "Circle A = comedy, circle B = drama. The numbers are counts.", 16),
        ]),
    ], section=secs[4], notes="""
[6:45–8:15] Here's a typical problem. A streaming service surveys 50 users. 30 watched a comedy, 20 a drama, and 8 watched both.
Always fill the diagram from the inside out. Start with the overlap: 8.
Comedy only is 30 minus 8, 22. Drama only is 20 minus 8, 12.
At least one is 30 plus 20 minus 8, which is 42. And neither is 50 minus 42: 8 users.
Notice the numbers in this diagram are counts of users, not elements.""")

    d.frame("AI connection: filters and data splits", [
        ("bullets", [
            "Search filter \"python AND beginner\" → **intersection**; \"python OR statistics\" → **union**.",
            "Recommend what a similar user liked that you haven't seen → **difference**.",
            "Training and test sets must be **disjoint**: Train ∩ Test = ∅.",
        ], 21),
    ], notes="""
[8:15–9:15] Set operations are everywhere in AI systems. A search filter for python and beginner returns an intersection. Python or statistics returns a union.
A simple recommender suggests what a similar user liked, minus what you've already seen: a difference.
And when we test a model, the training set and the test set must be disjoint. If they overlap, the test only checks what the model has already seen.""")

    d.frame("Python set operations", [
        ("cols", [
            ("table", ["Math", "Python"], [
                ["A ∪ B", "`A | B`"], ["A ∩ B", "`A & B`"], ["A − B", "`A - B`"],
                ["A′", "`U - A`"], ["disjoint?", "`A.isdisjoint(B)`"],
            ], [2.2, 3.4]),
        ], [
            ("code", "U = set(range(1, 11))\nA = {2, 4, 6, 8, 10}\nB = {3, 6, 9}\nprint(A & B)\nprint(U - (A | B))", "{6}\n{1, 5, 7}"),
        ]),
    ], notes="""
[9:15–10:00] In Python, each operation has an operator. The vertical bar is union, the ampersand is intersection, and minus is difference.
Python has no universal set of its own, so the complement is written U minus A.
Here, A and B gives 6, and U minus A union B gives 1, 5, 7, just like our diagram.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding** (match the diagrams, then count), run the **Python tutorial**, and finish **Your turn**: movies two users both liked.",
        ], 20),
        ("bullets", [
            "∪ union, ∩ intersection, − difference, ′ complement; disjoint means A ∩ B = ∅.",
            "De Morgan: (A ∪ B)′ = A′ ∩ B′.   Counting: |A ∪ B| = |A| + |B| − |A ∩ B|.",
            "Next: **Lesson 2.3**, propositions, connectives and truth tables.",
        ], 20),
    ], notes="""
[10:00–10:45] Your turn. On the lesson page, match each shaded diagram to its set, work the counting questions, then run the Python tutorial. The Your turn exercise finds the movies two users both liked, and what to suggest to one of them.
In summary: union, intersection, difference, complement, and disjoint sets; De Morgan's laws; and the counting formula.
Next, Lesson 2.3: logic, with propositions, connectives and truth tables.""")
    return d


# ------------------------------------------------------------------ Lesson 2.3
def lesson_2_3():
    d = Deck(COURSE, "Logic and truth tables", "Week 2 · Lesson 2.3")
    secs = ["Propositions", "Connectives", "Truth tables", "Equivalence and De Morgan's laws",
            "Reasoning correctly"]

    d.title_slide("Propositions, Connectives and Truth Tables", TOPIC, notes="""
[0:00–0:30] Welcome to Lesson 2.3. Logic is how a computer, and a careful person, decides whether a statement is true.
Today we build compound statements with connectives and test them with truth tables. By the end you should be able to use logical statements, connectives and truth tables to reason correctly.""")

    d.outline(secs, notes="""
[0:30–0:45] Five parts: propositions, connectives, truth tables, equivalence and De Morgan's laws, and reasoning correctly.""")

    d.frame("Propositions", [
        ("bullets", ["A **proposition** is a declarative sentence that is either **true** (T) or **false** (F), not both."], 21),
        ("table", ["Sentence", "Proposition?"], [
            ["\"7 is a prime number.\"", "Yes, true"],
            ["\"2 + 2 = 5.\"", "Yes, false"],
            ["\"Is it raining?\"", "No, a question"],
            ["\"Close the door.\"", "No, a command"],
            ["\"x + 3 = 7.\"", "No: its truth depends on x"],
        ], [6.5, 5.6]),
    ], section=secs[0], notes="""
[0:45–2:00] A proposition is a declarative sentence that's either true or false, but not both. We name them with small letters like p, q and r.
7 is a prime number: a proposition, and it's true. 2 plus 2 equals 5: also a proposition, just a false one.
"Is it raining?" is a question, and "close the door" is a command. Neither is true or false, so they're not propositions.
And x plus 3 equals 7 is not a proposition either, because its truth depends on x, which we don't know.""")

    d.frame("Logical connectives", [
        ("text", "Let p: \"It is raining\" and q: \"It is cold.\"", 20),
        ("table", ["Connective", "Symbol", "Read as", "True when…"], [
            ["Negation", "¬p", "not p", "p is false"],
            ["Conjunction", "p ∧ q", "p and q", "both are true"],
            ["Disjunction", "p ∨ q", "p or q", "at least one is true"],
            ["Conditional", "p → q", "if p, then q", "not (p true and q false)"],
            ["Biconditional", "p ↔ q", "p if and only if q", "p and q have the same value"],
        ], [2.6, 1.7, 3.3, 4.5]),
        ("text", "In logic, \"or\" is **inclusive**: p ∨ q is true when both are true.", 18),
    ], section=secs[1], notes="""
[2:00–3:30] Connectives join simple propositions into compound ones. Let p be "it is raining" and q be "it is cold".
Negation, not p: it is not raining. True exactly when p is false.
Conjunction, p and q, written with a wedge: true only when both are true.
Disjunction, p or q, written with a vee: true when at least one is true. In logic, or is inclusive, so it's also true when both are.
The conditional, if p then q, with an arrow. And the biconditional, p if and only if q, with a double arrow: true when p and q have the same value.""")

    d.frame("Truth tables", [
        ("bullets", ["List every combination of truth values. n propositions give 2ⁿ rows."], 20),
        ("table", ["p", "q", "¬p", "p ∧ q", "p ∨ q", "p → q", "p ↔ q"], [
            ["T", "T", "F", "T", "T", "T", "T"],
            ["T", "F", "F", "F", "T", "**F**", "F"],
            ["F", "T", "T", "F", "T", "T", "F"],
            ["F", "F", "T", "F", "F", "T", "T"],
        ], None),
    ], section=secs[2], notes="""
[3:30–4:45] A truth table lists every combination of truth values for the simple propositions, and the resulting value of the compound. With two propositions there are 2 squared, 4 rows. With n propositions, 2 to the n.
Read down each column. Not p flips p. And is true only in the first row. Or is false only in the last row.
The conditional is false in just one row: p true and q false. And the biconditional is true when p and q match.""")

    d.frame("Understanding the conditional", [
        ("block", "example", "A promise: \"If you finish the lab (p), then you get a bonus point (q).\"", [
            "The promise is broken only if you finish the lab and get **no** point: p true, q false.",
            "If you don't finish the lab, the promise isn't broken, so p → q counts as true.",
        ], 19),
        ("table", ["Statement", "Form", "Same truth value as p → q?"], [
            ["Converse", "q → p", "No"],
            ["Inverse", "¬p → ¬q", "No"],
            ["Contrapositive", "¬q → ¬p", "**Yes**, always"],
        ], [3.4, 3.2, 5.5]),
    ], section=secs[2], notes="""
[4:45–6:15] The conditional confuses many people, so think of it as a promise. If you finish the lab, then you get a bonus point.
When is the promise broken? Only if you finish the lab and don't get the point. If you don't finish the lab, I haven't broken my promise, whatever happens. That's why p arrow q is true whenever p is false.
From p arrow q we can form three related statements. The converse swaps them: q arrow p. The inverse negates both. The contrapositive does both: not q arrow not p.
Only the contrapositive always has the same truth value as the original. Assuming the converse is a very common mistake.""")

    d.frame("Tautologies and contradictions", [
        ("text", "Build the table one column at a time, from the inside out:", 20),
        ("table", ["p", "q", "p ∧ q", "(p ∧ q) → p", "¬p", "p ∧ ¬p"], [
            ["T", "T", "T", "T", "F", "F"],
            ["T", "F", "F", "T", "F", "F"],
            ["F", "T", "F", "T", "T", "F"],
            ["F", "F", "F", "T", "T", "F"],
        ], None),
        ("bullets", [
            "**Tautology**: true in every row, like (p ∧ q) → p.",
            "**Contradiction**: false in every row, like p ∧ ¬p.",
        ], 20),
    ], section=secs[2], notes="""
[6:15–7:15] For bigger statements, build the table one column at a time, from the inside out.
For p and q, then arrow p: first the p and q column, then the conditional. It comes out true in every row. A statement that's always true is a tautology.
For p and not p: first not p, then the and. It's false in every row. That's a contradiction.""")

    d.frame("Logical equivalence and De Morgan's laws", [
        ("bullets", ["p ≡ q (**logically equivalent**): same truth value in every row."], 20),
        ("block", "block", "De Morgan's laws", [
            ("eq", r"\neg(p \wedge q) \equiv \neg p \vee \neg q \qquad \neg(p \vee q) \equiv \neg p \wedge \neg q", "¬(p ∧ q) ≡ ¬p ∨ ¬q   ¬(p ∨ q) ≡ ¬p ∧ ¬q"),
            "Compare with sets: **and** ↔ ∩, **or** ↔ ∪, **not** ↔ complement.",
        ], 19),
        ("eq", r"p \to q \;\equiv\; \neg p \vee q \;\equiv\; \neg q \to \neg p", "p → q ≡ ¬p ∨ q ≡ ¬q → ¬p", 26),
    ], section=secs[3], notes="""
[7:15–8:30] Two statements are logically equivalent when they have the same truth value in every row of the table.
The most useful are De Morgan's laws. Not, p and q, is equivalent to not p or not q. And not, p or q, is equivalent to not p and not q.
"It's not true that it's raining and cold" means "it's not raining, or it's not cold."
Look back at Lesson 2.2: these are the same laws as for sets. And matches intersection, or matches union, and not matches the complement.
Two more equivalences: p arrow q is the same as not p or q, which is how we'll write it in Python. And it's the same as its contrapositive.""")

    d.frame("Reasoning correctly", [
        ("table", ["Modus ponens ✓", "Modus tollens ✓", "Affirming the consequent ✗"], [
            ["If p, then q.", "If p, then q.", "If p, then q."],
            ["p is true.", "q is false.", "q is true."],
            ["So q is true.", "So p is false.", "So p is true."],
        ], [3.6, 3.6, 4.9]),
        ("gap", 0.15),
        ("text", "Why the last one fails: in row 3 of the table, p → q and q are true but p is false.", 19),
    ], section=secs[4], notes="""
[8:30–9:45] An argument is valid when its conclusion must be true whenever all its premises are true.
Modus ponens: if p then q; p is true; so q is true. Valid.
Modus tollens: if p then q; q is false; so p is false. Also valid. It's really the contrapositive at work.
But affirming the consequent: if p then q; q is true; so p is true. That's not valid. Look at row 3 of the truth table: p arrow q is true and q is true, but p is false.
For example: if a message is spam, it's flagged. This message is flagged. Is it spam? Not necessarily. It could be flagged for another reason.""")

    d.frame("AI connection: message-filter rules", [
        ("text", "w: \"the message contains *winner*\"     c: \"the sender is a contact\"", 20),
        ("eq", r"\text{flag} = w \wedge \neg c", "flag = w ∧ ¬c", 30),
        ("bullets", [
            "Flags only messages that say *winner* **and** come from an unknown sender.",
            "Not flagged: ¬(w ∧ ¬c) ≡ ¬w ∨ c, by De Morgan's law.",
        ], 20),
    ], notes="""
[9:45–10:45] Many AI systems combine model outputs with explicit rules. Let w be "the message contains the word winner", and c be "the sender is in your contacts".
The rule flag equals w and not c flags a message only when it says winner and comes from an unknown sender.
A truth table with 4 rows lists exactly which messages are flagged. And De Morgan tells us when a message is not flagged: when it doesn't say winner, or it comes from a contact.""")

    d.frame("Logic in Python", [
        ("cols", [
            ("bullets", [
                "`True`, `False`, `not`, `and`, `or`.",
                "p ↔ q is `p == q`.",
                "p → q is `(not p) or q`.",
                "`product` lists all the rows.",
            ], 20),
        ], [
            ("code", "from itertools import product\n\nfor p, q in product([True, False], repeat=2):\n    print(p, q, (not p) or q)",
             "True True True\nTrue False False\nFalse True True\nFalse False True"),
        ]),
    ], notes="""
[10:45–11:30] Python has True and False and the connectives not, and, or. The biconditional is just double-equals.
Python has no arrow, so we use the equivalence: not p, or q.
And the product function from itertools lists all the rows of a truth table. This loop prints the conditional's truth table. Only the second row is false, just as we found.""")

    d.frame("Your turn and summary", [
        ("block", "alert", "On the lesson page", [
            "Do **Check your understanding**, run the **Python tutorial**, and finish **Your turn**: code the message-filter rule.",
        ], 20),
        ("bullets", [
            "Propositions; connectives ¬ ∧ ∨ → ↔; truth tables with 2ⁿ rows.",
            "Tautology, contradiction, equivalence; De Morgan's laws; contrapositive ≡ original.",
            "Then take the **Week 2 practice quiz**. Next week: algebra, exponents, logarithms, summation and functions.",
        ], 20),
    ], notes="""
[11:30–12:15] Your turn. On the lesson page, answer the check questions, run the Python tutorial, and code the message-filter rule in the Your turn exercise.
To sum up: propositions, the five connectives, truth tables, tautologies and contradictions, equivalence and De Morgan's laws, and valid reasoning.
Then take the Week 2 practice quiz. Next week we finish Topic 2 with algebra: equations, exponents, logarithms, summation notation and functions. See you there.""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for build, name in [(lesson_2_1, "week02-lesson2-1-sets-and-subsets.pptx"),
                        (lesson_2_2, "week02-lesson2-2-set-operations-and-venn-diagrams.pptx"),
                        (lesson_2_3, "week02-lesson2-3-logic-and-truth-tables.pptx")]:
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
