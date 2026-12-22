# Week 8 OpenLearning pack

Copy-ready material for entering Week 8 into OpenLearning by hand. The same content runs on the course website in `weeks/week-08/`.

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
| Week 8 Overview | `index.html` | Text |
| 8.1 Area under a curve | `lesson-8-1.html` | Video (your recording), text with the graphs, quiz widget for the check |
| 8.2 The definite integral | `lesson-8-2.html` | Video, text with the graph, quiz widget |
| 8.3 Antiderivatives and the fundamental theorem | `lesson-8-3.html` | Video, text with the graphs, quiz widget |
| 8.4 Using integrals | `lesson-8-4.html` | Video, text with the graphs, quiz widget, link to the lesson page or the `.ipynb` |
| Week 8 Practice Quiz | `quiz.html` | Quiz widget |

Keep the lesson order on every page: **Discussion (video first, then the notes) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`. A definite integral is `\int_0^3 x^2\,dx`, a sum is `\sum_{i=1}^{n}`, and the bracket with limits is `\left[ F(x) \right]_a^b`.

Diagrams: on the website they are interactive. For OpenLearning, take a screenshot of each figure (or of the matching slide in `slides/`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week08-integrals.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (12 items)

**Q1.** $f(x) = 2x + 1$ from 0 to 3 with $n = 3$ rectangles. What is the **left** sum $L_3$? *(Numeric)*
- ✅ **9**

*Feedback:* $\Delta x = 1$, and $f(0) + f(1) + f(2) = 1 + 3 + 5 = 9$.

**Q2.** $f$ is positive and increasing from 0 to 10. Which statement is true? *(Multiple choice)*
- A. $L_n$ is too large and $R_n$ is too small.
- ✅ B. $L_n$ is too small and $R_n$ is too large.
- C. Both are too small.
- D. Both are exact.

*Feedback:* In each strip the function is lowest at the left end and highest at the right end.

**Q3.** $f$ is increasing with $f(0) = 2$ and $f(5) = 8$. You use $n = 100$ rectangles from 0 to 5. What is $R_n - L_n$? *(Numeric)*
- ✅ **0.3**

*Feedback:* The gap is $(f(b) - f(a))\,\Delta x = 6 \cdot 0.05 = 0.3$.

**Q4.** What is $\int_0^8 (6 - x)\,dx$? *(Numeric)*
- ✅ **16**

*Feedback:* Above the axis: $\frac{1}{2} \cdot 6 \cdot 6 = 18$. Below it: $\frac{1}{2} \cdot 2 \cdot 2 = 2$. The integral is $18 - 2 = 16$.

**Q5.** $\int_0^4 f(x)\,dx = 7$. What is $\int_0^4 (2f(x) + 3)\,dx$? *(Numeric)*
- ✅ **26**

*Feedback:* $2 \cdot 7 + 3 \cdot 4 = 14 + 12 = 26$.

**Q6.** $\int_1^6 f(x)\,dx = 9$ and $\int_4^6 f(x)\,dx = 11$. What is $\int_1^4 f(x)\,dx$? *(Multiple choice)*
- A. 20
- B. 2
- ✅ C. $-2$
- D. impossible, because an integral cannot be negative

*Feedback:* $9 - 11 = -2$. An integral is negative when more area is below the axis than above it.

**Q7.** What is $\int \left(x^4 + \frac{2}{x}\right)dx$ for $x > 0$? *(Multiple choice)*
- ✅ A. $\frac{x^5}{5} + 2\ln x + C$
- B. $4x^3 - \frac{2}{x^2} + C$
- C. $\frac{x^5}{5} + \frac{2}{x^2} + C$
- D. $x^5 + 2\ln x + C$

*Feedback:* Raise the power by 1 and divide by 5. The antiderivative of $\frac{1}{x}$ is $\ln x$. The second option is the derivative.

**Q8.** What is $\int_1^2 (6x^2 - 2x)\,dx$? *(Numeric)*
- ✅ **11**

*Feedback:* $\left[ 2x^3 - x^2 \right]_1^2 = (16 - 4) - (2 - 1) = 11$.

**Q9.** $A(x) = \int_0^x \frac{1}{1 + t^2}\,dt$. What is $A^{\prime}(x)$? *(Multiple choice)*
- ✅ A. $\frac{1}{1 + x^2}$
- B. $\frac{1}{1 + x^2} - 1$
- C. $\frac{-2x}{(1 + x^2)^2}$
- D. $0$

*Feedback:* By part 1 of the fundamental theorem, the area grows at the rate given by the height, $f(x)$.

**Q10.** A battery holds 40 units of charge. It is drained at the rate $3 + 2t$ units per hour. How many units are left after 4 hours? *(Numeric)*
- ✅ **12**

*Feedback:* The loss is $\left[ 3t + t^2 \right]_0^4 = 12 + 16 = 28$, and $40 - 28 = 12$.

**Q11.** What is the area between $y = x^2$ and $y = 3x$? *(Numeric)*
- ✅ **4.5**

*Feedback:* They meet at $x = 0$ and $x = 3$, and the line is on top: $\int_0^3 (3x - x^2)\,dx = 13.5 - 9 = 4.5$.

**Q12.** At the input $x$, a model has the squared error $E(x) = 6x^2$. What is its average error for inputs from 0 to 2? *(Numeric)*
- ✅ **8**

*Feedback:* $\frac{1}{2} \int_0^2 6x^2\,dx = \frac{1}{2}\left[ 2x^3 \right]_0^2 = \frac{16}{2} = 8$.

---

## 3. Lesson checks

### Lesson 8.1 check

1. A pump moves 15 liters per minute for 6 minutes. What is the area under the graph of its rate? *(Numeric)* ✅ **90**
2. You cut the interval from 2 to 10 into 16 strips. What is $\Delta x$? *(Numeric)* ✅ **0.5**
3. $f(x) = x^2 + 1$ from 0 to 2 with $n = 2$ rectangles. What is the **right** sum $R_2$? *(Numeric)* ✅ **7**
4. The same function, interval and $n = 2$. What is the **midpoint** sum $M_2$? *(Numeric)* ✅ **4.5**
5. $f$ is positive and **decreasing**. What do you know about the right sum? *(MC)* A. It is too large. · ✅ B. It is too small. · C. It is exact. · D. It depends on $n$.
6. Match each graph with the meaning of the area under it. *(Matching)*

| Item | ✅ Answer |
|---|---|
| speed (m/s) against time (s) | distance in meters |
| power (kW) against time (h) | energy in kWh |
| income (pesos per day) against time (days) | money in pesos |

7. What turns the estimate with rectangles into the exact area? *(MC)* A. using the midpoint of each strip · B. taking the average of $L_n$ and $R_n$ · ✅ C. letting the number of rectangles go to infinity · D. using a rectangle of height $f(b)$

### Lesson 8.2 check

1. What is $\int_2^7 4\,dx$? *(Numeric)* ✅ **20**
2. What is $\int_0^6 x\,dx$? *(Numeric)* ✅ **18**
3. Between $a$ and $b$, a graph has an area of 5 above the axis and an area of 7 below it. What is the integral from $a$ to $b$? *(Numeric)* ✅ **-2**
4. $\int_1^8 f(x)\,dx = 12$ and $\int_1^3 f(x)\,dx = 5$. What is $\int_3^8 f(x)\,dx$? *(Numeric)* ✅ **7**
5. $\int_0^2 f(x)\,dx = 6$ and $\int_0^2 g(x)\,dx = -1$. Match each integral with its value. *(Matching)*

| Item | ✅ Answer |
|---|---|
| $\int_0^2 (f(x) + g(x))\,dx$ | 5 |
| $\int_0^2 3g(x)\,dx$ | −3 |
| $\int_2^0 f(x)\,dx$ | −6 |
| $\int_2^2 f(x)\,dx$ | 0 |

6. What does $\int_a^b f(x)\,dx = 0$ tell you? *(MC)* A. $f(x)$ is 0 everywhere. · B. $a = b$. · ✅ C. The areas above and below the axis are equal. · D. $f$ has a critical point.
7. For all $x$ from 0 to 4, $2 \le f(x) \le 5$. Which value is **not** possible for $\int_0^4 f(x)\,dx$? *(MC)* A. 8 · B. 13 · C. 20 · ✅ D. 24

### Lesson 8.3 check

1. Which function is an antiderivative of $4x^3$? *(MC)* A. $12x^2$ · ✅ B. $x^4 + 7$ · C. $4x^4$ · D. $\frac{x^4}{4}$
2. Match each function with one of its antiderivatives. *(Matching)*

| Item | ✅ Answer |
|---|---|
| $x^2$ | x³ / 3 |
| $\frac{1}{x}$ for $x > 0$ | ln x |
| $e^{3x}$ | e³ˣ / 3 |
| $3$ | 3x |

3. What is $\int_0^2 3x^2\,dx$? *(Numeric)* ✅ **8**
4. What is $\int_1^3 (2x + 1)\,dx$? *(Numeric)* ✅ **10**
5. $F^{\prime}(x) = 2x$ and $F(3) = 10$. What is $F(0)$? *(Numeric)* ✅ **1**
6. $A(x) = \int_2^x \sqrt{t}\,dt$. What is $A^{\prime}(9)$? *(MC)* A. 0 · ✅ B. 3 · C. 7 · D. 18
7. What is $\int_{-1}^{1} (x^3 + 3)\,dx$? *(Numeric)* ✅ **6**

### Lesson 8.4 check

1. A plant is 5 cm tall and grows at the rate $2 + 0.5t$ cm per week. How tall is it after 4 weeks, in cm? *(Numeric)* ✅ **17**
2. A car has the velocity $v(t)$, and $\int_0^{10} v(t)\,dt = 0$. What do you know? *(MC)* A. The car did not move. · ✅ B. The car is back at its starting point. · C. The car drove at a constant speed. · D. The distance traveled is 0.
3. What is the area between $y = 6$ and $y = 2x$ from $x = 0$ to $x = 3$? *(Numeric)* ✅ **9**
4. Which integral gives the area between $y = 4x$ and $y = x^2$? *(MC)* A. $\int_0^4 (x^2 - 4x)\,dx$ · ✅ B. $\int_0^4 (4x - x^2)\,dx$ · C. $\int_0^2 (4x - x^2)\,dx$ · D. $\int_0^4 (4x + x^2)\,dx$
5. What is the average value of $f(x) = 3x^2$ from 0 to 4? *(Numeric)* ✅ **16**
6. Match each question with the integral that answers it. The rate $r(t)$ is positive at first and negative later. *(Matching)*

| Item | ✅ Answer |
|---|---|
| How much more water is in the tank after 8 minutes? | ∫ r(t) dt |
| How much water flowed through the pipe in either direction? | ∫ \|r(t)\| dt |
| What was the average rate? | (1/8) ∫ r(t) dt |

7. Waiting times follow $f(x) = e^{-x}$. What share of the answers takes **longer** than 2 seconds? Give two decimals. *(Numeric)* ✅ **0.14**

---

## 4. Seatwork prompts

1. **Rectangle sums.** For $f(x) = x^2 + 1$ from 0 to 4 with $n = 4$ rectangles, find the left, right and midpoint sums. Then find the exact area. *(Answers: $L_4 = 18$, $R_4 = 34$, $M_4 = 25$; exactly $\frac{76}{3} \approx 25.33$.)*
2. **From a table.** A jeepney's speed is read every 2 seconds: 10, 14, 15, 11 and 8 m/s. Estimate the distance in these 8 seconds with a left sum and with a right sum. Can you be sure that the true distance is between them? *(Answers: 100 m and 96 m. No: the speed first rises and then falls, so neither sum is certain to be too large or too small.)*
3. **Meaning.** $r(t)$ is the rate at which a pump moves water, in liters per minute. Explain in one sentence what $\int_5^{15} r(t)\,dt = 80$ means. *(Answer: from minute 5 to minute 15, the pump moves 80 liters.)*
4. **Signed area.** Sketch $f(x) = 3 - x$ from 0 to 5. Find the integral and the total area between the graph and the axis. *(Answers: $4.5 - 2 = 2.5$; $4.5 + 2 = 6.5$.)*
5. **Rules.** $\int_1^4 f(x)\,dx = 8$ and $\int_1^4 g(x)\,dx = 5$. Find $\int_1^4 (2f(x) - 3g(x))\,dx$ and $\int_4^1 f(x)\,dx$. *(Answers: 1; $-8$.)*
6. **Antiderivatives.** Find $\int (8x^3 - 6x + 1)\,dx$ and check your answer by differentiating. *(Answer: $2x^4 - 3x^2 + x + C$.)*
7. **Definite integrals.** Compute $\int_0^2 (3x^2 + 2)\,dx$, $\int_1^e \frac{4}{x}\,dx$ and $\int_{-1}^{1} (6x - 3x^2)\,dx$. *(Answers: 12; 4; $-2$.)*
8. **Integral and total area.** For $f(x) = x^2 - 1$ from 0 to 2, find the integral and the total area. *(Answers: $\frac{2}{3}$; $\frac{2}{3} + \frac{4}{3} = 2$.)*
9. **Net change.** A tank holds 20 liters. Water flows at the rate $6 - t$ liters per minute for 10 minutes. How much is in the tank at the end, and how much water flowed through the pipe in either direction? *(Answers: $20 + 10 = 30$ liters; $18 + 8 = 26$ liters.)*
10. **Between curves.** Find the area between $y = 4$ and $y = x^2$. *(Answer: from $-2$ to 2, $\frac{32}{3} \approx 10.67$.)*
11. **Average value.** Find the average value of $f(x) = x^2 + 1$ from 0 to 3, and the point where the function reaches it. *(Answers: 4; $c = \sqrt{3} \approx 1.73$.)*
12. **Find the mistake.** A classmate writes $\int_0^1 e^{2x}\,dx = \left[ e^{2x} \right]_0^1 = e^2$. There are two mistakes. *(Answer: the factor $\frac{1}{2}$ is missing, and $e^0$ is 1, not 0. The correct value is $\frac{e^2 - 1}{2} \approx 3.19$.)*

## 5. Laboratory exercises (Python)

1. In the Lesson 8.1 cell **Left, right and midpoint sums**, change `f`, `b` and `n` to check your answers for **Rectangle sums**.
2. In the Lesson 8.1 cell **A total from measurements**, enter the readings from **From a table**. *(Answer: 100 and 96.)*
3. In the Lesson 8.1 cell **More and more rectangles**, change `f` to $x^3$. Which number do the sums go to? *(Answer: 20.25.)*
4. In the Lesson 8.2 cell **Signed area and total area**, check your answers for **Signed area**. *(Answer: use `3 - x` and the limits 0 and 5.)*
5. In the Lesson 8.2 cell **The best constant answer**, let the inputs go from 0 to 6 and add 3 and 4 to the list of answers. Which answer is best now? *(Answer: 3, the middle, with the total error 9.)*
6. In the Lesson 8.3 cell **Antiderivatives of polynomials**, check your answer for **Antiderivatives**. *(Answer: use `p = [8, 0, -6, 1]`.)*
7. In the Lesson 8.4 cell **The area between two curves**, check your answer for **Between curves**. *(Answer: use `np.roots([1, 0, -4])`, the left end $-2$ and the width `4 / n`.)*
8. In the Lesson 8.4 cell **Shares as areas**, add the interval from 0 to 0.7. What share do you get? *(Answer: about 0.503, so half of all answers arrive within 0.7 seconds.)*
9. Complete all four **Your turn** exercises (Lessons 8.1 to 8.4) and take a screenshot of each ✓ message as proof of completion.
10. *(Optional)* Open `week08-integrals.ipynb` in Jupyter and run every cell.
