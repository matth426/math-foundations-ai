"""Build the three Week 1 lesson decks.

    python tools/slides/build_week01.py

Writes weeks/week-01/slides/*.pptx. Speaker notes are the recording script,
with rough timestamps so each video stays around 8-10 minutes.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from beamer_theme import Deck  # noqa: E402

COURSE = "Mathematical Foundations for AI"
OUT = pathlib.Path(__file__).resolve().parents[2] / "weeks" / "week-01" / "slides"


# ------------------------------------------------------------------ Lesson 1.1
def lesson_1_1():
    d = Deck(COURSE, "How this course works", "Week 1 · Lesson 1.1")
    secs = ["What this course is about", "The weekend schedule", "How every lesson works",
            "Grading (suggested scheme)", "Class policies and how to study"]

    d.title_slide("Welcome and How This Course Works", "Week 1 · Course Orientation and Overview", notes="""
[0:00–0:30] Welcome to Mathematical Foundations for AI. I'm [your name], and this is the first lesson of Week 1.
In this short video I'll show you what the course covers, how our weekend sessions are organized, how every lesson works, and how your work is graded.
By the end you should be able to state the class policies for the schedule, grading and attendance.""")

    d.outline(secs, notes="""
[0:30–0:50] Here is the plan for this video: five short parts. First what the course is about, then the schedule,
then the three steps that every lesson follows, then grading, and finally class policies and study tips.""")

    d.frame("What this course is about", [
        ("bullets", [
            "AI and machine learning systems **process information**, **recognize patterns**, **learn from data** and **make predictions**.",
            "Underneath every one of these actions is **mathematics**. This course gives you that language.",
            "We go from sets, logic, algebra and functions to linear algebra, calculus, probability, statistical inference, numerical methods and mathematical modeling.",
        ]),
        ("block", "block", "Our emphasis", [
            "Understanding and problem-solving, not programming skill. Short, guided Python exercises show the mathematics at work.",
        ]),
    ], section=secs[0], notes="""
[0:50–1:50] Artificial intelligence systems do four things: they process information, recognize patterns, learn from data and make predictions.
A computer can't do any of that without mathematics. Mathematics is the language these systems are written in.
We'll start with the foundations, sets, logic, algebra and functions, and build up to linear algebra, calculus, probability, statistics, numerical methods and modeling.
One important point: this is not a programming course. You'll write short, guided Python, but the goal is understanding the mathematics.""")

    d.frame("The course map", [
        ("table", ["Week", "Topic"], [
            ["1", "Course Orientation and Overview"],
            ["2–3", "Discrete and Algebraic Foundations"],
            ["4–5", "Linear Algebra"],
            ["6–8", "Calculus"],
            ["9", "**Midterm assessment** (Topics 1 to 4)"],
            ["10–11", "Probability"],
            ["12–13", "Statistical Inference"],
            ["14–15", "Numerical Methods"],
            ["16–17", "Introduction to Mathematical Modeling (team project)"],
            ["18", "**Final assessment** (Topics 5 to 8 and the project)"],
        ], [1.6, 10.5]),
    ], section=secs[1], notes="""
[1:50–2:50] Here is the whole course on one slide. Eight topics over eighteen weeks.
Week 1 is this orientation. Weeks 2 and 3 are discrete and algebraic foundations, 4 and 5 linear algebra, 6 to 8 calculus.
Week 9 is the midterm assessment, covering Topics 1 to 4.
Then probability, statistical inference, numerical methods, and in Weeks 16 and 17 an introduction to mathematical modeling, where you'll do a team project.
Week 18 is the final assessment, covering Topics 5 to 8 and the modeling project.""")

    d.frame("The weekend schedule", [
        ("bullets", [
            "**18 weekend sessions**, each **3 hours** long.",
            "Each session: about **2 hours of lecture** and **1 hour of guided laboratory**.",
        ]),
        ("eq", r"18 \text{ sessions} \times 3 \text{ hours} = 54 \text{ hours}", "18 sessions × 3 hours = 54 hours", 30),
        ("block", "alert", "Two sessions you must not miss", [
            "The midterm assessment is given within the Week 9 session, and the final assessment within the Week 18 session.",
        ]),
    ], section=secs[1], notes="""
[2:50–3:30] We meet for eighteen weekend sessions of three hours each. That's eighteen times three, fifty-four hours in total.
Each session is roughly two hours of lecture and one hour of guided lab, where you practise with help.
Mark Weeks 9 and 18 in your calendar now: the midterm and final assessments are given inside those sessions.""")

    d.frame("How every lesson works", [
        ("flow", [("Step 1", "Discussion", "read it or watch it"),
                  ("Step 2", "Check", "answer by hand"),
                  ("Step 3", "Python", "code it in the page")]),
        ("gap", 0.15),
        ("bullets", [
            "**Discussion:** the idea explained with examples and pictures. Read it, or watch this kind of video. Same content.",
            "**Check your understanding:** a short activity. Type your answers and get instant feedback.",
            "**Python tutorial:** redo the same mathematics in code cells that run inside the lesson page.",
        ], 20),
    ], section=secs[2], notes="""
[3:30–4:40] Every lesson follows the same three steps, always in this order.
Step one is the discussion. You can read it on the lesson page, or watch a video like this one. They cover the same content, so pick whichever helps you more.
Step two is a short check. You work it out with pen and paper and type your answers, and the page tells you right away if you're correct.
Step three is Python. You redo the same mathematics in code, in cells that run right inside the page, so there's nothing to install.
At the end of each week there's also a practice quiz that scores itself.""")

    d.frame("Grading (suggested scheme)", [
        ("text", "Your work is grouped into **activities** (seatwork, quizzes, lab exercises, recitations) and two **assessments**."),
        ("eq", r"\text{Midterm score} = \frac{1}{2}(\text{Activities}) + \frac{1}{2}(\text{Midterm assessment})",
         "Midterm score = ½ (Activities) + ½ (Midterm assessment)", 26),
        ("eq", r"\text{Final score} = \frac{1}{2}(\text{Activities}) + \frac{1}{2}(\text{Final assessment})",
         "Final score = ½ (Activities) + ½ (Final assessment)", 26),
        ("eq", r"\text{Final grade} = \frac{1}{2}(\text{Midterm score}) + \frac{1}{2}(\text{Final score})",
         "Final grade = ½ (Midterm score) + ½ (Final score)", 26),
    ], section=secs[3], notes="""
[4:40–5:30] Here's the suggested grading scheme. Your work falls into two groups: activities, like seatwork, quizzes, lab exercises and recitations, and two assessments.
Your midterm score is half activities and half the midterm assessment. Your final score is half activities and half the final assessment.
And your final grade is half the midterm score plus half the final score.
Notice that activities are half of every score, so steady weekly work matters as much as the big assessments.""")

    d.frame("Worked example: Ana's grade", [
        ("text", "Ana: first-half activities **88**, midterm assessment **76**; second-half activities **90**, final assessment **80**."),
        ("block", "example", "Step by step", [
            ("eq", r"\text{Midterm score} = \frac{88 + 76}{2} = \frac{164}{2} = 82", "Midterm score = (88 + 76) / 2 = 82"),
            ("eq", r"\text{Final score} = \frac{90 + 80}{2} = \frac{170}{2} = 85", "Final score = (90 + 80) / 2 = 85"),
            ("eq", r"\text{Final grade} = \frac{82 + 85}{2} = \frac{167}{2} = 83.5", "Final grade = (82 + 85) / 2 = 83.5"),
        ]),
        ("text", "Taking half of each part and adding is the same as averaging the two parts.", 20),
    ], section=secs[3], notes="""
[5:30–6:30] Let's try it with Ana. Her first-half activities average 88 and she gets 76 on the midterm assessment.
Half of 88 plus half of 76 is the same as adding them and dividing by two: 164 over 2, which is 82.
Second half: 90 and 80 give 170 over 2, which is 85.
Her final grade is 82 plus 85, that's 167, over 2: 83.5.
Taking half of each and adding is just averaging.""")

    d.frame("Your turn: Ben's grade", [
        ("text", "Ben's first-half activities average **90** and his midterm assessment is **76**. Later, his final score is **85**."),
        ("block", "alert", "Pause the video and work it out", [
            "1. What is Ben's midterm score?",
            "2. What is Ben's final grade?",
        ], 22),
    ], section=secs[3], notes="""
[6:30–6:50] Now you try. Ben's activities average 90 and his midterm assessment is 76. His final score later turns out to be 85.
Pause the video, and work out his midterm score and his final grade. Then press play.""")

    d.frame("Your turn: answers", [
        ("eq", r"\text{Midterm score} = \frac{90 + 76}{2} = \frac{166}{2} = 83", "Midterm score = (90 + 76) / 2 = 83", 28),
        ("eq", r"\text{Final grade} = \frac{83 + 85}{2} = \frac{168}{2} = 84", "Final grade = (83 + 85) / 2 = 84", 28),
        ("text", "You will compute this again in Python in Lesson 1.3.", 20),
    ], section=secs[3], notes="""
[6:50–7:15] Midterm score: 90 plus 76 is 166, over 2 is 83. Final grade: 83 plus 85 is 168, over 2 is 84.
If you got those, well done. You'll do this same calculation in Python in Lesson 1.3.""")

    d.frame("Class policies and attendance", [
        ("bullets", [
            "**Attend every weekend session.** Each one builds on the last, and the lab hour is your guided practice.",
            "**Never miss Weeks 9 and 18:** the midterm and final assessments happen there.",
            "**Prepare before each session:** read or watch the discussions and try the checks.",
            "**Submit activities on time:** they make up half of every score.",
            "**Do your own work:** discuss ideas freely, but type your own answers and code.",
        ], 20),
        ("block", "alert", "Your instructor's rules", [
            "[Instructor: state your attendance requirement, late-work rule and where announcements are posted.]",
        ], 18),
    ], section=secs[4], notes="""
[7:15–8:15] A few class policies. Attend every weekend session; each one builds on the last, and the lab hour is where you get guided practice.
Never miss Weeks 9 and 18, because that's when the assessments happen.
Prepare before each session by reading or watching the discussions and trying the checks.
Submit your activities on time, since they're half of every score. And do your own work: talk about ideas with classmates, but type your own answers and code.
[Instructor: state your specific attendance requirement, late-work rule and where announcements are posted.]""")

    d.frame("How to study in this course", [
        ("bullets", [
            "**Pen and paper first.** Work every check by hand; that is where understanding is built.",
            "**Run, then change, the code.** Change a number and predict the result before you press Run.",
            "**Use the practice quiz** at the end of each week to see what to review.",
            "**All you need is a browser.** Python runs inside the lesson pages; Jupyter on your own computer is optional.",
        ], 21),
    ], section=secs[4], notes="""
[8:15–8:50] Some study tips. Always work the checks by hand first. Then, in the Python step, change a number and predict the answer before you run it.
Use the weekly practice quiz to find what to review. And all you need is a web browser; Python runs right in the lesson pages.""")

    d.frame("Summary and what's next", [
        ("bullets", [
            "Eight topics over **18 weekend sessions** of 3 hours (54 hours).",
            "Every lesson: **Discussion → Check → Python**.",
            "Grade = half midterm score + half final score; activities are half of each.",
        ]),
        ("block", "block", "Next", [
            "Complete the Lesson 1.1 check on the lesson page, then go to **Lesson 1.2: Why mathematics matters in AI**.",
        ]),
    ], notes="""
[8:50–9:20] To sum up: eight topics, eighteen weekend sessions, fifty-four hours.
Every lesson goes discussion, check, Python. And your grade is half midterm score, half final score, with activities making up half of each.
Now go to the lesson page and do the Lesson 1.1 check. Then join me in Lesson 1.2, where we'll see why mathematics matters so much in AI. See you there.""")
    return d


# ------------------------------------------------------------------ Lesson 1.2
def lesson_1_2():
    d = Deck(COURSE, "Why mathematics matters in AI", "Week 1 · Lesson 1.2")
    secs = ["Mathematics is the language of AI", "A tour of the course", "Putting it together"]

    d.title_slide("Why Mathematics Matters in AI", "Week 1 · Course Orientation and Overview", notes="""
[0:00–0:25] Welcome to Lesson 1.2. In this video we answer one question: why does AI need mathematics?
By the end you should be able to explain, in simple terms, the role of mathematics in AI, and connect each topic of this course to something AI actually does.""")

    d.outline(secs, notes="""
[0:25–0:40] Three parts: first why mathematics is the language of AI, then a quick tour of every topic in the course with an AI example, and finally how it all fits together in one app.""")

    d.frame("Mathematics is the language of AI", [
        ("bullets", [
            "An AI system **processes information**, **recognizes patterns**, **learns from data** and **makes predictions**.",
            "A computer cannot “understand” a photo, a sentence or exam scores. It works only with **numbers and rules**.",
            "Mathematics turns the world into numbers and rules, and lets us reason about the answers that come back.",
        ]),
    ], section=secs[0], notes="""
[0:40–1:30] Think about what an AI system does: it processes information, recognizes patterns, learns from data and makes predictions.
But a computer doesn't understand a photo or a sentence the way you do. All it can work with is numbers and rules.
Mathematics is how we turn the world into numbers and rules, and how we reason about the answers the computer gives back.""")

    d.frame("A model is a function", [
        ("eq", r"\underbrace{x}_{\text{input}} \longrightarrow \boxed{f} \longrightarrow \underbrace{y = f(x)}_{\text{prediction}}",
         "input x → f → prediction y = f(x)", 34),
        ("bullets", [
            "Example: *x* = hours a student studied, *y* = predicted exam score.",
            "Everything in this course helps us **describe, build, check or compute** such functions.",
        ]),
    ], section=secs[0], notes="""
[1:30–2:15] At its simplest, an AI model is a function. It takes an input x and returns an output y equals f of x, the prediction.
For example, x could be the hours a student studied, and y the predicted exam score.
Every topic in this course helps us describe, build, check or compute functions like this one. Let's tour them.""")

    d.frame("Discrete and algebraic foundations", [
        ("bullets", [
            "**Sets and logic** describe rules and filters.",
            "An email filter: flag a message if it contains “winner” (*p*) **and** the sender is **not** in your contacts (*q*).",
        ]),
        ("eq", r"\text{flag} = p \land \lnot q", "flag = p AND (NOT q)", 32),
        ("bullets", ["**Functions, exponents and logarithms** describe how one quantity depends on another, which is exactly what a model is."]),
    ], section="Weeks 2–3", notes="""
[2:15–3:05] Weeks 2 and 3: discrete and algebraic foundations.
Sets and logic describe rules and filters. Here's a simple email filter: flag a message if it contains the word winner, call that p, and the sender is not in your contacts, call that q. In logic, flag equals p and not q.
Functions, exponents and logarithms describe how one quantity depends on another. And that, as we just saw, is what a model is.""")

    d.frame("Linear algebra", [
        ("bullets", ["AI stores data as **vectors** (lists of numbers) and **matrices** (tables of numbers)."]),
        ("eq", r"\text{student} = \begin{bmatrix} 5 \\ 92 \\ 88 \end{bmatrix} \qquad \text{image} = \begin{bmatrix} 0 & 128 & 255 \\ 64 & 200 & 30 \end{bmatrix}",
         "student = [5, 92, 88]    image = [[0, 128, 255], [64, 200, 30]]", 28),
        ("bullets", ["Dot products and lengths measure how **similar** two items are, which is how recommenders find “songs like this one”."]),
    ], section="Weeks 4–5", notes="""
[3:05–3:55] Weeks 4 and 5: linear algebra. AI stores data as vectors, which are lists of numbers, and matrices, which are tables of numbers.
A student could be the vector 5, 92, 88: hours studied, attendance, quiz average. A grayscale photo is a matrix of pixel brightness values.
With dot products and vector lengths, we can measure how similar two items are. That's how a music app finds songs like the one you're playing.""")

    d.frame("Calculus", [
        ("bullets", [
            "The **derivative** measures a rate of change: how much the output moves when the input moves a little.",
            "To find the setting that makes a model's error **as small as possible**, look where the rate of change is zero:",
        ]),
        ("eq", r"f'(x) = 0 \quad \text{at a minimum or maximum}", "f′(x) = 0 at a minimum or maximum", 32),
    ], section="Weeks 6–8", notes="""
[3:55–4:35] Weeks 6 to 8: calculus. The derivative measures a rate of change: how much the output moves when the input moves a little.
When we want a model's error to be as small as possible, we look for the point where that rate of change is zero, because at a minimum or a maximum, f prime of x equals zero.""")

    d.frame("Probability", [
        ("bullets", ["The world is uncertain, so predictions come with probabilities: “70% chance of rain”, “95% likely spam”.",
                     "**Bayes' theorem** updates a belief when new evidence arrives:"]),
        ("eq", r"P(\text{spam} \mid \text{word}) = \frac{P(\text{word} \mid \text{spam})\, P(\text{spam})}{P(\text{word})}",
         "P(spam | word) = P(word | spam) P(spam) / P(word)", 30),
    ], section="Weeks 10–11", notes="""
[4:35–5:20] Weeks 10 and 11: probability. The world is uncertain, so AI predictions come with probabilities: seventy percent chance of rain, ninety-five percent likely to be spam.
Bayes' theorem tells us how to update a belief when new evidence arrives, for example how likely a message is spam once we see a certain word in it. Don't worry about the formula yet; we'll build it step by step.""")

    d.frame("Statistical inference", [
        ("bullets", [
            "We only see a **sample** of data, never the whole population.",
            "Inference tells us how far to trust conclusions: is a new model **really** better, or just lucky on this test set?",
            "A confidence interval gives a range of plausible values:",
        ]),
        ("eq", r"\bar{x} \pm \text{margin of error}", "x̄ ± margin of error", 32),
    ], section="Weeks 12–13", notes="""
[5:20–6:00] Weeks 12 and 13: statistical inference. We only ever see a sample of the data, not the whole population.
Inference tells us how far we can trust what the sample says. If a new model scores better on one test set, is it really better, or just lucky?
A confidence interval gives a range of plausible values: the sample mean, plus or minus a margin of error.""")

    d.frame("Numerical methods", [
        ("bullets", ["Computers store numbers with limited precision, so they **approximate**."]),
        ("code", "print(0.1 + 0.2)\nprint(0.1 + 0.2 == 0.3)", "0.30000000000000004\nFalse"),
        ("bullets", ["Numerical methods solve equations step by step and estimate quantities by **simulation** when exact formulas are out of reach."]),
    ], section="Weeks 14–15", notes="""
[6:00–6:40] Weeks 14 and 15: numerical methods. Computers store numbers with limited precision, so they approximate.
Look at this: in Python, 0.1 plus 0.2 prints 0.30000000000000004, and asking whether it equals 0.3 gives False. You'll run this yourself on the lesson page.
Numerical methods solve equations step by step and estimate answers by simulation when exact formulas are out of reach.""")

    d.frame("Mathematical modeling", [
        ("bullets", ["Modeling turns a real problem into mathematics: choose variables, state assumptions, solve, then check against reality.",
                     "A **difference equation**: app users grow by 10% each month."]),
        ("eq", r"x_{n+1} = 1.1\, x_n", "x(n+1) = 1.1 · x(n)", 32),
        ("bullets", ["**Markov chains** model systems that move between states at random, like tomorrow's weather given today's."]),
    ], section="Weeks 16–17", notes="""
[6:40–7:25] Weeks 16 and 17: mathematical modeling. Modeling means turning a real-world problem into mathematics: choose the variables, state your assumptions, solve, and check the result against reality.
A difference equation describes change step by step. If an app's users grow by ten percent each month, next month's users, x n plus one, equal 1.1 times this month's.
Markov chains model systems that jump between states at random, like tomorrow's weather depending on today's. You'll build a model like this in your team project.""")

    d.frame("Putting it together: a spam-detecting app", [
        ("table", ["What the app does", "Mathematics behind it"], [
            ["Represents each message as numbers", "Linear algebra"],
            ["Applies rules and functions", "Discrete and algebraic foundations"],
            ["Adjusts its settings to reduce errors", "Calculus"],
            ["Outputs “95% likely spam”", "Probability"],
            ["Is tested on samples of messages", "Statistical inference"],
            ["Runs on a computer that approximates", "Numerical methods"],
            ["Is one model of a real problem", "Mathematical modeling"],
        ], [6.8, 5.3]),
    ], section=secs[2], notes="""
[7:25–8:20] Let's put it all together with one app that flags spam messages.
It represents each message as numbers: linear algebra. It applies rules and functions: discrete and algebraic foundations. It adjusts its settings to reduce its errors: calculus.
It outputs a probability, like ninety-five percent likely spam: probability. It's tested on samples of messages: statistical inference. It runs on a computer that approximates: numerical methods.
And the whole thing is one model of a real problem: mathematical modeling. Every topic in this course has a job.""")

    d.frame("Summary and what's next", [
        ("bullets", [
            "AI works with **numbers and rules**; mathematics is how we create and reason about them.",
            "At its simplest, a model is a **function** *y = f(x)*.",
            "Each course topic does a job: represent, decide, improve, handle uncertainty, test, compute, model.",
        ]),
        ("block", "block", "Next", [
            "On the lesson page: do the **matching activity**, then press Run on the three Python previews. Then go to **Lesson 1.3**.",
        ]),
    ], notes="""
[8:20–8:50] To sum up: AI works with numbers and rules, and mathematics is how we build them and reason about them. A model, at its simplest, is a function. And every topic in this course does a job inside an AI system.
Now go to the lesson page, do the matching activity, and press Run on the three short Python previews. Then join me in Lesson 1.3, where you'll write your first Python.""")
    return d


# ------------------------------------------------------------------ Lesson 1.3
def lesson_1_3():
    d = Deck(COURSE, "Your first Python calculations", "Week 1 · Lesson 1.3")
    secs = ["Python and notebooks", "Python as a calculator", "Variables and the math module",
            "Lists and the mean", "A first look at NumPy"]

    d.title_slide("Your First Python Calculations", "Week 1 · Course Orientation and Overview", notes="""
[0:00–0:25] Welcome to Lesson 1.3, our first lab. Today you'll run your first calculations in Python.
We'll work each calculation by hand first, then see Python do it.""")

    d.outline(secs, notes="""
[0:25–0:40] Five parts: Python and notebooks, Python as a calculator, variables and the math module, lists and the mean, and a first look at NumPy.""")

    d.frame("Python and notebooks", [
        ("bullets", [
            "**Python** is the most widely used language in AI and data science, and it reads almost like plain English.",
            "Libraries do the heavy lifting: **NumPy** (arrays and fast arithmetic) and **SciPy** (scientific tools).",
            "A **notebook** (such as Jupyter) mixes text and **code cells**. Run a cell and its output appears below.",
            "Cells **share variables**: a value stored in one cell can be used in the next.",
        ]),
    ], section=secs[0], notes="""
[0:40–1:30] Python is the most widely used language in AI and data science, and it's very readable.
Two libraries will be our tools all semester: NumPy, for arrays and fast arithmetic, and SciPy, for scientific tools.
A notebook, like Jupyter, mixes text and code cells. You type code in a cell, run it, and the output appears right below.
And cells share their variables, so something you store in one cell can be used in the next.""")

    d.frame("Code cells in this course", [
        ("cols", [
            ("bullets", [
                "The cells live **inside the lesson pages** and run in your browser. Nothing to install.",
                "Edit the code, then press **Run** (or Shift + Enter).",
                "**Reset** puts back the original code.",
                "The first Run loads Python (10–30 seconds).",
            ], 20),
        ], [
            ("code", "hours_per_session = 3\nsessions = 18\nhours_per_session * sessions", "54"),
            ("text", "A value on the last line is shown, just like in Jupyter.", 18),
        ]),
    ], section=secs[0], notes="""
[1:30–2:15] In this course, the code cells live inside the lesson pages and run in your browser, so there's nothing to install.
Edit the code and press Run, or Shift plus Enter. If you break something, Reset puts the original code back.
The very first time you press Run, the page loads Python, which takes ten to thirty seconds. After that it's instant.
In this example, we store 3 and 18 in two variables, and the last line, their product, is shown below the cell: 54.""")

    d.frame("Python as a calculator", [
        ("table", ["Mathematics", "Python", "Example", "Result"], [
            ["Addition, subtraction", "`+`  `-`", "`7 - 2`", "5"],
            ["Multiplication", "`*`", "`7 * 2`", "14"],
            ["Division", "`/`", "`7 / 2`", "3.5"],
            ["Power  7²", "`**`", "`7 ** 2`", "49"],
            ["Whole-number quotient", "`//`", "`7 // 2`", "3"],
            ["Remainder", "`%`", "`7 % 2`", "1"],
        ], [4.2, 2.4, 3.0, 2.5]),
        ("block", "alert", "Watch out", ["Powers use `**`. The symbol `^` means something else, so `4 ^ 2` does **not** give 16."], 20),
    ], section=secs[1], notes="""
[2:15–3:15] Python works like a calculator. Plus and minus are what you expect. Multiplication is the star. Division is the slash, and 7 divided by 2 gives 3.5.
Powers use two stars: 7 star star 2 is 49.
Two you might not know: double slash gives the whole-number quotient, so 7 double-slash 2 is 3. And the percent sign gives the remainder: 7 percent 2 is 1.
Watch out: in Python, the caret symbol is not a power. 4 caret 2 does not give 16. Always use two stars.""")

    d.frame("Order of operations", [
        ("bullets", ["Python follows the same order as mathematics: **parentheses**, then **exponents**, then **multiplication and division**, then **addition and subtraction** (left to right)."], 21),
        ("block", "example", "Worked example", [
            ("eq", r"2 + 3 \times 4^2 = 2 + 3 \times 16 = 2 + 48 = 50", "2 + 3 × 4² = 2 + 3 × 16 = 2 + 48 = 50"),
            ("eq", r"(2 + 3) \times 4 = 5 \times 4 = 20", "(2 + 3) × 4 = 5 × 4 = 20"),
        ]),
        ("cols", [("text", "Python agrees:", 20)], [("code", "print(2 + 3 * 4**2)\nprint((2 + 3) * 4)", "50\n20")]),
    ], section=secs[1], notes="""
[3:15–4:05] Python follows the same order of operations as mathematics: parentheses, exponents, multiplication and division, then addition and subtraction.
2 plus 3 times 4 squared: exponent first, 4 squared is 16. Then multiply, 3 times 16 is 48. Then add: 50.
With parentheses, 2 plus 3 comes first, giving 5, times 4 is 20.
And Python agrees: the cell prints 50 and 20.""")

    d.frame("Variables and the math module", [
        ("cols", [
            ("bullets", [
                "A **variable** is a name for a value: `hours = 3`.",
                "Choose names that say what the value means.",
                "The **math** module adds `math.sqrt` and `math.pi`.",
            ], 20),
            ("eq", r"\sqrt{144} = 12 \quad \text{because} \quad 12^2 = 144", "√144 = 12 because 12² = 144", 26),
        ], [
            ("code", "import math\n\nprint(math.sqrt(144))\nprint(math.pi)\nprint(round(math.pi, 2))", "12.0\n3.141592653589793\n3.14"),
        ]),
    ], section=secs[2], notes="""
[4:05–5:00] A variable is just a name for a value. hours equals 3 stores 3 under the name hours. Pick names that tell you what the value means.
Python's math module adds useful functions. math dot sqrt gives the square root: the square root of 144 is 12, because 12 squared is 144.
Notice Python prints 12.0. The point zero means it stored the answer as a decimal number. math dot pi gives pi, and round of pi to 2 places gives 3.14.""")

    d.frame("Lists and the mean", [
        ("bullets", ["A **list** holds several values. The **mean** is the sum divided by how many values there are:"], 21),
        ("eq", r"\bar{x} = \frac{x_1 + x_2 + \cdots + x_n}{n}", "x̄ = (x₁ + x₂ + … + xₙ) / n", 28),
        ("cols", [
            ("eq", r"\bar{x} = \frac{85 + 90 + 78 + 92 + 80}{5} = \frac{425}{5} = 85", "x̄ = 425 / 5 = 85", 24),
        ], [
            ("code", "scores = [85, 90, 78, 92, 80]\nmean = sum(scores) / len(scores)\nprint(mean)", "85.0"),
        ]),
    ], section=secs[3], notes="""
[5:00–6:00] A list holds several values in square brackets. The mean, or average, of n values is their sum divided by n.
For the scores 85, 90, 78, 92 and 80: the sum is 425, there are 5 scores, and 425 over 5 is 85.
In Python, sum of scores adds them up and len of scores counts them. Divide one by the other and you get 85.0.""")

    d.frame("A first look at NumPy", [
        ("cols", [
            ("bullets", [
                "NumPy's **array** is a list built for mathematics.",
                "Ready-made methods: `.mean()`, `.max()`, `.min()`.",
                "`scores + 5` adds 5 to **every** element at once.",
                "Arrays are how AI libraries store data.",
            ], 20),
        ], [
            ("code", "import numpy as np\n\nscores = np.array([85, 90, 78, 92, 80])\nprint(scores.mean())\nprint(scores.max())\nprint(scores + 5)", "85.0\n92\n[90 95 83 97 85]"),
        ]),
    ], section=secs[4], notes="""
[6:00–7:00] Finally, NumPy. We import it as np, the usual short name. np dot array turns our list into an array, which is a list built for mathematics.
Arrays have ready-made methods: scores dot mean gives 85, scores dot max gives 92.
And scores plus 5 adds 5 to every element at once. No loops needed.
Arrays are how AI libraries store data, so you'll use them all semester.""")

    d.frame("Your turn, by hand first", [
        ("block", "alert", "Pause the video and work these out with pen and paper", [
            "1.  2 + 3 × 4²         2.  (2 + 3) × 4         3.  17 // 5         4.  17 % 5",
            "5.  √144                6.  the mean of 85, 90, 78, 92 and 80",
        ], 22),
        ("bullets", [
            "Type your answers in **Check your understanding** on the lesson page.",
            "Then run the **Python tutorial** cells to confirm them, and finish the **Your turn** exercise: Ben's grade in code.",
        ], 20),
    ], notes="""
[7:00–7:40] Now it's your turn. On the lesson page, the check has these six questions. Work them out by hand first, with pen and paper, and type your answers.
Then go to the Python tutorial on the same page, run each cell, and confirm your answers.
The last cell is a Your turn exercise: you'll compute Ben's grade from Lesson 1.1, in Python.""")

    d.frame("Summary and what's next", [
        ("bullets", [
            "Operators: `+  -  *  /  **  //  %`, with the usual order of operations.",
            "Variables name values; `math.sqrt`, `sum` and `len` do common jobs.",
            "NumPy arrays: `.mean()`, `.max()`, and arithmetic on every element at once.",
        ]),
        ("block", "block", "Next", [
            "Finish the lab on the lesson page, then take the **Week 1 practice quiz**. Next week: **Discrete and Algebraic Foundations**.",
        ]),
    ], notes="""
[7:40–8:15] To sum up: you've used Python's operators with the usual order of operations, stored values in variables, used math dot sqrt, sum and len, and met NumPy arrays.
Finish the lab on the lesson page, then take the Week 1 practice quiz to check yourself.
Next week we start Topic 2, discrete and algebraic foundations. See you there.""")
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for build, name in [(lesson_1_1, "week01-lesson1-1-how-this-course-works.pptx"),
                        (lesson_1_2, "week01-lesson1-2-why-math-matters-in-ai.pptx"),
                        (lesson_1_3, "week01-lesson1-3-first-python-calculations.pptx")]:
        deck = build()
        deck.save(OUT / name)
        print("wrote", OUT / name, len(deck.slides), "slides")
