# Week 6 OpenLearning pack

Copy-ready material for entering Week 6 into OpenLearning by hand. The same content runs on the course website in `weeks/week-06/`.

**Contents**

1. [Suggested page layout](#1-suggested-page-layout)
2. [Practice quiz (12 items)](#2-practice-quiz-12-items)
3. [Lesson checks](#3-lesson-checks)
4. [Seatwork prompts](#4-seatwork-prompts)
5. [Laboratory exercises (Python)](#5-laboratory-exercises-python)

> Answers are marked with ✅. This file is in the public repository, so treat the practice quiz as practice, not as a graded assessment.

---

## 1. Suggested page layout

| OpenLearning page | Source on the website | Widgets |
|---|---|---|
| Week 6 Overview | `index.html` | Text, checklist |
| 6.1 Limits | `lesson-6-1.html` | Video (your recording), text with the graphs, quiz widget for the check |
| 6.2 The derivative as a rate of change | `lesson-6-2.html` | Video, text with the graphs, quiz widget |
| 6.3 Differentiation rules | `lesson-6-3.html` | Video, text with the rectangle diagram, quiz widget |
| 6.4 The chain rule | `lesson-6-4.html` | Video, text with the diagrams, quiz widget, link to the lesson page or the `.ipynb` |
| Week 6 Practice Quiz | `quiz.html` | Quiz widget |

Keep the lesson order on every page: **Discussion (video first, then the notes) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`. Limits use `\lim_{x \to a}`, fractions use `\frac{top}{bottom}`, and `f^{\prime}(x)` is the same as `f'(x)`.

Diagrams: on the website they are drawn in the page. For OpenLearning, take a screenshot of each figure (or of the matching slide in `slides/`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week06-limits-and-derivatives.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (12 items)

**Q1.** What is $\lim_{x \to 4} \frac{x^2 - 16}{x - 4}$? *(Numeric)*
- ✅ **8**

*Feedback:* Factor: $\frac{(x - 4)(x + 4)}{x - 4} = x + 4$ near 4, which approaches 8.

**Q2.** $\lim_{x \to 1^-} f(x) = 2$ and $\lim_{x \to 1^+} f(x) = 5$. What is $\lim_{x \to 1} f(x)$? *(Multiple choice)*
- A. $2$
- B. $3.5$
- C. $5$
- ✅ D. It does not exist.

*Feedback:* The two one-sided limits must be equal. Here they are 2 and 5.

**Q3.** What is $\lim_{x \to \infty} \frac{6x^2 + x}{2x^2 + 5}$? *(Numeric)*
- ✅ **3**

*Feedback:* Divide the top and the bottom by $x^2$: $\frac{6 + \frac{1}{x}}{2 + \frac{5}{x^2}}$ approaches $\frac{6}{2} = 3$.

**Q4.** What is the average rate of change of $f(x) = x^3$ from $x = 1$ to $x = 2$? *(Numeric)*
- ✅ **7**

*Feedback:* $\frac{8 - 1}{2 - 1} = 7$.

**Q5.** Which statement about $f(x) = |x - 2|$ at $x = 2$ is true? *(Multiple choice)*
- ✅ A. It is continuous, but it has no derivative.
- B. It has a derivative, but it is not continuous.
- C. It is continuous and its derivative is 0.
- D. It is not continuous and has no derivative.

*Feedback:* The graph has no break, but it has a corner. The slope is $-1$ on the left and 1 on the right.

**Q6.** The tangent line to $y = x^2$ at $x = 4$ is $y = 8x + b$. What is $b$? *(Numeric)*
- ✅ **-16**

*Feedback:* The line goes through $(4, 16)$, so $16 = 32 + b$ and $b = -16$.

**Q7.** $f(x) = 2x^3 - 5x + 1$. What is $f^{\prime}(2)$? *(Numeric)*
- ✅ **19**

*Feedback:* $f^{\prime}(x) = 6x^2 - 5$, and $6 \cdot 4 - 5 = 19$.

**Q8.** What is the derivative of $x^3e^x$? *(Multiple choice)*
- A. $3x^2e^x$
- ✅ B. $(x^3 + 3x^2)e^x$
- C. $3x^2 + e^x$
- D. $3x^3e^{x-1}$

*Feedback:* Product rule: $3x^2e^x + x^3e^x = (x^3 + 3x^2)e^x$.

**Q9.** $f(x) = \frac{x + 3}{x - 1}$. What is $f^{\prime}(3)$? *(Numeric)*
- ✅ **-1**

*Feedback:* $f^{\prime}(x) = \frac{(x - 1) - (x + 3)}{(x - 1)^2} = \frac{-4}{(x - 1)^2}$, and at 3 this is $\frac{-4}{4} = -1$.

**Q10.** What is the derivative of $(x^2 + 5)^4$? *(Multiple choice)*
- A. $4(x^2 + 5)^3$
- B. $4(2x)^3$
- ✅ C. $8x(x^2 + 5)^3$
- D. $8x(x^2 + 5)^4$

*Feedback:* Chain rule: $4(x^2 + 5)^3 \cdot 2x = 8x(x^2 + 5)^3$.

**Q11.** $f(x) = e^{3x}$. What is $f^{\prime}(0)$? *(Numeric)*
- ✅ **3**

*Feedback:* $f^{\prime}(x) = 3e^{3x}$, and $3e^0 = 3$.

**Q12.** A model has the error $E(w) = (3w - 12)^2$. What is $E^{\prime}(5)$? *(Numeric)*
- ✅ **18**

*Feedback:* Chain rule: $E^{\prime}(w) = 2(3w - 12) \cdot 3$, and at 5 this is $2 \cdot 3 \cdot 3 = 18$. It is positive, so a larger weight makes the error larger.

---

## 3. Lesson checks

### Lesson 6.1 check

1. What is $\lim_{x \to 2} (x^2 + 3x)$? *(Numeric)* ✅ **10**
2. What is $\lim_{x \to 5} \frac{x^2 - 25}{x - 5}$? *(Numeric)* ✅ **10**
3. As $x$ approaches 3 from both sides, $f(x)$ approaches 4. But $f(3) = 7$. What is $\lim_{x \to 3} f(x)$? *(MC)* A. $7$ · ✅ B. $4$ · C. It does not exist. · D. $5.5$
4. What is $\lim_{h \to 0} \frac{(1 + h)^2 - 1}{h}$? *(Numeric)* ✅ **2**
5. Let $f(x) = x^2$ for $x < 1$ and $f(x) = x + 2$ for $x \ge 1$. Match each limit with its value. *(Matching)*

| Item | ✅ Answer |
|---|---|
| $\lim_{x \to 1^-} f(x)$ | 1 |
| $\lim_{x \to 1^+} f(x)$ | 3 |
| $\lim_{x \to 1} f(x)$ | does not exist |

6. What is $\lim_{x \to \infty} \frac{4x + 1}{2x - 3}$? *(Numeric)* ✅ **2**
7. You substitute $x = a$ into a quotient and get $\frac{0}{0}$. What does this tell you? *(MC)* A. The limit is 0. · B. The limit is 1. · C. The limit does not exist. · ✅ D. Nothing yet. Rewrite the quotient first.

### Lesson 6.2 check

1. What is the average rate of change of $f(x) = x^2 + 1$ from $x = 1$ to $x = 3$? *(Numeric)* ✅ **4**
2. The derivative of $f(x) = x^2$ is $f^{\prime}(x) = 2x$. What is the slope of the graph at $x = -3$? *(Numeric)* ✅ **-6**
3. $T(t)$ is the temperature in °C, $t$ hours after noon, and $T^{\prime}(5) = -2$. What does this mean? *(MC)* A. At 5 p.m. the temperature is −2 °C. · B. The temperature fell 2 °C from noon to 5 p.m. · ✅ C. At 5 p.m. the temperature is falling at 2 °C per hour. · D. The temperature stops changing after 5 hours.
4. What is the derivative of $f(x) = 4x - 7$? *(Numeric)* ✅ **4**
5. For $f(x) = x^2 + 3x$, the quotient $\frac{f(x + h) - f(x)}{h}$ simplifies to $2x + 3 + h$. What is $f^{\prime}(2)$? *(Numeric)* ✅ **7**
6. Which line is tangent to $y = x^2$ at $x = 1$? *(MC)* A. $y = 2x$ · ✅ B. $y = 2x - 1$ · C. $y = 2x + 1$ · D. $y = x$
7. Match what you know about the derivative at $a$ with the graph there. *(Matching)*

| Item | ✅ Answer |
|---|---|
| $f'(a) = 5$ | rises steeply |
| $f'(a) = -0.2$ | falls gently |
| $f'(a) = 0$ | is flat |
| $f'(a)$ does not exist | may have a corner |


### Lesson 6.3 check

1. $f(x) = x^5$. What is $f^{\prime}(2)$? *(Numeric)* ✅ **80**
2. What is the derivative of $3x^4 - 2x + 9$? *(MC)* A. $12x^3 - 2x$ · B. $12x^3 + 7$ · ✅ C. $12x^3 - 2$ · D. $3x^3 - 2$
3. Match each function with its derivative. *(Matching)*

| Item | ✅ Answer |
|---|---|
| $\sqrt{x}$ | 1/(2√x) |
| $\frac{1}{x}$ | −1/x² |
| $\ln x$ | 1/x |
| $e^x$ | eˣ |
| $7$ | 0 |

4. $f(x) = (x + 1)(x^2 + 2)$. What is $f^{\prime}(1)$? *(Numeric)* ✅ **7**
5. What is the derivative of $xe^x$? *(MC)* A. $e^x$ · ✅ B. $(x + 1)e^x$ · C. $xe^x$ · D. $x^2e^{x-1}$
6. $f(x) = \frac{x}{x + 1}$. What is $f^{\prime}(1)$? Give a decimal. *(Numeric)* ✅ **0.25**
7. You know $f(2) = 3$, $f^{\prime}(2) = 4$, $g(2) = 5$ and $g^{\prime}(2) = -1$. What is the derivative of $f(x)\,g(x)$ at $x = 2$? *(Numeric)* ✅ **17**

### Lesson 6.4 check

1. What is the **inside** function of $\sqrt{5x + 2}$? *(MC)* A. $\sqrt{x}$ · ✅ B. $5x + 2$ · C. $5x$ · D. $\sqrt{5x}$
2. $f(x) = (2x + 1)^3$. What is $f^{\prime}(1)$? *(Numeric)* ✅ **54**
3. What is the derivative of $e^{4x}$? *(MC)* A. $e^{4x}$ · B. $4xe^{4x-1}$ · ✅ C. $4e^{4x}$ · D. $4e^x$
4. $f(x) = \ln(x^2 + 4)$. What is $f^{\prime}(2)$? Give a decimal. *(Numeric)* ✅ **0.5**
5. You know $g(1) = 3$, $g^{\prime}(1) = 2$, $f^{\prime}(3) = 5$ and $f^{\prime}(1) = 7$. What is the derivative of $f(g(x))$ at $x = 1$? *(Numeric)* ✅ **10**
6. Match each function with its derivative. *(Matching)*

| Item | ✅ Answer |
|---|---|
| $(x^2 + 1)^3$ | 6x(x² + 1)² |
| $e^{-x}$ | −e⁻ˣ |
| $\ln(3x)$ | 1/x |
| $\sqrt{2x}$ | 1/√(2x) |

7. $y$ changes 3 times as fast as $u$, and $\frac{du}{dx} = -2$. What is $\frac{dy}{dx}$? *(Numeric)* ✅ **-6**

---

## 4. Seatwork prompts

1. **Limits by substitution and by factoring.** Find (a) $\lim_{x \to 3} (2x^2 - x)$, (b) $\lim_{x \to -2} \frac{x^2 - 4}{x + 2}$, (c) $\lim_{x \to 1} \frac{x^2 + 2x - 3}{x - 1}$. *(Answers: 15; $-4$; 4.)*
2. **One side at a time.** Let $f(x) = 2x$ for $x < 3$ and $f(x) = 9 - x$ for $x \ge 3$. Draw the graph and find the left and right limits at 3. Does $\lim_{x \to 3} f(x)$ exist? *(Answer: both one-sided limits are 6, so the limit exists and is 6.)*
3. **Far away.** Find (a) $\lim_{x \to \infty} \frac{5x - 1}{x + 4}$ and (b) $\lim_{x \to \infty} \frac{2x}{x^2 + 1}$. *(Answers: 5; 0.)*
4. **Average rate and exact rate.** A ball falls $5t^2$ meters in $t$ seconds. Find its average speed from $t = 2$ to $t = 3$, and its exact speed at $t = 2$. *(Answers: 25 m/s; 20 m/s.)*
5. **From the definition.** Use the limit definition to find the derivative of (a) $f(x) = 5x - 1$ and (b) $f(x) = x^2 + 2x$. *(Answers: 5; $2x + 2$.)*
6. **Meaning.** $C(n)$ is the cost in pesos of making $n$ shirts, and $C'(50) = 120$. Explain in one sentence what this means. *(Answer: when 50 shirts are being made, the cost grows by about ₱120 for each extra shirt.)*
7. **Tangent line.** Find the tangent line to $y = x^3$ at $x = 1$, and use it to estimate $1.02^3$. *(Answers: $y = 3x - 2$; 1.06. The exact value is 1.061208.)*
8. **Rules.** Differentiate (a) $6x^4 - 3x^2 + 8$, (b) $\frac{4}{x} + 2\sqrt{x}$, (c) $x^3e^x$, (d) $\frac{3x}{x + 2}$. *(Answers: $24x^3 - 6x$; $-\frac{4}{x^2} + \frac{1}{\sqrt{x}}$; $(x^3 + 3x^2)e^x$; $\frac{6}{(x + 2)^2}$.)*
9. **Find the mistake.** A classmate writes $\big(x^2 \cdot x^3\big)' = 2x \cdot 3x^2 = 6x^3$. What went wrong, and what is the right answer? *(Answer: they multiplied the two derivatives. The product rule gives $2x \cdot x^3 + x^2 \cdot 3x^2 = 5x^4$, the same as differentiating $x^5$.)*
10. **Chain rule.** Differentiate (a) $(4x - 1)^3$, (b) $e^{x^2}$, (c) $\ln(5x + 2)$, (d) $x(2x + 1)^4$. *(Answers: $12(4x - 1)^2$; $2xe^{x^2}$; $\frac{5}{5x + 2}$; $(2x + 1)^3(10x + 1)$.)*
11. **Error of a model.** A model has the error $E(w) = (4w - 8)^2$. Find $E'(1)$. Should $w$ be a little larger or a little smaller to reduce the error? *(Answer: $E'(1) = 2(-4)(4) = -32$. The error falls as $w$ grows, so $w$ should be a little larger.)*

## 5. Laboratory exercises (Python)

1. In the Lesson 6.1 cell **A table of values**, change the function and the point to check your answers for **Limits by substitution and by factoring**.
2. In the Lesson 6.1 cell **Far away**, check both answers of the **Far away** seatwork. *(Answer: the values approach 5 and 0.)*
3. In the Lesson 6.2 cell **Shorter and shorter intervals**, change the time from 1 to 2. What speed do the values approach? *(Answer: 20 meters per second.)*
4. In the Lesson 6.2 cell **A function and its derivative**, change `f` to `x**3 - 3*x` and use `x = np.linspace(-2.5, 2.5, 100)`. Where is the graph flat? *(Answer: at $x = -1$ and $x = 1$.)*
5. In the Lesson 6.3 cell **Polynomials**, check answer (a) of the **Rules** seatwork. Write a 0 for each missing power. *(Answer: `np.polyder([6, 0, -3, 0, 8])` gives `[24, 0, -6, 0]`.)*
6. In the Lesson 6.3 cell **A checker for derivatives**, add lines for answers (b), (c) and (d) of the **Rules** seatwork and compare at $x = 2$. *(Answer: about $-0.2929$; 147.7811; 0.375.)*
7. In the Lesson 6.4 cell **Checking the chain rule**, add lines that check your **Chain rule** seatwork.
8. In the Lesson 6.4 cell **Forward, then backward**, set `w = 3.0`. What is `dE_dw`, and what does it tell you? *(Answer: 0. The prediction is exactly 6, and at that moment a small change in the weight does not change the error.)*
9. Complete all four **Your turn** exercises (Lessons 6.1 to 6.4) and take a screenshot of each ✓ message as proof of completion.
10. *(Optional)* Open `week06-limits-and-derivatives.ipynb` in Jupyter and run every cell.
