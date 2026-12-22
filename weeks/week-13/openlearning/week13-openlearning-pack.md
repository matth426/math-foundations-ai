# Week 13 OpenLearning pack

Copy-ready material for entering Week 13 into OpenLearning by hand. The same content runs on the course website in `weeks/week-13/`.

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
| Week 13 Overview | `index.html` | Text |
| 13.1 Confidence intervals | `lesson-13-1.html` | Video (your recording), text with the graphs, quiz widget for the check |
| 13.2 Intervals for real data | `lesson-13-2.html` | Video, text with the graphs, quiz widget |
| 13.3 Hypothesis tests and p-values | `lesson-13-3.html` | Video, text with the graphs, quiz widget |
| 13.4 Errors and power | `lesson-13-4.html` | Video, text with the graphs, quiz widget, link to the lesson page or the `.ipynb` |
| Week 13 Practice Quiz | `quiz.html` | Quiz widget |

Keep the lesson order on every page: **Discussion (video first, then the notes) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`. The critical value is `z^{*}`, the hypotheses are `H_0` and `H_1`, "plus or minus" is `\pm`, and "not equal" is `\ne`.

Numeric answers: where an answer is a rounded decimal, set a small tolerance (for example 0.003) so that rounded answers and fractions are accepted.

Diagrams: on the website they are interactive. For OpenLearning, take a screenshot of each figure (or of the matching slide in `slides/`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week13-intervals-and-tests.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (12 items)

**Q1.** $\bar{x} = 80$, $\sigma = 12$ and $n = 144$. What is the **upper** end of the 95% confidence interval for $\mu$? Use $z^{*} = 1.96$. *(Numeric)*
- ✅ **81.96**

*Feedback:* $\text{SE} = \frac{12}{12} = 1$, so $E = 1.96$ and the interval goes from 78.04 to 81.96.

**Q2.** What does “95% confidence” mean? *(Multiple choice)*
- A. 95% of the values in the population lie in the interval.
- B. The interval contains 95% of the sample.
- ✅ C. About 95% of the intervals that are made in this way contain the true parameter.
- D. The sample mean is right with a probability of 95%.

*Feedback:* The confidence level belongs to the method. In the long run, about 95% of all such intervals contain the parameter.

**Q3.** $\sigma = 25$, and you want a 95% interval with a margin of error of 5. How many values do you need? *(Numeric)*
- ✅ **97**

*Feedback:* $\left(\frac{1.96 \cdot 25}{5}\right)^2 = 9.8^2 = 96.04$. Round up to 97.

**Q4.** A model answers 320 of 400 random questions right. What is the margin of error of the 95% interval for its accuracy? *(Numeric)*
- ✅ **0.0392**

*Feedback:* $\hat{p} = 0.8$ and $\text{SE} = \sqrt{\frac{0.8 \cdot 0.2}{400}} = 0.02$. So $E = 1.96 \cdot 0.02 = 0.0392$.

**Q5.** You have 6 values from a Normal population, and $\sigma$ is unknown. Why do you use $t^{*}$ and not 1.96? *(Multiple choice)*
- A. because $\bar{x}$ is biased for small samples
- ✅ B. because $s$ is only a rough estimate of $\sigma$, so the interval must be wider
- C. because the interval should be narrower
- D. because 6 values are never Normal

*Feedback:* With few values, $s$ is often too small. The larger number $t^{*}$ makes up for this.

**Q6.** The 95% interval for the difference between two models goes from 0.01 to 0.05. What fits? *(Multiple choice)*
- ✅ A. 0 is outside, so there is evidence for a real difference.
- B. 0 is outside, so the models are equal.
- C. The difference is exactly 0.03.
- D. The data show no difference.

*Feedback:* 0 is not in the interval, so “no difference” does not fit the data. The true difference is probably somewhere between 1 and 5 points.

**Q7.** $H_0\text{: } \mu = 100$, $\sigma = 15$, $n = 25$ and $\bar{x} = 106$. What is $z$? *(Numeric)*
- ✅ **2**

*Feedback:* $\text{SE} = \frac{15}{5} = 3$, so $z = \frac{106 - 100}{3} = 2$.

**Q8.** What is the two-sided p-value for $z = -2$? Use $\Phi(2) = 0.9772$. *(Numeric)*
- ✅ **0.0456**

*Feedback:* $2 \cdot (1 - 0.9772) = 0.0456$. The sign does not matter in a two-sided test.

**Q9.** A test gives a p-value of 0.40. What is the right conclusion? *(Multiple choice)*
- A. $H_0$ is proved.
- B. $H_0$ is true with a probability of 40%.
- ✅ C. The data do not give enough evidence against $H_0$.
- D. $H_1$ is proved.

*Feedback:* A large p-value means that the data fit $H_0$. They may fit other values as well, so nothing is proved.

**Q10.** A spam filter tests $H_0$: “this is a good mail”. What is a type I error? *(Multiple choice)*
- A. A spam mail lands in the inbox.
- ✅ B. A good mail lands in the spam folder.
- C. A good mail lands in the inbox.
- D. A spam mail lands in the spam folder.

*Feedback:* Type I error: $H_0$ is true, but it is rejected. The mail is good, and the filter treats it as spam.

**Q11.** $H_0\text{: } \mu = 5$ and $\text{SE} = 0.5$. You reject if $\bar{x} > 6$. The true mean is 6.5. What is the power? Use $\Phi(1) = 0.8413$. *(Numeric)*
- ✅ **0.8413**

*Feedback:* $z = \frac{6 - 6.5}{0.5} = -1$, so $\beta = \Phi(-1) = 0.1587$ and the power is $1 - 0.1587 = 0.8413$.

**Q12.** A team tests 100 ideas with $\alpha = 0.05$ and finds 5 significant results. What should you think? *(Multiple choice)*
- A. Exactly 5 ideas work.
- ✅ B. All 5 can be false alarms, because about 5 are expected by chance alone.
- C. 95 ideas are proved useless.
- D. The team should use a larger $\alpha$.

*Feedback:* If no idea works, you expect $100 \cdot 0.05 = 5$ false alarms. So these results need a new test, or a stricter limit.

---

## 3. Lesson checks

### Lesson 13.1 check

1. $\sigma = 20$ and $n = 400$. What is the margin of error of the 95% interval? Use $z^{*} = 1.96$. *(Numeric)* ✅ **1.96**
2. A sample has $\bar{x} = 50$, and the margin of error is 3.2. What is the lower end of the interval? *(Numeric)* ✅ **46.8**
3. A 95% interval goes from 12 to 18. What was the sample mean? *(Numeric)* ✅ **15**
4. A 95% confidence interval for the mean height of all students goes from 164 cm to 168 cm. Which statement is right? *(MC)* A. 95% of the students are between 164 cm and 168 cm tall. · ✅ B. The method gives an interval that contains the true mean in about 95% of all samples. · C. 95% of all sample means are between 164 cm and 168 cm. · D. The true mean changes, and it is in the interval 95% of the time.
5. What happens to the width of the interval? *(Matching)*

| Item | ✅ Answer |
|---|---|
| The level goes from 95% to 99%. | gets wider |
| You take a larger sample. | gets narrower |
| The population has a larger spread. | gets wider |
| The sample mean is higher. | stays the same |

6. $\sigma = 10$, and you want a 95% interval with a margin of error of 1. How many values do you need? *(Numeric)* ✅ **385**
7. 200 people each take their own random sample and compute a 95% interval. About how many of the intervals do **not** contain $\mu$? *(Numeric)* ✅ **10**

### Lesson 13.2 check

1. 100 random files have a mean size of 8 MB with $s = 2$ MB. What is the margin of error of the 95% interval, in MB? *(Numeric)* ✅ **0.392**
2. You have 10 values from a Normal population, and you do not know $\sigma$. Which number do you use for a 95% interval? *(MC)* A. 1.645 · B. 1.96 · ✅ C. 2.262 · D. 10
3. In a sample of 100 users, 50 use the dark mode. What is the **upper** end of the 95% interval for $p$? *(Numeric)* ✅ **0.598**
4. A survey asks 1,600 random people. By the quick check $\frac{1}{\sqrt{n}}$, what is the largest possible margin of error for a proportion? *(Numeric)* ✅ **0.025**
5. For which result is the formula for a proportion allowed? *(MC)* A. 30 of 30 right · B. 45 of 50 right · ✅ C. 380 of 400 right · D. 3 of 200 right
6. The 95% interval for the difference “B minus A” goes from $-0.01$ to $0.05$. What do you conclude? *(MC)* A. B is better than A. · B. A is better than B. · C. A and B are exactly equal. · ✅ D. The data do not show clearly which one is better.
7. Which interval fits the situation? *(Matching)*

| Item | ✅ Answer |
|---|---|
| 8 measured weights from a Normal population | x̄ ± t* · s/√n |
| the mean waiting time of 200 calls | x̄ ± z* · s/√n |
| 212 of 500 people say yes | p̂ ± z* · √(p̂(1 − p̂)/n) |


### Lesson 13.3 check

1. A machine should fill bags with 500 g on average. You want to find out if it does something else. What is $H_0$? *(MC)* ✅ A. $\mu = 500$ · B. $\mu \ne 500$ · C. $\bar{x} = 500$ · D. $\mu > 500$
2. $H_0\text{: } \mu = 50$, $\sigma = 12$, $n = 36$ and $\bar{x} = 53$. What is $z$? *(Numeric)* ✅ **1.5**
3. What is the two-sided p-value for $z = 1.5$? Use $\Phi(1.5) = 0.9332$. *(Numeric)* ✅ **0.1336**
4. The p-value is 0.03, and you chose $\alpha = 0.05$ before the test. What do you do? *(MC)* ✅ A. reject $H_0$ · B. do not reject $H_0$ · C. accept $H_0$ · D. choose a new $\alpha$
5. A test gives a p-value of 0.02. What does this mean? *(MC)* A. The probability that $H_0$ is true is 2%. · ✅ B. If $H_0$ is true, a result at least this extreme has a probability of 2%. · C. The effect is large. · D. The probability that $H_1$ is true is 98%.
6. A coin shows 60 heads in 100 flips. Test $H_0\text{: } p = 0.5$. What is $z$? *(Numeric)* ✅ **2**
7. The 95% confidence interval for $\mu$ goes from 4.1 to 5.3. What does the two-sided test with $\alpha = 0.05$ say? *(Matching)*

| Item | ✅ Answer |
|---|---|
| $H_0\text{: } \mu = 4$ | reject |
| $H_0\text{: } \mu = 5$ | do not reject |
| $H_0\text{: } \mu = 6$ | reject |


### Lesson 13.4 check

1. A test checks if a patient has a disease. $H_0$: the patient is healthy. What is each result? *(Matching)*

| Item | ✅ Answer |
|---|---|
| The patient is healthy, and the test says “sick”. | type I error |
| The patient is sick, and the test says “healthy”. | type II error |
| The patient is sick, and the test says “sick”. | right decision |

2. A test has $\beta = 0.3$ for a certain effect. What is its power? *(Numeric)* ✅ **0.7**
3. You do 400 tests with $\alpha = 0.05$, and all null hypotheses are true. How many false alarms do you expect? *(Numeric)* ✅ **20**
4. You change $\alpha$ from 0.05 to 0.01 and keep the same data size. What happens? *(MC)* ✅ A. fewer false alarms and less power · B. fewer false alarms and more power · C. more false alarms and more power · D. Nothing changes.
5. $H_0\text{: } \mu = 10$ and $\text{SE} = 1$. You reject if $\bar{x} > 12$. The true mean is 13. What is $\beta$? Use $\Phi(1) = 0.8413$. *(Numeric)* ✅ **0.1587**
6. What makes both kinds of errors less likely at the same time? *(MC)* A. a smaller $\alpha$ · B. a larger $\alpha$ · ✅ C. a larger sample · D. more tests
7. You plan 10 tests and want at most a 5% chance of any false alarm. Which limit does the Bonferroni correction give for each p-value? *(Numeric)* ✅ **0.005**

---

## 4. Seatwork prompts

Use $\Phi(1) = 0.8413$, $\Phi(1.5) = 0.9332$, $\Phi(2) = 0.9772$, $\Phi(2.5) = 0.9938$ and $\Phi(3) = 0.9987$.

1. **An interval by hand.** 64 random light bulbs last 1,020 hours on average, and $\sigma = 160$ hours. Find the 95% confidence interval for the mean. *(Answer: $\text{SE} = 20$, $E = 39.2$, so 980.8 to 1,059.2 hours.)*
2. **Say it in words.** Write one correct sentence and one wrong sentence about the interval in prompt 1. *(Example: right: "The method that gave 980.8 to 1,059.2 contains the true mean in 95% of all samples." Wrong: "95% of the bulbs last between 980.8 and 1,059.2 hours.")*
3. **Three levels.** A mean has $\text{SE} = 4$. Find the margins of error for 90%, 95% and 99%. *(Answers: 6.58, 7.84 and 10.304.)*
4. **Plan a sample.** Download times have $\sigma = 8$ seconds. How many downloads do you need for a margin of 1 second at the 95% level? *(Answer: $(1.96 \cdot 8)^2 = 245.9$, so 246.)*
5. **A small sample.** Ten measurements from a Normal population have $\bar{x} = 25$ and $s = 3$. Find the 95% interval. Use $t^{*} = 2.262$. *(Answer: $\text{SE} \approx 0.949$, $E \approx 2.15$, so about 22.85 to 27.15.)*
6. **A survey.** 180 of 300 random students prefer online classes. Find the 95% interval for the proportion. Is it safe to say that more than half of all students prefer them? *(Answer: $\hat{p} = 0.6$, $\text{SE} \approx 0.0283$, so about 0.545 to 0.655. Yes, the whole interval is above 0.5.)*
7. **A complete test.** A machine should fill bags with 500 g, with $\sigma = 10$ g. A sample of 25 bags has a mean of 505 g. Do all five steps of a two-sided test with $\alpha = 0.05$. *(Answer: $\text{SE} = 2$, $z = 2.5$, p-value $2 \cdot 0.0062 = 0.0124$. Reject $H_0$.)*
8. **A claim.** A website says that 20% of its visitors sign up. You see 60 sign-ups among 400 random visitors. Test the claim with $\alpha = 0.05$. *(Answer: $\hat{p} = 0.15$, $\text{SE} = 0.02$, $z = -2.5$, p-value 0.0124. Reject $H_0$.)*
9. **Test and interval.** Use prompt 1 to decide, without a new calculation, if $H_0\text{: } \mu = 1000$ and $H_0\text{: } \mu = 1100$ are rejected at $\alpha = 0.05$. *(Answer: 1,000 is inside the interval, so it is not rejected. 1,100 is outside, so it is rejected.)*
10. **Name the error.** $H_0$: "the bridge is safe". Describe both types of errors. Which one is worse? *(Answer: type I: a safe bridge is closed. Type II: an unsafe bridge stays open. Type II is worse.)*
11. **Power.** $H_0\text{: } \mu = 50$ and $\text{SE} = 2$. You reject if $\bar{x} > 54$. Find $\alpha$, and find the power if the true mean is 57. *(Answer: $\alpha = 1 - \Phi(2) = 0.0228$. For 57, $z = -1.5$, so $\beta = 0.0668$ and the power is 0.9332.)*
12. **Find the mistake.** A classmate writes: "The p-value is 0.04, so the null hypothesis is true with a probability of 4%." *(Answer: the p-value is computed under the assumption that $H_0$ is true. It is the probability of data at least this extreme, not the probability of $H_0$.)*

## 5. Laboratory exercises (Python)

1. In the Lesson 13.1 cell **One interval**, check your answer for **An interval by hand**. *(Answer: use `xbar, sigma, n = 1020, 160, 64`.)*
2. In the Lesson 13.1 cell **Test the method 10,000 times**, replace 1.96 with 1.645. What share of the intervals contains $\mu$ now? *(Answer: about 0.90.)*
3. In the Lesson 13.2 cell **The interval of a score**, find the interval for **A survey**. *(Answer: call `interval(180, 300)`; it gives about 0.545 to 0.655.)*
4. In the Lesson 13.2 cell **Compare two models**, use the scores 0.80 and 0.84. Is 0 inside for 2,000 questions each? *(Answer: no, the interval goes from about 0.016 to 0.064.)*
5. In the Lesson 13.3 cell **A function for every mean**, check your answer for **A complete test**. *(Answer: call `z_test(505, 500, 10, 25)`; it gives 2.5 and 0.0124.)*
6. In the Lesson 13.3 cell **Simulate the null hypothesis**, change the result 18.7 to 20 in both places. How large is the p-value now? *(Answer: about 0.18, so there is no evidence for a change.)*
7. In the Lesson 13.4 cell **Both errors of the alarm**, find a limit for $n = 400$ that makes both errors equal. *(Answer: the middle, 2.225, gives $\alpha = \beta \approx 0.0013$.)*
8. In the Lesson 13.4 cell **Twenty useless ideas**, use 100 tests per team. How many teams have at least one false alarm? *(Answer: change every 20 except the seed to 100; almost all teams do, about 0.994, and with Bonferroni about 0.05.)*
9. Complete all four **Your turn** exercises (Lessons 13.1 to 13.4) and take a screenshot of each ✓ message as proof of completion.
10. *(Optional)* Open `week13-intervals-and-tests.ipynb` in Jupyter and run every cell.
