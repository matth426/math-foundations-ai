# Week 3 OpenLearning pack

Copy-ready material for entering Week 3 into OpenLearning by hand. The same content runs on the course website in `weeks/week-03/`.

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
| Week 3 Overview | `index.html` | Text, checklist |
| 3.1 Equations and inequalities | `lesson-3-1.html` | Video (your recording), text with the number-line images, quiz widget for the check |
| 3.2 Exponents, logarithms and summation | `lesson-3-2.html` | Video, text, quiz widget |
| 3.3 Functions and their graphs | `lesson-3-3.html` | Video, text with the graph images, quiz widget, link to the lesson page or the `.ipynb` |
| Week 3 Practice Quiz | `quiz.html` | Quiz widget |

Keep the lesson order on every page: **Discussion (video first, then the notes) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`.

Graphs and number lines: on the website they are drawn in the page. For OpenLearning, take a screenshot of each figure in Lessons 3.1 and 3.3 (or of the matching slide in `slides/`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week03-algebra-and-functions.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (10 items)

**Q1.** Solve $5(x - 2) = 3x + 4$. What is $x$? *(Numeric)*
- ✅ **7**

*Feedback:* $5x - 10 = 3x + 4$, so $2x = 14$ and $x = 7$.

**Q2.** What is the solution of $5 - 2x \ge 11$? *(Multiple choice)*
- A. $x \ge -3$
- B. $x \ge 3$
- ✅ C. $x \le -3$
- D. $x \le 3$

*Feedback:* $-2x \ge 6$. Dividing by $-2$ flips the sign: $x \le -3$.

**Q3.** What are the solutions of $x^2 + x - 12 = 0$? *(Multiple choice)*
- A. $x = 4$ and $x = -3$
- ✅ B. $x = 3$ and $x = -4$
- C. $x = 3$ and $x = 4$
- D. There are no real solutions.

*Feedback:* $(x - 3)(x + 4) = 0$, so $x = 3$ or $x = -4$.

**Q4.** What is the solution of $x^2 - x - 2 < 0$? *(Multiple choice)*
- ✅ A. $(-1, 2)$
- B. $[-1, 2]$
- C. $(-2, 1)$
- D. $(-\infty, -1) \cup (2, \infty)$

*Feedback:* $(x - 2)(x + 1) = 0$ gives the roots $-1$ and 2. At the test point $x = 0$ the value is $-2$, so the part between the roots works. The inequality is strict, so the roots are left out.

**Q5.** Simplify $\dfrac{3^5 \cdot 3^{-2}}{3}$ to a single number. *(Numeric)*
- ✅ **9**

*Feedback:* $3^{5 - 2 - 1} = 3^2 = 9$.

**Q6.** What is $\log_2 40 - \log_2 5$? *(Numeric)*
- ✅ **3**

*Feedback:* $\log_2 \frac{40}{5} = \log_2 8 = 3$.

**Q7.** Find $\sum_{k=1}^{5} (k^2 - 1)$. *(Numeric)*
- ✅ **50**

*Feedback:* $0 + 3 + 8 + 15 + 24 = 50$. You can also split it: $\sum k^2 - \sum 1 = 55 - 5 = 50$.

**Q8.** What is the domain of $f(x) = \ln(x - 3)$? *(Multiple choice)*
- A. $[3, \infty)$
- B. $(0, \infty)$
- C. all real numbers
- ✅ D. $(3, \infty)$

*Feedback:* The inside of a logarithm must be positive: $x - 3 > 0$, so $x > 3$. At $x = 3$ the logarithm is not defined.

**Q9.** What is the smallest value of $f(x) = x^2 - 2x + 5$? *(Numeric)*
- ✅ **4**

*Feedback:* The parabola opens up, so the smallest value is at the vertex: $x = \frac{2}{2} = 1$ and $f(1) = 1 - 2 + 5 = 4$.

**Q10.** A graph passes through $(0, 1)$, stays above the $x$-axis and always rises from left to right. Which function could it be? *(Multiple choice)*
- A. $y = 3x + 1$
- ✅ B. $y = 3^x$
- C. $y = \log_3 x$
- D. $y = x^2 + 1$

*Feedback:* $y = 3^x$ has all three features. $3x + 1$ goes below the axis, $\log_3 x$ does not exist at 0, and $x^2 + 1$ falls before it rises.

---

## 3. Lesson checks

### Lesson 3.1 check

1. Solve $4x - 9 = 15$. What is $x$? *(Numeric)* ✅ **6**
2. Solve $7x + 2 = 3x - 10$. What is $x$? *(Numeric)* ✅ **-3**
3. What is the solution of $-3x + 4 > 10$? *(MC)* A. $x > -2$ · ✅ B. $x < -2$ · C. $x > 2$ · D. $x < 2$
4. Which interval matches $-2 \le x < 5$? *(MC)* A. $(-2, 5)$ · B. $(-2, 5]$ · ✅ C. $[-2, 5)$ · D. $[-2, 5]$
5. What is the **larger** solution of $x^2 - 3x - 10 = 0$? *(Numeric)* ✅ **5**
6. How many real solutions does $x^2 + 2x + 5 = 0$ have? *(Numeric)* ✅ **0**
7. What is the solution of $x^2 - 4 \le 0$? *(MC)* ✅ A. $[-2, 2]$ · B. $(-\infty, -2] \cup [2, \infty)$ · C. $(-\infty, 2]$ · D. $(-2, 2)$

### Lesson 3.2 check

1. Simplify $\dfrac{2^3 \cdot 2^4}{2^5}$ to a single number. *(Numeric)* ✅ **4**
2. For $x \ne 0$, $x^{-2}$ is equal to… *(MC)* A. $-x^2$ · ✅ B. $\dfrac{1}{x^2}$ · C. $-2x$ · D. $\sqrt{x}$
3. What is $\log_2 64$? *(Numeric)* ✅ **6**
4. Which expression equals $\log_b(x^2 y)$, for positive $x$ and $y$? *(MC)* ✅ A. $2\log_b x + \log_b y$ · B. $2(\log_b x + \log_b y)$ · C. $2\log_b x \cdot \log_b y$ · D. $\log_b 2x + \log_b y$
5. Solve $\log_3(x + 1) = 2$. What is $x$? *(Numeric)* ✅ **8**
6. Find $\sum_{i=1}^{4} (2i + 1)$. *(Numeric)* ✅ **24**
7. Which sum equals $5^2 + 6^2 + 7^2 + 8^2$? *(MC)* A. $\sum_{i=1}^{4} i^2$ · B. $\sum_{i=5}^{8} 2i$ · C. $\left(\sum_{i=5}^{8} i\right)^2$ · ✅ D. $\sum_{i=5}^{8} i^2$

### Lesson 3.3 check

1. Match each graph with its function. *(Matching)* Upload the four small graphs from the lesson page as images.

| Graph | ✅ Answer |
|---|---|
| 1: falls from left to right above the $x$-axis and flattens | $y = (1/2)^x$ |
| 2: parabola that opens down, highest point at $(0, 4)$ | $y = -x^2 + 4$ |
| 3: only to the right of the $y$-axis, rises and flattens | $y = \log_2 x$ |
| 4: straight line that falls, through $(0, 2)$ | $y = -x + 2$ |

2. If $f(x) = x^2 - 3x + 2$, what is $f(-2)$? *(Numeric)* ✅ **12**
3. Which set of pairs is **not** a function? *(MC)* A. $\{(1, 5), (2, 5), (3, 5)\}$ · B. $\{(1, 2), (2, 3), (3, 4)\}$ · ✅ C. $\{(1, 2), (1, 3), (2, 4)\}$ · D. $\{(0, 0), (1, 1), (-1, 1)\}$
4. What is the domain of $f(x) = \sqrt{x - 5}$? *(MC)* A. $(5, \infty)$ · B. all real numbers · C. $(-\infty, 5]$ · ✅ D. $[5, \infty)$
5. What is the slope of the line through $(2, 1)$ and $(6, 9)$? *(Numeric)* ✅ **2**
6. What is the $x$-coordinate of the vertex of $f(x) = x^2 - 6x + 5$? *(Numeric)* ✅ **3**
7. What is the range of $f(x) = 2^x$? *(MC)* ✅ A. $(0, \infty)$ · B. $[0, \infty)$ · C. all real numbers · D. $[1, \infty)$

---

## 4. Seatwork prompts

1. **Solve and check.** Solve each equation and check your answer in the original: (a) $4(x + 1) = 2x + 10$, (b) $x^2 + 2x - 15 = 0$, (c) $3x^2 - 2x - 2 = 0$, to two decimal places. *(Answers: (a) $3$; (b) $3$ and $-5$; (c) $x = \frac{2 \pm \sqrt{28}}{6}$, about $1.22$ and $-0.55$.)*
2. **Number lines.** Solve each inequality, draw its number line and write it in interval notation: (a) $3 - 4x < 15$, (b) $1 < 3x - 2 \le 10$, (c) $x^2 - 2x - 8 \ge 0$. *(Answers: (a) $(-3, \infty)$; (b) $(1, 4]$; (c) $(-\infty, -2] \cup [4, \infty)$.)*
3. **Exponents and logarithms.** Without a calculator, find (a) $\frac{4^5}{4^3}$, (b) $27^{2/3}$, (c) $\log_5 125$, (d) $\log_6 4 + \log_6 9$, (e) the $x$ that solves $2^{x+1} = 32$. *(Answers: 16; 9; 3; $\log_6 36 = 2$; $x = 4$.)*
4. **Sums.** For $x = (2, 6, 3, 5)$, find $\sum x_i$, $\bar{x}$, $\sum x_i^2$ and $\sum (x_i - \bar{x})^2$. *(Answers: 16; 4; 74; $4 + 4 + 1 + 1 = 10$.)*
5. **Write it in sigma notation.** (a) $2 + 4 + 6 + 8 + 10$, (b) $\frac{1}{1} + \frac{1}{2} + \frac{1}{3} + \frac{1}{4}$. *(Answers: $\sum_{i=1}^{5} 2i$; $\sum_{i=1}^{4} \frac{1}{i}$, or equivalent.)*
6. **Domain and range.** Give the domain of (a) $\frac{3}{x + 4}$, (b) $\sqrt{2x - 6}$, (c) $\log_2(5 - x)$, and the range of (d) $x^2 - 7$. *(Answers: $x \ne -4$; $[3, \infty)$; $(-\infty, 5)$; $[-7, \infty)$.)*
7. **Sketch a parabola.** For $f(x) = x^2 + 2x - 3$, find the vertex and all intercepts, then sketch the graph. *(Answers: vertex $(-1, -4)$; $x$-intercepts $-3$ and $1$; $y$-intercept $-3$.)*

## 5. Practice exercises (Python)

1. In the Lesson 3.1 cell **The quadratic formula**, solve $x^2 + 2x - 15 = 0$ and $3x^2 - 2x - 2 = 0$. Compare the output with your seatwork.
2. In the Lesson 3.2 cell **Sums and means with NumPy**, change the list to `[2, 6, 3, 5]` and confirm the seatwork answers. Add a line that computes $\sum (x_i - \bar{x})^2$.
3. In the Lesson 3.3 cell **Graphing a line and a parabola**, plot $x^2 + 2x - 3$ in place of the parabola. Change the range of `x` so that the vertex and both $x$-intercepts are visible.
4. Complete all three **Your turn** exercises (Lessons 3.1, 3.2 and 3.3) and take a screenshot of each ✓ message as proof of completion.
5. *(Optional)* Open `week03-algebra-and-functions.ipynb` in Jupyter and run every cell.
