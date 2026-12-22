# Week 7 OpenLearning pack

Copy-ready material for entering Week 7 into OpenLearning by hand. The same content runs on the course website in `weeks/week-07/`.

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
| Week 7 Overview | `index.html` | Text |
| 7.1 Partial derivatives | `lesson-7-1.html` | Video (your recording), text with the surface graph, quiz widget for the check |
| 7.2 The gradient | `lesson-7-2.html` | Video, text with the level curves, quiz widget |
| 7.3 Maxima and minima | `lesson-7-3.html` | Video, text with the graphs, quiz widget |
| 7.4 Maxima and minima with two inputs | `lesson-7-4.html` | Video, text with the graphs, quiz widget, link to the lesson page or the `.ipynb` |
| Week 7 Practice Quiz | `quiz.html` | Quiz widget |

Keep the lesson order on every page: **Discussion (video first, then the notes) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`. Partial derivatives use `\frac{\partial f}{\partial x}`, the gradient is `\nabla f`, vectors use `\begin{bmatrix} a \\ b \end{bmatrix}`, and `f^{\prime}(x)` is the same as `f'(x)`.

Diagrams: on the website they are interactive. For OpenLearning, take a screenshot of each figure (or of the matching slide in `slides/`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week07-gradients-and-extrema.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (12 items)

**Q1.** $f(x, y) = 4x^2y - 3y$. What is $f_x(1, 2)$? *(Numeric)*
- ✅ **16**

*Feedback:* $f_x = 8xy$, and $8 \cdot 1 \cdot 2 = 16$.

**Q2.** $f(x, y) = x\,e^{2y}$. What is $f_y$? *(Multiple choice)*
- A. $e^{2y}$
- ✅ B. $2x\,e^{2y}$
- C. $x\,e^{2y}$
- D. $2y\,e^{2y}$

*Feedback:* The factor $x$ is a constant, and the chain rule gives $2e^{2y}$.

**Q3.** $f(x, y) = x^2y^3$. What is $f_{xy}(1, 2)$? *(Numeric)*
- ✅ **24**

*Feedback:* $f_x = 2xy^3$, then $f_{xy} = 6xy^2$, and $6 \cdot 1 \cdot 4 = 24$.

**Q4.** At a point, $f_x = 4$ and $f_y = -1$. About how much does $f$ change when $x$ grows by 0.1 and $y$ grows by 0.2? *(Numeric)*
- ✅ **0.2**

*Feedback:* $\Delta f \approx 4(0.1) - 1(0.2) = 0.4 - 0.2 = 0.2$.

**Q5.** $f(x, y) = x^2 - xy$. What is $\nabla f(2, 1)$? *(Multiple choice)*
- ✅ A. $\begin{bmatrix} 3 \\ -2 \end{bmatrix}$
- B. $\begin{bmatrix} 4 \\ -1 \end{bmatrix}$
- C. $\begin{bmatrix} 3 \\ 2 \end{bmatrix}$
- D. $\begin{bmatrix} 4 \\ -2 \end{bmatrix}$

*Feedback:* $f_x = 2x - y = 3$ and $f_y = -x = -2$.

**Q6.** At a point, $\nabla f = \begin{bmatrix} 5 \\ -12 \end{bmatrix}$. What is the largest rate of increase of $f$ there? *(Numeric)*
- ✅ **13**

*Feedback:* The length of the gradient is $\sqrt{25 + 144} = \sqrt{169} = 13$.

**Q7.** The rate of change of $f$ in the direction $\mathbf{u}$ is 0, and $\nabla f$ is not zero. What do you know? *(Multiple choice)*
- A. $\mathbf{u}$ points along the gradient.
- B. $\mathbf{u}$ points opposite to the gradient.
- ✅ C. $\mathbf{u}$ is at a right angle to the gradient.
- D. The point is a maximum.

*Feedback:* The rate is $\lVert \nabla f \rVert \cos \theta$. It is 0 only when $\theta = 90^\circ$, along the level curve.

**Q8.** $f(x) = 2x^3 - 24x$. At which $x$ does $f$ have a local **minimum**? *(Numeric)*
- ✅ **2**

*Feedback:* $f^{\prime}(x) = 6x^2 - 24 = 0$ at $x = \pm 2$. Since $f^{\prime\prime}(x) = 12x$ is positive at 2, the minimum is at $x = 2$.

**Q9.** What is the smallest value of $f(x) = x^2 - 2x + 3$ for $2 \le x \le 5$? *(Numeric)*
- ✅ **3**

*Feedback:* The critical point $x = 1$ is outside the interval, so compare the endpoints: $f(2) = 3$ and $f(5) = 18$.

**Q10.** At a critical point, $f_{xx} = 4$, $f_{yy} = 1$ and $f_{xy} = 3$. What kind of point is it? *(Multiple choice)*
- A. a local minimum
- B. a local maximum
- ✅ C. a saddle point
- D. not decided by the test

*Feedback:* $D = 4 \cdot 1 - 3^2 = -5 < 0$, so it is a saddle point, even though $f_{xx} > 0$.

**Q11.** $f(x, y) = x^2 + y^2 - 2x - 8y + 20$. What is its smallest value? *(Numeric)*
- ✅ **3**

*Feedback:* The critical point is $(1, 4)$, and $1 + 16 - 2 - 32 + 20 = 3$. Here $D = 4 > 0$ and $f_{xx} = 2 > 0$, so it is a minimum.

**Q12.** A model has the error $E(w) = (w - 1)^2 + (w - 4)^2$. Which $w$ gives the smallest error? *(Numeric)*
- ✅ **2.5**

*Feedback:* $E^{\prime}(w) = 2(w - 1) + 2(w - 4) = 4w - 10 = 0$ at $w = 2.5$, and $E^{\prime\prime} = 4 > 0$.

---

## 3. Lesson checks

### Lesson 7.1 check

1. $f(x, y) = x^2 + 3xy$. What is $f(2, 1)$? *(Numeric)* ✅ **10**
2. $f(x, y) = x^2 + 3xy$. What is $f_x$? *(MC)* A. $2x + 3$ · ✅ B. $2x + 3y$ · C. $2x + 3x$ · D. $3x$
3. $f(x, y) = 5x^2y - y^3$. What is $f_y(2, 1)$? *(Numeric)* ✅ **17**
4. Let $f(x, y) = x^2y + y^2$. Match each derivative with its formula. *(Matching)*

| Item | ✅ Answer |
|---|---|
| $f_x$ | 2xy |
| $f_y$ | x² + 2y |
| $f_{xx}$ | 2y |
| $f_{xy}$ | 2x |
| $f_{yy}$ | 2 |

5. What is $\frac{\partial}{\partial y}\, e^{3y + x}$? *(MC)* A. $e^{3y + x}$ · ✅ B. $3e^{3y + x}$ · C. $(3 + x)\,e^{3y + x}$ · D. $3y\,e^{3y + x}$
6. At $(4, 1)$ a function has $f = 20$, $f_x = 3$ and $f_y = -2$. Estimate $f(4.1, 1.2)$. *(Numeric)* ✅ **19.9**
7. $n(t, p)$ is the number of cups sold at temperature $t$ and price $p$, and $\frac{\partial n}{\partial p} = -2$. What does this mean? *(MC)* A. Each cup costs 2 pesos less. · ✅ B. If the temperature stays the same, one more peso means about 2 fewer cups. · C. If the price stays the same, one more degree means about 2 fewer cups. · D. The stall loses 2 pesos per cup.

### Lesson 7.2 check

1. $f(x, y) = x^2 + 5y$. What is $\nabla f$? *(MC)* A. $\begin{bmatrix} 2x \\ 5y \end{bmatrix}$ · ✅ B. $\begin{bmatrix} 2x \\ 5 \end{bmatrix}$ · C. $2x + 5$ · D. $\begin{bmatrix} 5 \\ 2x \end{bmatrix}$
2. $f(x, y) = xy^2$. What is the **second** entry of $\nabla f(3, 2)$? *(Numeric)* ✅ **12**
3. At a point, $\nabla f = \begin{bmatrix} 6 \\ 8 \end{bmatrix}$. What is the fastest rate at which $f$ can increase from there? *(Numeric)* ✅ **10**
4. At a point, $\nabla f = \begin{bmatrix} 5 \\ 10 \end{bmatrix}$. What is the rate of change in the direction $\mathbf{u} = \begin{bmatrix} 0.6 \\ 0.8 \end{bmatrix}$? *(Numeric)* ✅ **11**
5. At a point, $\lVert \nabla f \rVert = 7$. Match each direction with the rate of change of $f$. *(Matching)*

| Item | ✅ Answer |
|---|---|
| along the gradient | 7 |
| opposite to the gradient | −7 |
| at 90° to the gradient | 0 |
| at 60° to the gradient | 3.5 |

6. You walk along a level curve of $f$. What is true? *(MC)* A. $f$ increases as fast as possible. · B. You walk in the direction of the gradient. · ✅ C. $f$ stays the same, and the gradient is perpendicular to your path. · D. The gradient is zero.
7. A model has the error $E(w, b)$, and right now $\nabla E = \begin{bmatrix} 3 \\ -1 \end{bmatrix}$. Which small change lowers the error fastest? *(MC)* A. Raise $w$ and lower $b$. · ✅ B. Lower $w$ and raise $b$. · C. Raise both. · D. Lower both.

### Lesson 7.3 check

1. $f(x) = x^2 - 6x + 1$. At which $x$ is the critical point? *(Numeric)* ✅ **3**
2. At $x = 4$, $f^{\prime}$ changes from positive to negative. What does $f$ have there? *(MC)* A. a local minimum · ✅ B. a local maximum · C. neither · D. not enough information
3. Each function has $f^{\prime}(c) = 0$ at the given point. Match each one with what happens there. *(Matching)*

| Item | ✅ Answer |
|---|---|
| $x^2 + 1$ at 0 | local minimum |
| $5 - x^2$ at 0 | local maximum |
| $x^3$ at 0 | neither |

4. $f(x) = x^3 - 12x$. What is the value of the local **maximum**? *(Numeric)* ✅ **16**
5. What is the largest value of $f(x) = x^2 - 4x$ for $0 \le x \le 5$? *(Numeric)* ✅ **5**
6. $f^{\prime}(2) = 0$ and $f^{\prime\prime}(2) = 0$. What do you know about $x = 2$? *(MC)* A. It is a local maximum. · B. It is a local minimum. · C. It is neither. · ✅ D. Nothing yet. Check the sign of $f^{\prime}$ on both sides.
7. Two numbers have the sum 20. What is their largest possible product? *(Numeric)* ✅ **100**

### Lesson 7.4 check

1. $f(x, y) = x^2 + y^2 - 6x + 4y$. What is the $x$-coordinate of the critical point? *(Numeric)* ✅ **3**
2. At a critical point, $f_{xx} = 3$, $f_{yy} = 5$ and $f_{xy} = 2$. What is $D$? *(Numeric)* ✅ **11**
3. Match the values at a critical point with the kind of point. *(Matching)*

| Item | ✅ Answer |
|---|---|
| $D = 8$ and $f_{xx} = 2$ | local minimum |
| $D = 8$ and $f_{xx} = -2$ | local maximum |
| $D = -8$ and $f_{xx} = 2$ | saddle point |
| $D = 0$ and $f_{xx} = 2$ | not decided |

4. What kind of point is $(0, 0)$ for $f(x, y) = xy$? *(MC)* A. a local minimum · B. a local maximum · ✅ C. a saddle point · D. not a critical point
5. $f(x, y) = 12x + 8y - x^2 - 2y^2$. What is its largest value? *(Numeric)* ✅ **44**
6. At a point, $f_x = 0$ and $f_y = 3$. What do you know? *(MC)* A. It is a maximum. · B. It is a minimum. · C. It is a saddle point. · ✅ D. It is not a critical point.

---

## 4. Seatwork prompts

1. **Partial derivatives.** For $f(x, y) = 3x^2y - y^2 + 7$, find $f_x$ and $f_y$, and their values at $(2, 1)$. *(Answers: $f_x = 6xy$, $f_y = 3x^2 - 2y$; 12 and 10.)*
2. **With the chain rule.** Find both partial derivatives of $f(x, y) = e^{2x - y}$. *(Answers: $2e^{2x - y}$; $-e^{2x - y}$.)*
3. **Meaning.** $H(t, s)$ is the height of a plant in cm after $t$ weeks with $s$ hours of sun per day, and $\frac{\partial H}{\partial s} = 1.5$. Explain in one sentence what this means. *(Answer: after the same number of weeks, one more hour of sun per day goes with a plant about 1.5 cm taller.)*
4. **Small changes.** A rectangle has the sides $x = 2$ and $y = 1$ meters. Use partial derivatives of $A = xy$ to estimate the area when both sides grow by 0.1. Compare with the exact area. *(Answers: about $2 + 1(0.1) + 2(0.1) = 2.3$; exactly 2.31.)*
5. **The gradient.** For $f(x, y) = x^2 + 2y^2$, find $\nabla f(2, 1)$, the largest rate of increase there, and the direction of the fastest decrease. *(Answers: $\begin{bmatrix} 4 \\ 4 \end{bmatrix}$; $\sqrt{32} \approx 5.66$; the direction of $\begin{bmatrix} -1 \\ -1 \end{bmatrix}$.)*
6. **Any direction.** For $f(x, y) = xy + y^2$ at $(2, 1)$, find the rate of change in the direction of $\begin{bmatrix} 3 \\ 4 \end{bmatrix}$. *(Answer: $\nabla f = \begin{bmatrix} 1 \\ 4 \end{bmatrix}$ and $\mathbf{u} = \begin{bmatrix} 0.6 \\ 0.8 \end{bmatrix}$, so the rate is 3.8.)*
7. **One variable.** Find the critical points of $f(x) = x^3 - 6x^2 + 9x$ and classify them. Then find the largest and smallest values for $0 \le x \le 5$. *(Answers: local maximum 4 at $x = 1$, local minimum 0 at $x = 3$; the largest value is 20 at $x = 5$, and the smallest is 0 at $x = 0$ and $x = 3$.)*
8. **A better fence.** Solve the fence problem of Lesson 7.3 again with 60 meters of fence. *(Answer: 15 m by 30 m, with 450 square meters.)*
9. **Two variables.** Find and classify the critical point of $f(x, y) = x^2 + 3y^2 + 2xy - 4x$. *(Answer: $(3, -1)$, with $D = 8$ and $f_{xx} = 2$: a local minimum with the value $-6$.)*
10. **Find the mistake.** For $f(x, y) = x^3 - 12x - y^2$, a classmate says: “At $(2, 0)$ the gradient is zero and $f_{xx} = 12 > 0$, so it is a minimum.” What went wrong? *(Answer: they did not check $D$. Here $D = 12 \cdot (-2) = -24 < 0$, so it is a saddle point. The other critical point, $(-2, 0)$, is a local maximum.)*
11. **Fit a line.** Find the line $p = wx + b$ with the smallest total squared error for the points $(0, 1)$, $(1, 3)$ and $(2, 2)$. *(Answer: $w = 0.5$ and $b = 1.5$, with the error 1.5.)*

## 5. Laboratory exercises (Python)

1. In the Lesson 7.1 cell **Estimating both partial derivatives**, change `f`, the point and the formulas to check your answers for **Partial derivatives**.
2. In the Lesson 7.1 cell **One slice of a surface**, hold $x$ still at 0, 1 and 2 instead and plot against $y$. What changes? *(Answer: nothing but the axis label, because $x$ and $y$ play the same role in $9 - x^2 - y^2$.)*
3. In the Lesson 7.2 cell **Checking a gradient**, estimate the gradient of $g(x, y, z) = x^2 + yz$ at $(1, 2, 5)$. *(Answer: 2, 5 and 2.)*
4. In the Lesson 7.2 cell **The rate in every direction**, use the gradient from **Any direction**. What are the best angle and the largest rate? *(Answer: 76 degrees and about 4.123, the length of the gradient.)*
5. In the Lesson 7.3 cell **Find the critical points of a polynomial**, check your answers for **One variable**. *(Answer: use `p = [1, -6, 9, 0]`.)*
6. In the Lesson 7.3 cell **The best price**, change the cost of a snack from 20 to 30 pesos. What is the best price now? *(Answer: 45 pesos, with a profit of 450.)*
7. In the Lesson 7.4 cell **Solve for the critical point**, check your answer for **Two variables**. *(Answer: use the matrix with the rows 2, 2 and 2, 6 and the right side 4, 0.)*
8. In the Lesson 7.4 cell **The best line**, check your answer for **Fit a line**. Then add the point $(3, 5)$ and run the cell again. *(Answer: $w = 1.1$ and $b = 1.1$, with the error 2.7.)*
9. Complete all four **Your turn** exercises (Lessons 7.1 to 7.4) and take a screenshot of each ✓ message as proof of completion.
10. *(Optional)* Open `week07-gradients-and-extrema.ipynb` in Jupyter and run every cell.
