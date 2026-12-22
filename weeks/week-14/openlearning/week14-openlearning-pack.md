# Week 14 OpenLearning pack

Copy-ready material for entering Week 14 into OpenLearning by hand. The same content runs on the course website in `weeks/week-14/`.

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
| Week 14 Overview | `index.html` | Text |
| 14.1 Floating-point numbers | `lesson-14-1.html` | Video (your recording), text with the graphs, quiz widget for the check |
| 14.2 Round-off and truncation errors | `lesson-14-2.html` | Video, text with the graphs, quiz widget |
| 14.3 The bisection method | `lesson-14-3.html` | Video, text with the graphs, quiz widget |
| 14.4 The Newton–Raphson method | `lesson-14-4.html` | Video, text with the graphs, quiz widget, link to the lesson page or the `.ipynb` |
| Week 14 Practice Quiz | `quiz.html` | Quiz widget |

Keep the lesson order on every page: **Discussion (video first, then the notes) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`. A binary number is `0.101_2`, the absolute value is `\lvert a - x \rvert`, and the next guess is `x_{n+1}`.

Numeric answers: where an answer is a rounded decimal, set a small tolerance (for example 0.001) so that rounded answers and fractions are accepted. For the answer 0.00000001 in Lesson 14.4, use a tolerance of 0.000000001.

Diagrams: on the website they are interactive. For OpenLearning, take a screenshot of each figure (or of the matching slide in `slides/`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week14-errors-and-root-finding.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (12 items)

**Q1.** Write $0.101_2$ as a decimal number. *(Numeric)*
- ✅ **0.625**

*Feedback:* $\frac{1}{2} + \frac{0}{4} + \frac{1}{8} = 0.625$.

**Q2.** Why is `0.1 + 0.2` not exactly 0.3 in Python? *(Multiple choice)*
- A. Python has a bug.
- ✅ B. The numbers 0.1 and 0.2 have no binary expansion that ends, so they are rounded.
- C. Python uses only 3 decimals.
- D. Addition is a truncated method.

*Feedback:* The denominators 10 and 5 are not powers of 2. So both numbers are stored with a tiny rounding error, and you see it in the sum.

**Q3.** Between 4 and 8, the gap between two float64 numbers is $2^k$. What is $k$? *(Numeric)*
- ✅ **-50**

*Feedback:* $4 = 2^2$, so the gap is $2^{2-52} = 2^{-50}$.

**Q4.** The true value is 200, and your approximation is 199. What is the relative error, as a decimal number? *(Numeric)*
- ✅ **0.005**

*Feedback:* $\frac{\lvert 199 - 200 \rvert}{200} = 0.005$, so 0.5%.

**Q5.** You approximate $e$ with the first 8 terms of its sum. Which error would be there even on a perfect computer? *(Multiple choice)*
- A. the round-off error
- ✅ B. the truncation error
- C. no error
- D. an overflow

*Feedback:* The truncation error comes from the method, because you stop an infinite sum. A perfect computer would only remove the round-off error.

**Q6.** Why is $\frac{1}{\sqrt{x+1} + \sqrt{x}}$ better on a computer than $\sqrt{x+1} - \sqrt{x}$ when $x$ is large? *(Multiple choice)*
- A. It has a different value.
- B. It needs no square root.
- ✅ C. It does not subtract two almost equal numbers.
- D. It has no truncation error.

*Feedback:* Both formulas are equal on paper. But in the difference, the equal digits cancel, and only rounded digits are left.

**Q7.** Use bisection for $f(x) = x^3 - 3$ between 1 and 2. The first midpoint is 1.5, with $f(1.5) = 0.375$. What is the second midpoint? *(Numeric)*
- ✅ **1.25**

*Feedback:* $f(1) = -2$ is negative and $f(1.5)$ is positive. So keep the interval from 1 to 1.5, with the midpoint 1.25.

**Q8.** An interval has the length 4. How many bisection steps do you need until it is shorter than 0.01? *(Numeric)*
- ✅ **9**

*Feedback:* You need $2^n > \frac{4}{0.01} = 400$. $2^8 = 256$ is too small, and $2^9 = 512$ is enough.

**Q9.** A continuous function has $f(1) = 3$ and $f(4) = 5$. What do you know? *(Multiple choice)*
- A. There is no root between 1 and 4.
- B. There is exactly one root between 1 and 4.
- ✅ C. There may be roots, but you cannot start bisection with this interval.
- D. The root is at 2.5.

*Feedback:* Without a change of sign, the theorem says nothing. The curve could go down below the axis and come back, or it could stay above.

**Q10.** $f(x) = x^2 - 10$ and $x_0 = 3$. What is $x_1$ in the Newton–Raphson method? Use at least 3 decimals. *(Numeric)*
- ✅ **3.1667**

*Feedback:* $3 - \frac{9 - 10}{6} = 3 + \frac{1}{6} \approx 3.1667$. The true value is about 3.1623.

**Q11.** At your guess $x_n$, the slope $f^{\prime}(x_n)$ is almost 0. What will probably happen? *(Multiple choice)*
- ✅ A. The next guess is very far away.
- B. The next guess is almost the same.
- C. You have found the root.
- D. The method changes to bisection.

*Feedback:* You divide by a number close to 0, so the step is very large. An almost flat tangent line meets the x-axis far away.

**Q12.** You can compute $f$, but you do not know its derivative. $f$ is continuous and changes its sign between 0 and 1. You need a result that you can trust. What do you use? *(Multiple choice)*
- A. Newton–Raphson from 0
- ✅ B. bisection
- C. a random guess
- D. the quadratic formula

*Feedback:* Bisection needs only the values of $f$ and a change of sign, and then it cannot fail.

---

## 3. Lesson checks

### Lesson 14.1 check

1. Write $0.11_2$ as a decimal number. *(Numeric)* ✅ **0.75**
2. Which number is stored **exactly** in float64? *(MC)* A. 0.1 · B. 0.3 · ✅ C. 0.375 · D. one third
3. Double 0.375 again and again to find its binary digits. How many digits after the point does it need? *(Numeric)* ✅ **3**
4. Between 8 and 16, the gap between two float64 numbers is $2^k$. What is $k$? *(Numeric)* ✅ **-49**
5. What does Python answer? *(Matching)*

| Item | ✅ Answer |
|---|---|
| 1e200 * 1e200 | inf |
| 1e-200 * 1e-200 | 0.0 |
| inf - inf | nan |

6. You want to know if a computed float `x` is 0.3. What is the best test? *(MC)* A. `x == 0.3` · ✅ B. `math.isclose(x, 0.3)` · C. `x - 0.3 == 0` · D. `str(x) == "0.3"`
7. A model has 3 billion weights. How many GB does it need in float16? (1 GB is 1 billion bytes.) *(Numeric)* ✅ **6**

### Lesson 14.2 check

1. A parcel weighs 50 kg. Your scale shows 48.5 kg. What is the absolute error in kg? *(Numeric)* ✅ **1.5**
2. What is the relative error of this scale, as a decimal number? *(Numeric)* ✅ **0.03**
3. Round-off or truncation? *(Matching)*

| Item | ✅ Answer |
|---|---|
| 0.1 is stored as a float. | round-off error |
| You stop an infinite sum after 10 terms. | truncation error |
| 1e16 + 1 gives 1e16. | round-off error |
| You take the slope of a short secant line for the slope of the tangent line. | truncation error |

4. Approximate $e$ with the terms up to $\frac{1}{3!}$. What do you get? Use at least 3 decimals. *(Numeric)* ✅ **2.6667**
5. All numbers are rounded to 6 significant digits. Which subtraction loses the most digits? *(MC)* A. 5.00000 − 1.00000 · ✅ B. 123.456 − 123.455 · C. 1000.00 − 1.00000 · D. 0.500000 − 0.250000
6. A clock is wrong by 0.0001 seconds at every tick, always in the same direction. How large is the error after 36,000 ticks, in seconds? *(Numeric)* ✅ **3.6**
7. A program multiplies 1,000 probabilities and gets exactly 0, although none of them is 0. What should it do? *(MC)* A. Use fewer decimals. · B. Round each probability first. · ✅ C. Add the logarithms of the probabilities. · D. Nothing, because 0 is the right answer.

### Lesson 14.3 check

1. You look for a root of $f(x) = x^2 - 5$ between 2 and 3. What is the first midpoint? *(Numeric)* ✅ **2.5**
2. Here $f(2) = -1$ and $f(2.5) = 1.25$. Which interval do you keep? *(MC)* ✅ A. from 2 to 2.5 · B. from 2.5 to 3 · C. both · D. none
3. In the next step $m = 2.25$ and $f(2.25) = 0.0625$. What is the midpoint after that? *(Numeric)* ✅ **2.125**
4. An interval has the length 8. How long is it after 5 bisection steps? *(Numeric)* ✅ **0.25**
5. An interval has the length 1. How many steps do you need until it is shorter than 0.01? *(Numeric)* ✅ **7**
6. Which interval is a good start for $f(x) = x^3 - 10$? *(MC)* A. from 0 to 1 · B. from 1 to 2 · ✅ C. from 2 to 3 · D. from 3 to 4
7. $f(x) = \frac{1}{x}$ is negative at $-1$ and positive at $1$. Why does bisection not find a root? *(MC)* A. The interval is too long. · B. You need more steps. · ✅ C. $f$ is not continuous at 0, and it has no root. · D. The signs are equal.

### Lesson 14.4 check

1. $f(x) = x^2 - 5$ and $f^{\prime}(x) = 2x$. Start at $x_0 = 2$. What is $x_1$? *(Numeric)* ✅ **2.25**
2. Now make the next step from $x_1 = 2.25$. What is $x_2$? Use at least 3 decimals. *(Numeric)* ✅ **2.2361**
3. What is $x_{n+1}$ in the picture? *(MC)* A. the midpoint of an interval · ✅ B. the point where the tangent line at $x_n$ crosses the x-axis · C. the slope of the curve at $x_n$ · D. the lowest point of the curve
4. What happens if $f^{\prime}(x_n) = 0$ and $f(x_n) \ne 0$? *(MC)* A. You have found the root. · B. The method becomes faster. · C. The next guess is the same as before. · ✅ D. The tangent line never crosses the x-axis, so there is no next guess.
5. $f(x) = x^3 - 2x + 2$ and $f^{\prime}(x) = 3x^2 - 2$. Start at $x_0 = 0$. What is $x_1$? *(Numeric)* ✅ **1**
6. Near a root, the new error is about the square of the old error. The error is now 0.01. About how large is it after **two** more steps? *(Numeric)* ✅ **1e-08**
7. Bisection or Newton–Raphson? *(Matching)*

| Item | ✅ Answer |
|---|---|
| It needs the derivative. | Newton–Raphson |
| You know the number of steps before you start. | bisection |
| It cannot fail if there is a change of sign and no jump. | bisection |
| The number of correct digits doubles near the root. | Newton–Raphson |


---

## 4. Seatwork prompts

1. **Binary to decimal.** Write $0.0111_2$ as a decimal number. *(Answer: $\frac{1}{4} + \frac{1}{8} + \frac{1}{16} = 0.4375$.)*
2. **Decimal to binary.** Find the binary digits of 0.6875 by doubling. *(Answer: 1, 0, 1, 1, so $0.1011_2$.)*
3. **A number that never ends.** Find the first eight binary digits of 0.2. Where do they start to repeat? *(Answer: 0, 0, 1, 1, 0, 0, 1, 1. The group 0011 repeats from the start.)*
4. **Exact or rounded?** Decide without a computer: 0.75, 0.7, 2.5, $\frac{5}{64}$, $\frac{1}{6}$. *(Answer: 0.75, 2.5 and $\frac{5}{64}$ are exact, because the denominators 4, 2 and 64 are powers of 2. The others are rounded.)*
5. **A gap.** How far is it from 5,000 to the next float64 number? *(Answer: $4096 = 2^{12} \le 5000 < 2^{13}$, so the gap is $2^{-40} \approx 9.1 \times 10^{-13}$.)*
6. **Two errors.** A phone shows 9.6 km for a run of 10 km. Find the absolute and the relative error. *(Answer: 0.4 km and 0.04, so 4%.)*
7. **Name the source.** Round-off or truncation? (a) A calculator shows 0.66666667 for $\frac{2}{3}$. (b) You add only the first 5 terms of an infinite sum. (c) `1e16 + 1` gives `1e16`. *(Answers: round-off, truncation, round-off.)*
8. **Save the digits.** Compute $\sqrt{10001} - \sqrt{10000}$ with 6 significant digits, once directly and once with $\frac{1}{\sqrt{x+1} + \sqrt{x}}$. *(Answer: directly $100.005 - 100.000 = 0.005$; with the other formula $\frac{1}{200.005} \approx 0.00499988$. The second one has more correct digits.)*
9. **Bisection by hand.** Do three steps for $f(x) = x^2 - 3$ between 1 and 2. *(Answer: $m = 1.5$, $f = -0.75$, keep 1.5 to 2; $m = 1.75$, $f = 0.0625$, keep 1.5 to 1.75; $m = 1.625$, $f \approx -0.359$, keep 1.625 to 1.75.)*
10. **Count the steps.** An interval has the length 2. How many steps do you need for a length below 0.001? *(Answer: $2^n > 2000$, so $n = 11$.)*
11. **Newton–Raphson by hand.** Do two steps for $f(x) = x^2 - 3$ from $x_0 = 2$. *(Answer: $x_1 = 2 - \frac{1}{4} = 1.75$ and $x_2 = 1.75 - \frac{0.0625}{3.5} \approx 1.732143$. The true value is about 1.732051.)*
12. **Find the mistake.** A classmate uses bisection for $f(x) = \frac{1}{x - 1}$ between 0 and 3 and gets the "root" 1. *(Answer: the function is not continuous at 1. It jumps there and has no root, so the theorem cannot be used.)*

## 5. Laboratory exercises (Python)

1. In the Lesson 14.1 cell **Binary digits by doubling**, check your answers for **Decimal to binary** and **A number that never ends**. *(Answer: use `Fraction(11, 16)` and `Fraction(1, 5)`.)*
2. In the Lesson 14.1 cell **The gaps**, check your answer for **A gap**. *(Answer: `np.spacing(5000.0)` gives about 9.09e-13.)*
3. In the Lesson 14.2 cell **A million small errors**, add 0.125 in the place of 0.1, and compare with `n / 8`. How large is the error now? *(Answer: exactly 0, because $0.125 = \frac{1}{8}$ is stored exactly.)*
4. In the Lesson 14.2 cell **Lost digits**, find the smallest power of 10 for which the difference is 0. *(Answer: $10^{16}$. For $10^{15}$ the difference is still about $1.86 \times 10^{-8}$, but the right value is about $1.58 \times 10^{-8}$.)*
5. In the Lesson 14.3 cell **A function for every equation**, solve $x^3 = 10$ and $\ln x = 1$. *(Answer: `bisect(lambda x: x**3 - 10, 2, 3)` gives about 2.154435. For the second one, import `log` and use `bisect(lambda x: log(x) - 1, 2, 3)`; it gives $e \approx 2.718282$.)*
6. In the Lesson 14.3 cell **The limit of the alarm**, find the limit for 0.1% false alarms. *(Answer: replace 0.01 by 0.001; the limit is about 2.4635.)*
7. In the Lesson 14.4 cell **The square root of 2**, compute $\sqrt{3}$ from the start 2 and compare with your answer for **Newton–Raphson by hand**. *(Answer: use `x**2 - 3`, `sqrt(3)` and `x = 2.0`.)*
8. In the Lesson 14.4 cell **Bad starts**, try the starts 1.0, −1.0 and 0.5. What happens? *(Answer: 1.0 goes around in a circle with 0. From −1.0 the method jumps to −4 and then finds the root −1.769. From 0.5 it jumps to both sides for a while, and then it finds the same root.)*
9. Complete all four **Your turn** exercises (Lessons 14.1 to 14.4) and take a screenshot of each ✓ message as proof of completion.
10. *(Optional)* Open `week14-errors-and-root-finding.ipynb` in Jupyter and run every cell.
