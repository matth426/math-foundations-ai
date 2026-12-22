# Week 15 OpenLearning pack

Copy-ready material for entering Week 15 into OpenLearning by hand. The same content runs on the course website in `weeks/week-15/`.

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
| Week 15 Overview | `index.html` | Text |
| 15.1 Numerical differentiation | `lesson-15-1.html` | Video (your recording), text with the graphs, quiz widget for the check |
| 15.2 The trapezoidal rule | `lesson-15-2.html` | Video, text with the graphs, quiz widget |
| 15.3 Simpson’s rule | `lesson-15-3.html` | Video, text with the graphs, quiz widget |
| 15.4 Monte Carlo simulation | `lesson-15-4.html` | Video, text with the graphs, quiz widget, link to the lesson page or the `.ipynb` |
| Week 15 Practice Quiz | `quiz.html` | Quiz widget |

Keep the lesson order on every page: **Discussion (video first, then the notes) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`. A difference is `\frac{f(x + h) - f(x)}{h}`, an integral is `\int_a^b f(x)\,dx`, and the standard error is `\frac{\sigma}{\sqrt{n}}`.

Numeric answers: where an answer is a rounded decimal, set a small tolerance (for example 0.001) so that rounded answers and fractions are accepted. For the answer 0.0002 in Lesson 15.3, use a tolerance of 0.000005, and for 0.002 in Lesson 15.1 and 0.004 in Lesson 15.4, use 0.00001.

Diagrams: on the website they are interactive. For OpenLearning, take a screenshot of each figure (or of the matching slide in `slides/`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week15-derivatives-integrals-and-simulation.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (12 items)

**Q1.** Take $f(x) = x^2$ at $x = 5$ with $h = 0.2$. What is the forward difference? *(Numeric)*
- ✅ **10.2**

*Feedback:* $\frac{5.2^2 - 5^2}{0.2} = \frac{27.04 - 25}{0.2} = 10.2$. The exact slope is 10.

**Q2.** Why is the central difference usually better than the forward difference? *(Multiple choice)*
- A. It uses a smaller step.
- ✅ B. It looks to both sides, so the largest part of the error cancels.
- C. It has no round-off error.
- D. It needs only one function value.

*Feedback:* The error of the central difference behaves like $h^2$, and the forward error behaves like $h$.

**Q3.** You make the step $h$ of a difference smaller and smaller. What happens to the error? *(Multiple choice)*
- A. It always becomes smaller.
- B. It always becomes larger.
- ✅ C. First it falls, and then it rises again because of round-off.
- D. It does not change.

*Feedback:* A large step has a large truncation error. A tiny step has a large round-off error, because two almost equal numbers are subtracted.

**Q4.** A drone is 4 m high after 1 second and 13 m high after 4 seconds. Estimate its speed at 2.5 seconds with the central difference, in m/s. *(Numeric)*
- ✅ **3**

*Feedback:* $\frac{13 - 4}{4 - 1} = 3$.

**Q5.** Approximate $\int_0^3 x^2\,dx$ with the trapezoidal rule and $n = 3$. *(Numeric)*
- ✅ **9.5**

*Feedback:* $1 \cdot \left(\frac{0}{2} + 1 + 4 + \frac{9}{2}\right) = 9.5$. The exact value is 9. The result is too large, because the curve bends upward.

**Q6.** Water flows into a tank with 0, 6, 8 and 4 liters per minute, measured every 2 minutes. How many liters is that, with the trapezoidal rule? *(Numeric)*
- ✅ **32**

*Feedback:* $2 \cdot \left(\frac{0}{2} + 6 + 8 + \frac{4}{2}\right) = 2 \cdot 16 = 32$.

**Q7.** Approximate $\int_0^4 f(x)\,dx$ with Simpson’s rule. The values of $f$ at 0, 1, 2, 3 and 4 are 1, 2, 3, 2 and 1. *(Numeric)*
- ✅ **8**

*Feedback:* $\frac{1}{3}(1 + 4 \cdot 2 + 2 \cdot 3 + 4 \cdot 2 + 1) = \frac{24}{3} = 8$.

**Q8.** You double the number of strips for a smooth function. What happens to the errors? *(Multiple choice)*
- A. Both are divided by 2.
- ✅ B. Trapezoidal: divided by 4. Simpson: divided by 16.
- C. Trapezoidal: divided by 16. Simpson: divided by 4.
- D. Both are divided by 4.

*Feedback:* The trapezoidal error behaves like $\frac{1}{n^2}$, and the Simpson error behaves like $\frac{1}{n^4}$.

**Q9.** For which integral does Simpson’s rule with $n = 2$ give the exact value? *(Multiple choice)*
- A. $\int_0^1 e^x\,dx$
- B. $\int_1^2 \frac{1}{x}\,dx$
- ✅ C. $\int_0^2 (x^3 - x)\,dx$
- D. $\int_0^1 \sqrt{x}\,dx$

*Feedback:* The rule is exact for polynomials up to degree 3. The other functions are not polynomials.

**Q10.** Raindrops fall at random on a map of 50 square kilometers. 240 of 1,000 drops land in a lake. Estimate the area of the lake in square kilometers. *(Numeric)*
- ✅ **12**

*Feedback:* $50 \cdot \frac{240}{1000} = 12$.

**Q11.** A Monte Carlo estimate with 2,000 cases has the standard error 0.06. How many cases do you need for 0.02? *(Numeric)*
- ✅ **18000**

*Feedback:* The error must become 3 times smaller, so you need $3^2 = 9$ times as many cases: $9 \cdot 2000 = 18{,}000$.

**Q12.** Which problem is the best one for Monte Carlo? *(Multiple choice)*
- A. $\int_0^1 x^2\,dx$
- B. the slope of a curve at one point
- C. the distance from five measured speeds
- ✅ D. the mean waiting time in a shop with many random steps

*Feedback:* You can describe the steps and simulate them, but there is no easy formula. The other three have simple and more exact methods.

---

## 3. Lesson checks

### Lesson 15.1 check

1. Take $f(x) = x^2$ at $x = 3$ with $h = 0.1$. What is the **forward** difference? *(Numeric)* ✅ **6.1**
2. Now take the **central** difference for the same function, point and step. What do you get? *(Numeric)* ✅ **6**
3. Which difference is it? *(Matching)*

| Item | ✅ Answer |
|---|---|
| $\frac{f(x) - f(x - h)}{h}$ | backward |
| $\frac{f(x + h) - f(x - h)}{2h}$ | central |
| $\frac{f(x + h) - f(x)}{h}$ | forward |

4. With $h = 0.2$, the error of a central difference is 0.008. About how large is it with $h = 0.1$? *(Numeric)* ✅ **0.002**
5. With $h = 10^{-15}$, a program gives a very bad slope. Why? *(MC)* A. The step is too large for a good secant line. · ✅ B. Two almost equal numbers are subtracted, and only rounded digits are left. · C. The function has no derivative. · D. Python cannot divide by $10^{-15}$.
6. The temperature is 26 °C at 8:00, 28 °C at 9:00 and 31 °C at 10:00. How fast does it rise at 9:00, in °C per hour? Use the central difference. *(Numeric)* ✅ **2.5**
7. A program claims that for $f(x, y) = xy^2$ the partial derivative for $y$ at $(5, 1)$ is 5. Check it with a central difference and $h = 0.1$. Which value do you get? *(Numeric)* ✅ **10**

### Lesson 15.2 check

1. A strip has the width 2. The heights at its ends are 3 and 5. What is the area of the trapezoid? *(Numeric)* ✅ **8**
2. Approximate $\int_0^2 x^2\,dx$ with the trapezoidal rule and $n = 2$. *(Numeric)* ✅ **3**
3. The graph of $f$ bends **downward** everywhere, like $\sqrt{x}$. What do you know about $T_n$? *(MC)* A. It is too large. · ✅ B. It is too small. · C. It is exact. · D. You cannot say anything.
4. With 10 strips, the error of the trapezoidal rule is about 0.08. About how large is it with 20 strips? *(Numeric)* ✅ **0.02**
5. A runner has the speeds 0, 2, 3, 3 and 2 m/s, measured every 5 seconds. About how many meters is that? *(Numeric)* ✅ **45**
6. You have a table with one value every hour. Why do you not use the midpoint rule? *(MC)* A. It is less exact than a left sum. · ✅ B. It needs the values in the middle of the hours, and you do not have them. · C. It works only for straight lines. · D. It needs the derivative.
7. An ROC curve goes through $(0, 0)$, $(0.2, 0.8)$ and $(1, 1)$. What is the area under it? *(Numeric)* ✅ **0.8**

### Lesson 15.3 check

1. Three points have the distance $\Delta x = 1$ and the heights 1, 3 and 2. What does Simpson’s rule give? *(Numeric)* ✅ **5**
2. What are the factors in Simpson’s rule for $n = 6$? *(MC)* A. 1, 2, 2, 2, 2, 2, 1 · B. 1, 4, 4, 4, 4, 4, 1 · ✅ C. 1, 4, 2, 4, 2, 4, 1 · D. 1, 4, 2, 2, 2, 4, 1
3. Use Simpson’s rule with $n = 2$ for $\int_0^2 x^3\,dx$. *(Numeric)* ✅ **4**
4. For the same strips you have $T = 6$ and $M = 4.5$. What is $\frac{2M + T}{3}$? *(Numeric)* ✅ **5**
5. With $n = 4$, the error of Simpson’s rule is about 0.0032. About how large is it with $n = 8$? *(Numeric)* ✅ **0.0002**
6. Which number of strips is impossible for Simpson’s rule? *(MC)* A. 2 · B. 6 · ✅ C. 7 · D. 100
7. You have noisy speeds from a sensor, one every second. You want the distance. What is the best choice? *(MC)* ✅ A. the trapezoidal rule · B. the antiderivative of the speed · C. Simpson’s rule, because its error is always smaller · D. the midpoint rule

### Lesson 15.4 check

1. 780 of 1,000 random points are inside the quarter circle. What is your estimate for $\pi$? *(Numeric)* ✅ **3.12**
2. You take random points between 2 and 7. The average height of $f$ at these points is 3.2. Estimate $\int_2^7 f(x)\,dx$. *(Numeric)* ✅ **16**
3. With 100 cases, the standard error is 0.04. How large is it with 10,000 cases? *(Numeric)* ✅ **0.004**
4. You want a standard error that is one third of the old one. How many times as many cases do you need? *(Numeric)* ✅ **9**
5. You want the mean of a function with 12 inputs. Why is Monte Carlo better than a grid with 10 values for each input? *(MC)* A. Random points are always more exact than a grid. · ✅ B. The grid needs $10^{12}$ function values, but the Monte Carlo error does not depend on the number of inputs. · C. Monte Carlo has no error. · D. A grid works only for polynomials.
6. In 500 simulated games, 150 games end with a win. What is the standard error of the estimated probability? Use at least 3 decimals. *(Numeric)* ✅ **0.0205**
7. Why do you set a seed, for example `default_rng(15)`? *(MC)* A. It makes the estimate more exact. · B. It makes the program faster. · ✅ C. You and others get the same random numbers again and can check the result. · D. It removes the standard error.

---

## 4. Seatwork prompts

1. **Two differences.** Take $f(x) = x^3$ at $x = 1$ with $h = 0.1$. Find the forward and the central difference, and compare them with the exact slope. *(Answer: 3.31 and 3.01. The exact slope is 3.)*
2. **A second derivative.** Approximate $f''(4)$ for $f(x) = x^2$ with $h = 0.5$. *(Answer: $\frac{20.25 - 32 + 12.25}{0.25} = 2$, which is exact.)*
3. **A growing plant.** A plant is 3, 4, 7 and 9 cm high after 0, 2, 4 and 6 days. How fast does it grow on day 2 and on day 6? *(Answer: day 2, central: $\frac{7 - 3}{4} = 1$ cm per day. Day 6, backward: $\frac{9 - 7}{2} = 1$ cm per day.)*
4. **Gradient check.** A program claims that the gradient of $f(x, y) = 3x + y^2$ at $(1, 2)$ is $(3, 2)$. Check the second part with $h = 0.1$. *(Answer: $\frac{f(1, 2.1) - f(1, 1.9)}{0.2} = \frac{7.41 - 6.61}{0.2} = 4$, so the program is wrong. The right formula is $2y$.)*
5. **Trapezoids by hand.** Approximate $\int_1^3 x^2\,dx$ with $n = 4$. *(Answer: $0.5 \cdot (0.5 + 2.25 + 4 + 6.25 + 4.5) = 8.75$. The exact value is $\frac{26}{3} \approx 8.667$.)*
6. **A water tap.** Water flows with 0, 3, 5, 4 and 2 liters per minute, measured every 3 minutes. How much water is that? *(Answer: $3 \cdot (0 + 3 + 5 + 4 + 1) = 39$ liters.)*
7. **Judge a filter.** An ROC curve goes through $(0, 0)$, $(0.2, 0.5)$, $(0.5, 0.8)$ and $(1, 1)$. Find the AUC. Is the filter better than guessing? *(Answer: $0.05 + 0.195 + 0.45 = 0.695$. Yes, because guessing has 0.5.)*
8. **Simpson by hand.** Use the five heights from **Trapezoids by hand** and Simpson's rule. *(Answer: $\frac{0.5}{3}(1 + 9 + 8 + 25 + 9) = \frac{26}{3}$, which is exact.)*
9. **Count the strips.** With $n = 2$, Simpson's rule has an error of about 0.016. You double $n$ until the error is below 0.0001. Which $n$ do you need? *(Answer: about 0.001 for $n = 4$ and 0.00006 for $n = 8$, so $n = 8$.)*
10. **Average height.** The average of $f$ at 40 random points between 0 and 4 is 2.5. Estimate $\int_0^4 f(x)\,dx$. *(Answer: $4 \cdot 2.5 = 10$.)*
11. **How good is the estimate?** In 400 simulated games, 300 end with a win. Give the estimate, its standard error and the 95% confidence interval. *(Answer: 0.75, about 0.0217, and from about 0.708 to 0.792.)*
12. **Find the mistake.** A classmate uses Simpson's rule with 5 strips and the factors 1, 4, 2, 4, 2, 1. *(Answer: the number of strips must be even. With 5 strips, the pattern does not end with 4, 1.)*

## 5. Laboratory exercises (Python)

1. In the Lesson 15.1 cell **Three differences**, change `h` to 0.05. *(Answer: forward 12.3025 and central 12.0025. The errors are about one half and exactly one quarter of the old ones.)*
2. In the Lesson 15.1 cell **Speed from a table**, check your answers for **A growing plant**. *(Answer: with the heights 3, 4, 7, 9 and the times 0, 2, 4, 6 you get 0.5, 1, 1.25 and 1.)*
3. In the Lesson 15.1 cell **A gradient check**, use $f(x, y) = 3x + y^2$, the wrong gradient $(3, 2)$ and the point $(1, 2)$. *(Answer: the check gives 3 and 4.)*
4. In the Lesson 15.2 cell **The rule as a function**, check your answer for **Trapezoids by hand**. *(Answer: `trapezoid(lambda x: x**2, 1, 3, 4)` gives 8.75.)*
5. In the Lesson 15.2 cell **The area under an ROC curve**, change 1.5 to 3. *(Answer: both numbers are about 0.98.)*
6. In the Lesson 15.3 cell **Simpson’s rule as a function**, approximate $\int_0^{\pi} \sin x\,dx$ with 4 and with 8 strips. *(Answer: about 2.00456 and 2.00027. The exact value is 2.)*
7. In the Lesson 15.3 cell **Let SciPy choose the strips**, compute $\int_0^1 \sqrt{x}\,dx$. *(Answer: `quad(np.sqrt, 0, 1)` gives about 0.666667.)*
8. In the Lesson 15.4 cell **The toys in the cereal boxes**, make toy 5 rare, as the text below the cell describes. *(Answer: the mean rises from about 14.7 to about 23.5 boxes.)*
9. In the Lesson 15.4 cell **Five inputs at once**, change `inputs` to 10. What happens to the share? *(Answer: it falls to about 0.0025, so only about 500 of 200,000 points are inside. Compare the standard error with the share itself.)*
10. Complete all four **Your turn** exercises (Lessons 15.1 to 15.4) and take a screenshot of each ✓ message as proof of completion.
11. *(Optional)* Open `week15-derivatives-integrals-and-simulation.ipynb` in Jupyter and run every cell.
