# Week 11 OpenLearning pack

Copy-ready material for entering Week 11 into OpenLearning by hand. The same content runs on the course website in `weeks/week-11/`.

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
| Week 11 Overview | `index.html` | Text |
| 11.1 Random variables | `lesson-11-1.html` | Video (your recording), text with the graphs, quiz widget for the check |
| 11.2 Expected value and variance | `lesson-11-2.html` | Video, text with the graphs, quiz widget |
| 11.3 Bernoulli and Binomial | `lesson-11-3.html` | Video, text with the graphs, quiz widget |
| 11.4 The Normal and other distributions | `lesson-11-4.html` | Video, text with the graphs, quiz widget, link to the lesson page or the `.ipynb` |
| Week 11 Practice Quiz | `quiz.html` | Quiz widget |

Keep the lesson order on every page: **Discussion (video first, then the notes) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`. The mean is `\mu`, the standard deviation is `\sigma`, the variance is `\text{Var}(X)`, a combination is `\binom{n}{k}`, and an integral is `\int_{a}^{b} f(x)\,dx`.

Numeric answers: where an answer is a rounded decimal, set a small tolerance (for example 0.005) so that rounded answers and fractions are accepted.

Diagrams: on the website they are interactive. For OpenLearning, take a screenshot of each figure (or of the matching slide in `slides/`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week11-random-variables.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (12 items)

**Q1.** Which of these is a continuous random variable? *(Multiple choice)*
- A. the number of students in a room
- ✅ B. the time a program needs to run
- C. the number of errors in a text
- D. the result of a die

*Feedback:* A time is measured, and every value in an interval is possible. The others are counts or have separate values.

**Q2.** $X$ has the values 1, 2, 3 and 4 with $p(1) = 0.15$, $p(2) = 0.35$ and $p(4) = 0.1$. What is $p(3)$? *(Numeric)*
- ✅ **0.4**

*Feedback:* $1 - (0.15 + 0.35 + 0.1) = 0.4$.

**Q3.** You flip a fair coin 3 times, and $X$ is the number of heads. What is $P(X \ge 2)$? *(Numeric)*
- ✅ **0.5**

*Feedback:* $P(X = 2) + P(X = 3) = \frac{3}{8} + \frac{1}{8} = 0.5$.

**Q4.** $X$ is a continuous variable with $F(3) = 0.2$ and $F(7) = 0.9$. What is $P(3 \le X \le 7)$? *(Multiple choice)*
- ✅ A. 0.7
- B. 1.1
- C. 0.18
- D. You also need $P(X = 3)$.

*Feedback:* $F(7) - F(3) = 0.7$. A single value has the probability 0, so it does not matter if 3 is included.

**Q5.** $X$ is 1, 2 or 5 with the probabilities 0.5, 0.3 and 0.2. What is $E(X)$? *(Numeric)*
- ✅ **2.1**

*Feedback:* $1 \cdot 0.5 + 2 \cdot 0.3 + 5 \cdot 0.2 = 0.5 + 0.6 + 1 = 2.1$.

**Q6.** $X$ is 0 or 10, each with the probability 0.5. What is $\text{Var}(X)$? *(Numeric)*
- ✅ **25**

*Feedback:* The mean is 5, and both values have the distance 5. So the variance is $5^2 = 25$. Or: $E(X^2) - \mu^2 = 50 - 25 = 25$.

**Q7.** $\text{Var}(X) = 2$. What is $\text{Var}(3X + 1)$? *(Numeric)*
- ✅ **18**

*Feedback:* $3^2 \cdot 2 = 18$. Adding 1 changes nothing.

**Q8.** When is $E(X + Y) = E(X) + E(Y)$ true? *(Multiple choice)*
- A. only if $X$ and $Y$ are independent
- B. only if $X$ and $Y$ are discrete
- C. only if $X$ and $Y$ have the same mean
- ✅ D. always

*Feedback:* Expected values always add up. Independence is needed for adding the variances.

**Q9.** A game character hits a target with the probability 0.4 in each independent try. What is the probability of exactly 2 hits in 5 tries? *(Numeric)*
- ✅ **0.3456**

*Feedback:* $\binom{5}{2} \cdot 0.4^2 \cdot 0.6^3 = 10 \cdot 0.16 \cdot 0.216 = 0.3456$.

**Q10.** $X$ is Binomial with $n = 200$ and $p = 0.05$. What is the **variance** of $X$? *(Numeric)*
- ✅ **9.5**

*Feedback:* $np(1 - p) = 200 \cdot 0.05 \cdot 0.95 = 9.5$. The mean is 10.

**Q11.** Test scores are Normal with $\mu = 100$ and $\sigma = 15$. About what share is between 70 and 130? Give a number between 0 and 1. *(Numeric)*
- ✅ **0.954**

*Feedback:* 70 and 130 are $\mu \pm 2\sigma$, so about 0.95.

**Q12.** A website gets 4 orders per hour on average, independently of each other. Which distribution fits the **number** of orders in the next hour? *(Multiple choice)*
- A. Exponential
- ✅ B. Poisson
- C. Uniform
- D. Bernoulli

*Feedback:* It is a count of events in a fixed time. The time until the next order would be Exponential.

---

## 3. Lesson checks

### Lesson 11.1 check

1. Is the random variable discrete or continuous? *(Matching)*

| Item | ✅ Answer |
|---|---|
| number of messages you get today | discrete |
| time until the next message | continuous |
| number of sixes in 10 rolls | discrete |
| exact weight of a package | continuous |

2. $X$ has the values 0, 1, 2 and 3 with $p(0) = 0.1$, $p(1) = 0.4$ and $p(2) = 0.3$. What is $p(3)$? *(Numeric)* ✅ **0.2**
3. You flip a coin twice, and $X$ is the number of heads. What is $P(X = 1)$? *(Numeric)* ✅ **0.5**
4. $X$ has whole-number values, $F(2) = 0.25$ and $F(4) = 0.7$. What is the probability that $X$ is 3 or 4? *(Numeric)* ✅ **0.45**
5. A random variable has a flat density from 0 to 20. How high is the density? *(Numeric)* ✅ **0.05**
6. $f(x) = \frac{x}{2}$ for $0 \le x \le 2$ is a density. What is $P(X \le 1)$? *(Numeric)* ✅ **0.25**
7. $X$ is a continuous random variable with $f(5) = 0.3$. What is $P(X = 5)$? *(MC)* A. 0.3 · B. 0.5 · ✅ C. 0 · D. You cannot know it.

### Lesson 11.2 check

1. $X$ is 0, 1 or 2 with the probabilities 0.5, 0.3 and 0.2. What is $E(X)$? *(Numeric)* ✅ **0.7**
2. What is the variance of the same $X$? *(Numeric)* ✅ **0.61**
3. A ticket costs 20. It wins 500 with the probability 0.01 and 50 with the probability 0.1. What is your expected gain per ticket? Use a minus sign for a loss. *(Numeric)* ✅ **-10**
4. $E(X) = 4$. What is $E(3X + 2)$? *(Numeric)* ✅ **14**
5. $\text{Var}(X) = 5$. What is $\text{Var}(2X - 7)$? *(Numeric)* ✅ **20**
6. $X$ is a waiting time in minutes. Which number is also in minutes? *(MC)* A. $\text{Var}(X)$ · ✅ B. $\sigma$ · C. $E(X^2)$ · D. None of them
7. $X$ and $Y$ are independent. Their standard deviations are 3 and 4. What is the standard deviation of $X + Y$? *(Numeric)* ✅ **5**

### Lesson 11.3 check

1. $X$ is a Bernoulli variable with $p = 0.3$. What is its variance? *(Numeric)* ✅ **0.21**
2. You flip a fair coin 4 times. What is the probability of exactly 2 heads? *(Numeric)* ✅ **0.375**
3. $n = 3$ tries, each a success with $p = 0.2$. What is the probability of **at least one** success? *(Numeric)* ✅ **0.488**
4. Which of these is **not** a Binomial random variable? *(MC)* A. the number of sixes in 10 rolls of a die · B. the number of heads in 20 flips · ✅ C. the number of rolls until the first six · D. the number of right answers when you guess 8 questions with 4 options each
5. $X$ has whole-number values, and $F(k) = P(X \le k)$. Match each question with its formula. *(Matching)*

| Item | ✅ Answer |
|---|---|
| at most 3 successes | F(3) |
| at least 3 successes | 1 − F(2) |
| exactly 3 successes | F(3) − F(2) |

6. 10% of all messages are spam, independently. You get 50 messages. How many spam messages do you expect? *(Numeric)* ✅ **5**
7. $X$ is Binomial with $n = 100$ and $p = 0.2$. What is the standard deviation of $X$? *(Numeric)* ✅ **4**

### Lesson 11.4 check

1. A value of 58 comes from a Normal distribution with $\mu = 50$ and $\sigma = 4$. What is its z-score? *(Numeric)* ✅ **2**
2. Same distribution, $\mu = 50$ and $\sigma = 4$. About what share of the values is between 46 and 54? Give a number between 0 and 1. *(Numeric)* ✅ **0.683**
3. And about what share is **above** 58? *(Numeric)* ✅ **0.0228**
4. You make $\sigma$ of a Normal distribution larger. What happens to the curve? *(MC)* A. It moves to the right. · B. It gets wider and higher. · ✅ C. It gets wider and lower. · D. It gets narrower and higher.
5. $X$ is Uniform from 0 to 30. What is $P(X > 24)$? *(Numeric)* ✅ **0.2**
6. Match each quantity with the distribution that fits best. *(Matching)*

| Item | ✅ Answer |
|---|---|
| Is this email spam? | Bernoulli |
| number of right answers in 20 questions | Binomial |
| number of requests in one minute | Poisson |
| time until the next request | Exponential |
| small error of a good sensor | Normal |

7. A help desk gets 2 calls per hour on average (Poisson). What is the probability of no call in one hour? *(Numeric)* ✅ **0.1353**

---

## 4. Seatwork prompts

1. **Discrete or continuous?** (a) the number of files in a folder, (b) the time to download a file, (c) the exact temperature of a room, (d) the number of tries until a login works. *(Answers: (a) and (d) discrete; (b) and (c) continuous.)*
2. **Two dice.** Let $X$ be the difference between the larger and the smaller number. Make the table of $p(x)$ and check that it adds up to 1. *(Answer: for $x = 0, 1, 2, 3, 4, 5$: $\frac{6}{36}, \frac{10}{36}, \frac{8}{36}, \frac{6}{36}, \frac{4}{36}, \frac{2}{36}$.)*
3. **Running sum.** $X$ has the values 0, 1, 2, 3 with the probabilities 0.4, 0.3, 0.2, 0.1. Find $F(1)$, $P(X > 1)$ and $P(1 \le X \le 2)$. *(Answers: 0.7; 0.3; 0.5.)*
4. **A density.** Show that $f(x) = 3x^2$ from 0 to 1 is a density. Find $P(X \le 0.5)$ and $E(X)$. *(Answers: the area is $1^3 - 0^3 = 1$; $0.5^3 = 0.125$; $\int_{0}^{1} 3x^3\,dx = \frac{3}{4}$.)*
5. **Mean and spread.** For the $X$ of **Running sum**, find $E(X)$, $\text{Var}(X)$ and $\sigma$. *(Answers: 1; $E(X^2) = 2$, so $2 - 1 = 1$; 1.)*
6. **Fair price.** A game pays 20 pesos if you roll a 6 with one die, 5 pesos if you roll a 5, and nothing otherwise. What entry price makes the expected gain 0? *(Answer: $\frac{20 + 5}{6} = \frac{25}{6} \approx 4.17$ pesos.)*
7. **Rules.** $E(X) = 10$ and $\text{Var}(X) = 4$. Find the mean and the standard deviation of $Y = 5X - 3$. *(Answers: 47; $5 \cdot 2 = 10$.)*
8. **Binomial.** A sensor detects a person with the probability 0.9. Six people walk by, independently. Find the probability that (a) all six are detected, (b) exactly five are detected, (c) at least five are detected. *(Answers: $0.9^6 \approx 0.531$; $6 \cdot 0.9^5 \cdot 0.1 \approx 0.354$; about 0.886.)*
9. **How many errors?** A model labels 400 photos, and each label is wrong with the probability 0.1, independently. Find the mean and the standard deviation of the number of wrong labels. *(Answers: 40; $\sqrt{36} = 6$.)*
10. **z-scores.** Battery life is Normal with $\mu = 12$ hours and $\sigma = 1.5$ hours. Find the z-score of 15 hours, and the share of batteries that last less than 9 hours. *(Answers: 2; $\Phi(-2) \approx 0.023$, or about 2.5% with the 68-95-99.7 rule.)*
11. **Which distribution?** (a) the number of visitors of a page in one minute, (b) the time until the next visitor, (c) whether a visitor clicks a button, (d) how many of 50 visitors click it. *(Answers: Poisson; Exponential; Bernoulli; Binomial.)*
12. **Find the mistake.** A classmate writes: "One die has $\sigma \approx 1.71$, so the sum of two dice has $\sigma \approx 3.42$." *(Answer: for independent variables, the variances add up, not the standard deviations. So $\sigma = \sqrt{\frac{35}{6}} \approx 2.42$.)*

## 5. Laboratory exercises (Python)

1. In the Lesson 11.1 cell **Sort the outcomes by their number**, change the code to check your table for **Two dice**. *(Answer: use `S = list(product(range(1, 7), repeat=2))` and `X = [max(s) - min(s) for s in S]`. In the first loop, print `s` instead of `"".join(s)`.)*
2. In the Lesson 11.1 cell **The area under a density**, use the density $3x^2$. *(Answer: `f = lambda x: 3 * x**2`; the total area is 1 and $P(X \le 0.5) = 0.125$.)*
3. In the Lesson 11.1 cell **Pick the next word**, add a fourth word and new probabilities. Check that the shares in the simulation fit. *(Answer: the probabilities must still add up to 1.)*
4. In the Lesson 11.2 cell **The mean and the variance of a die**, use a loaded die that shows 6 with the probability 0.5 and every other number with 0.1. *(Answer: mean 4.5, variance 3.25.)*
5. In the Lesson 11.2 cell **Compare with a simulation**, enter the game of **Fair price** with an entry price of 4 pesos. *(Answer: use `prize = np.array([20, 5, 0])` and `p = np.array([1/6, 1/6, 4/6])`, and write `- 4` instead of `- 2` in both places; the expected gain is about 0.17.)*
6. In the Lesson 11.3 cell **The formula as a function**, check your answers for **Binomial**. *(Answer: use `n, p = 6, 0.9`.)*
7. In the Lesson 11.3 cell **Majority vote**, find the smallest odd number of independent models with $p = 0.7$ whose majority is right more than 90% of the time. *(Answer: 9 models, about 0.901.)*
8. In the Lesson 11.4 cell **Areas under the bell**, check your answers for **z-scores**. *(Answer: use `NormalDist(mu=12, sigma=1.5)` and `X.cdf(9)`.)*
9. In the Lesson 11.4 cell **A simple alarm**, change the rule to 2 standard deviations. How many false alarms do you now expect in 1,000 readings of a healthy server? *(Answer: about 45 or 46, because $1000 \cdot 0.0455 = 45.5$.)*
10. Complete all four **Your turn** exercises (Lessons 11.1 to 11.4) and take a screenshot of each ✓ message as proof of completion.
11. *(Optional)* Open `week11-random-variables.ipynb` in Jupyter and run every cell.
