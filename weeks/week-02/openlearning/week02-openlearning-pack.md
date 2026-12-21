# Week 2 OpenLearning pack

Copy-ready material for entering Week 2 into OpenLearning by hand. The same content runs on the course website in `weeks/week-02/`.

**Contents**

1. [Suggested page layout](#1-suggested-page-layout)
2. [Practice quiz (10 items)](#2-practice-quiz-10-items)
3. [Lesson checks](#3-lesson-checks)
4. [Seatwork prompts](#4-seatwork-prompts)
5. [Practice exercises (Python)](#5-practice-exercises-python)

> Answers are marked with ✅. This file is in the public repository, so treat the practice quiz as practice, not as a graded assessment.

---

## 1. Suggested page layout

| OpenLearning page | Source on the website | Widgets |
|---|---|---|
| Week 2 Overview | `index.html` | Text, checklist |
| 2.1 Sets and subsets | `lesson-2-1.html` | Video (your recording), text, quiz widget for the check, reflection post (Q6) |
| 2.2 Set operations and Venn diagrams | `lesson-2-2.html` | Video, text with the Venn diagram images, quiz widget |
| 2.3 Propositions, connectives and truth tables | `lesson-2-3.html` | Video, text, quiz widget, link to the lesson page or the `.ipynb` |
| Week 2 Practice Quiz | `quiz.html` | Quiz widget |

Keep the lesson order on every page: **Discussion (video or text) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`.

Venn diagrams: on the website they are drawn in the page. For OpenLearning, take a screenshot of each figure in Lesson 2.2 (or of the matching slide in `slides/week02-lesson2-2-set-operations-and-venn-diagrams.pptx`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week02-sets-and-logic.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (10 items)

**Q1.** What is the cardinality of $\{2, 3, 3, 5, 5, 5\}$? *(Numeric)*
- ✅ **3**

*Feedback:* Repeats do not count: the distinct elements are 2, 3 and 5.

**Q2.** Which is the roster form of $\{\, x \mid x \text{ is a whole number and } x^2 < 10 \,\}$? *(Multiple choice)*
- A. $\{1, 2, 3\}$
- ✅ B. $\{0, 1, 2, 3\}$
- C. $\{0, 1, 4, 9\}$
- D. $\{0, 1, 2, \ldots, 9\}$

*Feedback:* The whole numbers whose square is less than 10 are 0, 1, 2 and 3 ($3^2 = 9$, but $4^2 = 16$).

**Q3.** A dataset has 5 input features. How many different subsets of features could a model use (including using none, and using all)? *(Numeric)*
- ✅ **32**

*Feedback:* A set with $n$ elements has $2^n$ subsets: $2^5 = 32$.

**Q4.** Which statement is true? *(Multiple choice)*
- A. $\{a, d\} \subseteq \{a, b, c\}$
- B. $\{a, b, c\} \subset \{a, b, c\}$
- ✅ C. $\{b\} \subset \{a, b, c\}$
- D. $\{a, b\} \in \{a, b, c\}$

*Feedback:* Every element of $\{b\}$ is in $\{a, b, c\}$, which has more elements. In A, $d$ is missing; in B, a set is not a proper subset of itself; in D, $\{a, b\}$ is not one of the listed elements.

*For Q5 and Q6, let $U = \{1, 2, 3, 4, 5, 6\}$, $A = \{1, 2, 3\}$ and $B = \{2, 4, 6\}$.*

**Q5.** What is $A \cap B$? *(Multiple choice)*
- ✅ A. $\{2\}$
- B. $\{1, 2, 3, 4, 6\}$
- C. $\{1, 3\}$
- D. $\varnothing$

*Feedback:* Only 2 is in both sets.

**Q6.** What is $(A \cup B)'$? *(Multiple choice)*
- A. $\{1, 3\}$
- B. $\{4, 6\}$
- C. $\{4, 5, 6\}$
- ✅ D. $\{5\}$

*Feedback:* $A \cup B = \{1, 2, 3, 4, 6\}$, so $(A \cup B)' = \{5\}$. By De Morgan's law this equals $A' \cap B' = \{4, 5, 6\} \cap \{1, 3, 5\} = \{5\}$.

**Q7.** Of 60 office workers, 30 use email daily, 25 use team chat daily, and 12 use both. How many use neither daily? *(Numeric)*
- ✅ **17**

*Feedback:* At least one: $30 + 25 - 12 = 43$. Neither: $60 - 43 = 17$.

**Q8.** If $p$ is true and $q$ is false, what is the truth value of $(p \vee q) \to q$? *(Multiple choice)*
- A. True
- ✅ B. False
- C. It depends on another proposition
- D. It is not a proposition

*Feedback:* $p \vee q$ is T, and $\text{T} \to \text{F}$ is F.

**Q9.** Which is equivalent to “It is **not** true that the user clicked **or** the user scrolled”? *(Multiple choice)*
- A. The user did not click or did not scroll.
- B. The user clicked and scrolled.
- ✅ C. The user did not click and did not scroll.
- D. The user clicked but did not scroll.

*Feedback:* De Morgan: $\neg(p \vee q) \equiv \neg p \wedge \neg q$.

**Q10.** “If a message is spam, then it is flagged. This message is flagged. Therefore, it is spam.” This argument is… *(Multiple choice)*
- A. valid, by modus ponens
- B. valid, by modus tollens
- C. valid, because the contrapositive is true
- ✅ D. not valid: it affirms the consequent

*Feedback:* From $p \to q$ and $q$ we cannot conclude $p$. A message could be flagged for another reason.

---

## 3. Lesson checks

### Lesson 2.1 check

1. Let $S = \{\, x \mid x \text{ is an odd whole number and } 1 < x < 9 \,\}$. Which statement is true? *(MC)* A. $1 \in S$ · ✅ B. $7 \in S$ · C. $9 \in S$ · D. $4 \in S$
2. Find $|V|$ for $V = \{a, e, e, i, o, o, o\}$. *(Numeric)* ✅ **4**
3. Which statement is true? *(MC)* A. $\{1, 3\} \subseteq \{1, 2\}$ · B. $\{1, 2\} \subset \{2, 1\}$ · ✅ C. $\{2, 6\} \subseteq \{2, 4, 6\}$ · D. $\{0\} \subseteq \{1, 2, 3\}$
4. How many subsets does $\{\text{red}, \text{green}, \text{blue}, \text{alpha}\}$ have? *(Numeric)* ✅ **16**
5. Is $\varnothing$ a subset of $A = \{5, 10\}$? *(MC)* A. No, because $\varnothing$ is not listed inside $A$ · B. No, because $\varnothing$ has no elements · C. Only if $A$ is empty too · ✅ D. Yes, the empty set is a subset of every set
6. *(Reflection post)* Give one example of a set an AI system might use, written in roster form, and one subset of it.

### Lesson 2.2 check

Upload the four small diagrams from the lesson page (or slides) as images for question 1.

1. Match each shaded diagram with the set it shows *(Matching)*:

| Diagram | ✅ Answer |
|---|---|
| Only the overlap shaded | $A \cap B$ |
| Circle B without the overlap shaded | $B - A$ |
| Everything outside both circles shaded | $(A \cup B)'$ |
| Both circles fully shaded | $A \cup B$ |

*For questions 2 to 4, use $U = \{1, 2, \ldots, 8\}$, $P = \{1, 2, 3, 4\}$ and $Q = \{3, 4, 5, 6\}$.*

2. Find $|P \cup Q|$. *(Numeric)* ✅ **6**
3. What is $P - Q$? *(MC)* ✅ A. $\{1, 2\}$ · B. $\{3, 4\}$ · C. $\{5, 6\}$ · D. $\{1, 2, 5, 6\}$
4. What is $Q'$? *(MC)* A. $\{1, 2\}$ · B. $\{7, 8\}$ · ✅ C. $\{1, 2, 7, 8\}$ · D. $\{3, 4, 5, 6\}$

*In a class of 40 students, 25 use Python, 18 use a spreadsheet, and 10 use both.*

5. How many students use at least one of the two tools? *(Numeric)* ✅ **33**
6. How many students use neither tool? *(Numeric)* ✅ **7**
7. A model's training set and test set should share no examples. In set language, they should be… *(MC)* A. equal · ✅ B. disjoint · C. complements of the universal set · D. subsets of each other

### Lesson 2.3 check

1. Which of these is a proposition? *(MC)* A. “Please submit the lab.” · B. “Did you run the cell?” · ✅ C. “The Earth has two moons.” · D. “$x > 10$.”
2. Complete the truth table of $p \vee \neg q$ *(Matching, T or F per row)*:

| $p$ | $q$ | ✅ $p \vee \neg q$ |
|---|---|---|
| T | T | T |
| T | F | T |
| F | T | F |
| F | F | T |

3. When is $p \to q$ false? *(MC)* A. $p$ false and $q$ true · ✅ B. $p$ true and $q$ false · C. both false · D. both true
4. How many rows does the truth table of $(p \vee q) \to \neg r$ have? *(Numeric)* ✅ **8**
5. Which sentence is the negation of “The model is accurate and fast”? *(MC)* A. The model is not accurate and not fast. · B. The model is accurate or fast. · C. The model is not accurate and it is fast. · ✅ D. The model is not accurate or it is not fast.
6. “If a face is detected, then the photo is tagged.” Which statement is its contrapositive? *(MC)* ✅ A. If the photo is not tagged, then no face was detected. · B. If the photo is tagged, then a face was detected. · C. If no face is detected, then the photo is not tagged. · D. A face is detected and the photo is not tagged.

---

## 4. Seatwork prompts

1. **Two forms.** Write each set in roster form: $\{\, x \mid x \text{ is a multiple of 4 and } 0 < x \le 20 \,\}$ and $\{\, x \in \mathbb{Z} \mid -2 \le x < 3 \,\}$. Then write $\{1, 4, 9, 16, 25\}$ in set-builder form. *(Answers: $\{4, 8, 12, 16, 20\}$; $\{-2, -1, 0, 1, 2\}$; $\{\, x^2 \mid x \in \mathbb{N},\ x \le 5 \,\}$ or equivalent.)*
2. **All the subsets.** List all 8 subsets of $\{\text{cat}, \text{dog}, \text{bird}\}$. Circle the proper subsets. *(Answer: all except the full set are proper: 7.)*
3. **Venn diagram.** With $U = \{1, \ldots, 12\}$, $A$ = the multiples of 2 and $B$ = the multiples of 3, draw the Venn diagram with every number in its region. Then list $A \cup B$, $A \cap B$, $A - B$ and $(A \cup B)'$. *(Answers: $\{2, 3, 4, 6, 8, 9, 10, 12\}$; $\{6, 12\}$; $\{2, 4, 8, 10\}$; $\{1, 5, 7, 11\}$.)*
4. **Survey count.** Of 80 app users, 45 use the mobile app, 50 use the web app, and 20 use both. Draw the Venn diagram and find how many use only the web app and how many use neither. *(Answers: 30; $80 - 75 = 5$.)*
5. **Truth table.** Make the full truth table of $(p \to q) \wedge (q \to p)$ and compare it with $p \leftrightarrow q$. What do you notice? *(Answer: the columns are identical, so they are logically equivalent.)*
6. **De Morgan in words.** Write the negation of each sentence without using “it is not true that”: (a) “The image is blurry or dark.” (b) “The password is long and contains a digit.” *(Answers: (a) not blurry and not dark; (b) not long or contains no digit.)*

## 5. Practice exercises (Python)

1. Open the Lesson 2.1 page and run every cell. In cell 6, change `S` to four elements and confirm that the number of subsets is 16.
2. In the Lesson 2.2 cell **Checking De Morgan's law**, replace `A` and `B` with two sets of your own inside `U`. Run it three times with different sets and record whether the law holds each time.
3. In the Lesson 2.3 cell **A truth table in a loop**, add a column for $\neg(p \wedge q)$ and one for $\neg p \vee \neg q$. Confirm that the two columns match.
4. Complete all three **Your turn** exercises (Lessons 2.1, 2.2 and 2.3) and take a screenshot of each ✓ message as proof of completion.
5. *(Optional)* Open `week02-sets-and-logic.ipynb` in Jupyter and run every cell.
