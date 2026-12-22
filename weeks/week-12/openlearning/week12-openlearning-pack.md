# Week 12 OpenLearning pack

Copy-ready material for entering Week 12 into OpenLearning by hand. The same content runs on the course website in `weeks/week-12/`.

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
| Week 12 Overview | `index.html` | Text |
| 12.1 Populations and samples | `lesson-12-1.html` | Video (your recording), text with the graphs, quiz widget for the check |
| 12.2 Sampling variability | `lesson-12-2.html` | Video, text with the graphs, quiz widget |
| 12.3 The Law of Large Numbers | `lesson-12-3.html` | Video, text with the graphs, quiz widget |
| 12.4 The Central Limit Theorem | `lesson-12-4.html` | Video, text with the graphs, quiz widget, link to the lesson page or the `.ipynb` |
| Week 12 Practice Quiz | `quiz.html` | Quiz widget |

Keep the lesson order on every page: **Discussion (video first, then the notes) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`. The sample mean is `\bar{x}`, the sample proportion is `\hat{p}`, the standard error is `\text{SE}`, and a square root is `\sqrt{n}`.

Numeric answers: where an answer is a rounded decimal, set a small tolerance (for example 0.005) so that rounded answers and fractions are accepted.

Diagrams: on the website they are interactive. For OpenLearning, take a screenshot of each figure (or of the matching slide in `slides/`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week12-sampling-and-limits.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (12 items)

**Q1.** A company wants to know how satisfied its 8,000 customers are. It calls 250 of them, chosen at random. What is the population? *(Multiple choice)*
- A. the 250 customers who are called
- ✅ B. all 8,000 customers
- C. the customers who are satisfied
- D. the mean satisfaction

*Feedback:* The population is the whole group you want to know about. The 250 customers are the sample.

**Q2.** A sample has the values 1, 4, 4 and 7. What is the sample variance $s^2$? *(Numeric)*
- ✅ **6**

*Feedback:* The mean is 4, and $(-3)^2 + 0^2 + 0^2 + 3^2 = 18$. Divide by $n - 1 = 3$: $s^2 = 6$.

**Q3.** A photo app asks its users for feedback, and 5,000 of them answer by their own choice. What is the main problem? *(Multiple choice)*
- A. The sample is too small.
- ✅ B. The sample can be biased, because the users chose themselves.
- C. The population is too large.
- D. The statistic $\hat{p}$ cannot be computed.

*Feedback:* People with a strong opinion answer more often. A larger sample of volunteers has the same problem.

**Q4.** A population has $\sigma = 18$. What is the standard error of the mean of 81 values? *(Numeric)*
- ✅ **2**

*Feedback:* $\frac{18}{\sqrt{81}} = \frac{18}{9} = 2$.

**Q5.** The standard error of a mean is 6 with $n = 50$. How many values do you need for a standard error of 2? *(Numeric)*
- ✅ **450**

*Feedback:* The error must become 3 times smaller, so you need $3^2 = 9$ times as many values: $9 \cdot 50 = 450$.

**Q6.** $p = 0.2$ and $n = 100$. What is the standard error of $\hat{p}$? *(Numeric)*
- ✅ **0.04**

*Feedback:* $\sqrt{\frac{0.2 \cdot 0.8}{100}} = \sqrt{0.0016} = 0.04$.

**Q7.** What does the Law of Large Numbers say? *(Multiple choice)*
- A. After many losses, a win becomes more likely.
- ✅ B. The mean of many independent values comes close to $\mu$.
- C. A large sample is always unbiased.
- D. Large samples have a Normal distribution.

*Feedback:* The law is about the mean of independent values with the same distribution. It does not change the next result, and it does not remove bias.

**Q8.** The first 20 flips of a fair coin show 20 heads. You flip it 180 more times. What share of heads do you expect in all 200 flips? *(Numeric)*
- ✅ **0.55**

*Feedback:* You expect 90 heads in the 180 new flips. So the share is $\frac{20 + 90}{200} = 0.55$.

**Q9.** Waiting times are very skewed. A program saves one million of them. What does their histogram look like? *(Multiple choice)*
- A. a bell, because of the Central Limit Theorem
- B. a bell, because of the Law of Large Numbers
- ✅ C. skewed, like the population
- D. flat

*Feedback:* A large sample looks like its population. Only the means of many samples would look like a bell.

**Q10.** $\mu = 100$, $\sigma = 15$ and $n = 36$. What is the z-score of the sample mean 105? *(Numeric)*
- ✅ **2**

*Feedback:* $\text{SE} = \frac{15}{6} = 2.5$, and $\frac{105 - 100}{2.5} = 2$.

**Q11.** Files have a mean size of 5 MB with $\sigma = 2$ MB. About how likely is it that 100 random files need more than 520 MB together? Use $\Phi(1) = 0.8413$. *(Numeric)*
- ✅ **0.1587**

*Feedback:* The sum has the mean 500 and the standard deviation $2 \cdot \sqrt{100} = 20$. So $z = \frac{520 - 500}{20} = 1$, and $1 - 0.8413 = 0.1587$.

**Q12.** A model gets 92% on 50 questions, and another one gets 90% on 50 other questions. What can you say? *(Multiple choice)*
- A. The first model is better.
- B. The second model is better.
- C. Both models are exactly equally good.
- ✅ D. The difference is smaller than the standard errors, so it can easily be chance.

*Feedback:* Each score has a standard error of about 0.04. A difference of 0.02 is well within that. A larger test is needed.

---

## 3. Lesson checks

### Lesson 12.1 check

1. A city has 90,000 households. You choose 400 of them at random and find that they use 210 liters of water per day on average. What is what? *(Matching)*

| Item | ✅ Answer |
|---|---|
| all 90,000 households | population |
| the 400 chosen households | sample |
| 210 liters | statistic |
| the mean use of all households in the city | parameter |

2. A sample has the values 3, 5, 10 and 6. What is $\bar{x}$? *(Numeric)* ✅ **6**
3. What is the sample variance $s^2$ of 2, 4 and 9? *(Numeric)* ✅ **13**
4. You test 250 chips, and 235 of them work. What is $\hat{p}$ for “the chip works”? *(Numeric)* ✅ **0.94**
5. You want to know how much time the students of a school spend online. Which sample is best? *(MC)* A. 300 students who answer a link on social media · ✅ B. 40 students chosen at random from the list of all students · C. all 120 members of the computer club · D. the first 60 students who enter the library
6. A biased survey with 100 answers is repeated in the same way with 10,000 answers. What happens? *(MC)* A. The bias gets smaller. · B. The bias disappears. · ✅ C. The bias stays about the same. · D. The sample becomes the population.
7. 70% of the users of an app are on a phone and spend 20 minutes per day on average. The other 30% are on a computer and spend 50 minutes on average. What is the population mean in minutes? *(Numeric)* ✅ **29**

### Lesson 12.2 check

1. A population has $\sigma = 20$. What is the standard error of the mean for $n = 100$? *(Numeric)* ✅ **2**
2. You take 4 times as many values. What happens to the standard error of the mean? *(MC)* A. It stays the same. · ✅ B. It becomes half as large. · C. It becomes a quarter as large. · D. It becomes twice as large.
3. $\sigma = 12$, and you want a standard error of 0.5. How many values do you need? *(Numeric)* ✅ **576**
4. In a population, $p = 0.5$. What is the standard error of $\hat{p}$ for $n = 400$? *(Numeric)* ✅ **0.025**
5. A population has the values 0 and 6, equally likely, so $\mu = 3$ and $\sigma^2 = 9$. You draw 3 values, and each one goes back before the next draw. What is $\text{Var}(\bar{X})$? *(Numeric)* ✅ **3**
6. You increase $n$ from 50 to 5,000. What happens to each number? *(Matching)*

| Item | ✅ Answer |
|---|---|
| the population mean | stays the same |
| the population standard deviation | stays the same |
| the standard error of the mean | gets smaller |
| the bias of a sample from the wrong group | stays the same |

7. City A has 50,000 people, and city B has 5,000,000. You ask 500 random people in each city if they use a chatbot. Which estimate is more precise? *(MC)* A. A is much more precise. · B. B is much more precise. · ✅ C. Both are about equally precise. · D. You cannot compare two cities.

### Lesson 12.3 check

1. You roll a fair die 100,000 times. Which number will the average be close to? *(Numeric)* ✅ **3.5**
2. A fair coin shows heads 8 times in a row. What is the probability of tails on the next flip? *(MC)* A. more than 0.5, because tails is due · ✅ B. exactly 0.5 · C. less than 0.5, because the coin is on a streak · D. You cannot know it.
3. The first 10 flips of a fair coin are all heads. You flip it 90 more times. What share of heads do you expect in all 100 flips? *(Numeric)* ✅ **0.55**
4. A simulation with 2,000 runs shows the event 460 times. What is your estimate of its probability? *(Numeric)* ✅ **0.23**
5. $\sigma^2 = 4$, $n = 400$ and $d = 0.5$. What is the upper limit $\frac{\sigma^2}{n \cdot d^2}$ for $P(\lvert \bar{X}_n - \mu \rvert > d)$? *(Numeric)* ✅ **0.04**
6. You flip a fair coin more and more often. Which statement is true? *(MC)* A. The number of heads comes closer and closer to half the number of flips. · ✅ B. The share of heads comes closer and closer to 0.5. · C. After many heads, more tails must follow. · D. After 1,000 flips the share is exactly 0.5.
7. Will the mean of a very large sample be close to the population mean? *(Matching)*

| Item | ✅ Answer |
|---|---|
| 10,000 chips chosen at random from all chips | yes |
| 10,000 volunteers from an online survey | not necessarily |
| 1 chip that is measured 10,000 times | not necessarily |


### Lesson 12.4 check

1. A population is very skewed. You take many random samples of size 200. What looks approximately like a bell? *(MC)* A. the values in the population · B. the values in one sample · ✅ C. the means of the samples · D. all of them
2. A population has $\mu = 50$ and $\sigma = 10$. For samples of size 25, what is the z-score of the sample mean 54? *(Numeric)* ✅ **2**
3. With the same numbers, about how likely is a sample mean **above** 52? Use $\Phi(1) = 0.8413$. *(Numeric)* ✅ **0.1587**
4. A package weighs 2 kg on average, with $\sigma = 0.5$ kg. What is the standard deviation of the total weight of 100 packages, in kg? *(Numeric)* ✅ **5**
5. For which Binomial variable is the Normal approximation good, by the rule in this lesson? *(MC)* A. $n = 20$, $p = 0.1$ · B. $n = 1000$, $p = 0.005$ · C. $n = 100$, $p = 0.95$ · ✅ D. $n = 200$, $p = 0.3$
6. A model has the accuracy 0.8, and you test it with 1,600 questions. About 95% of all such tests give a score between $0.8 - e$ and $0.8 + e$. What is $e$? *(Numeric)* ✅ **0.02**
7. Which result of this week answers the question? *(Matching)*

| Item | ✅ Answer |
|---|---|
| Why does the distribution of a mean look like a bell? | Central Limit Theorem |
| Why does a casino earn money in the long run? | Law of Large Numbers |
| How far is a mean of 100 values from the truth, typically? | standard error |


---

## 4. Seatwork prompts

1. **What is what?** A bakery bakes 2,000 rolls a day and weighs 40 of them. The 40 rolls weigh 61 g on average. Name the population, the sample, the parameter and the statistic. *(Answers: all 2,000 rolls; the 40 rolls; the mean weight of all 2,000 rolls; 61 g.)*
2. **Statistics by hand.** Find $\bar{x}$, $s^2$ and $s$ for the values 12, 15, 9, 14, 10. *(Answers: 12; $\frac{0 + 9 + 9 + 4 + 4}{4} = 6.5$; about 2.55.)*
3. **Find the bias.** What is wrong with each sample? (a) A gym asks its members how much people in the city exercise. (b) A website asks "Do you like our site?" in a pop-up at the end of a visit. (c) A company studies only successful startups to find out how to succeed. *(Answers: (a) easy to reach: members exercise more; (b) volunteers, and people who left early are missing; (c) survivors: the failed startups are missing.)*
4. **All samples.** A population has the values 1, 3 and 5. List all 9 samples of size 2 (with replacement) and their means. Find the mean and the variance of $\bar{X}$. *(Answers: the means 1, 2, 3, 4, 5 appear 1, 2, 3, 2, 1 times; the mean is 3; the variance is $\frac{4}{3}$, half of $\sigma^2 = \frac{8}{3}$.)*
5. **Standard error.** Download times have $\sigma = 8$ seconds. Find the standard error of the mean for $n = 16$, $n = 64$ and $n = 256$. *(Answers: 2, 1 and 0.5 seconds.)*
6. **Plan a sample.** How many downloads do you need for a standard error of 0.4 seconds? *(Answer: $\left(\frac{8}{0.4}\right)^2 = 400$.)*
7. **A proportion.** 36% of the users of an app are students. You ask 144 random users. Find the standard error of $\hat{p}$. *(Answer: $\sqrt{\frac{0.36 \cdot 0.64}{144}} = \frac{0.48}{12} = 0.04$.)*
8. **An upper limit.** Use $\frac{\sigma^2}{n \cdot d^2}$ to find an $n$ so that the share of heads of a fair coin is more than 0.05 away from 0.5 with a probability of at most 0.01. *(Answer: $\frac{0.25}{n \cdot 0.0025} = 0.01$, so $n = 10{,}000$. The limit is rough, so far fewer flips are enough in truth.)*
9. **Watered down.** A basketball player normally hits 50% of the shots, independently, but misses the first 6 shots of the season. What share of hits do you expect after 100 shots? *(Answer: $\frac{0 + 47}{100} = 0.47$.)*
10. **A mean and the bell.** Light bulbs last 1,000 hours on average, with $\sigma = 200$ hours. Find the probability that the mean of 100 bulbs is below 970 hours. *(Answer: $\text{SE} = 20$, $z = -1.5$, $\Phi(-1.5) \approx 0.067$.)*
11. **A sum.** A photo needs 3 MB on average, with $\sigma = 1$ MB. How likely is it that 400 photos need more than 1,240 MB? *(Answer: mean 1,200, standard deviation 20, $z = 2$, about 0.023.)*
12. **Find the mistake.** A classmate writes: "By the Central Limit Theorem, incomes are Normal if you ask enough people." *(Answer: the theorem is about the mean of a sample. The incomes themselves stay skewed.)*

## 5. Laboratory exercises (Python)

1. In the Lesson 12.1 cell **Mean, spread and proportion**, check your answers for **Statistics by hand**. *(Answer: use `x = np.array([12, 15, 9, 14, 10])`.)*
2. In the Lesson 12.1 cell **Who answers the survey?**, let happy customers answer with the probability 0.3 and unhappy ones with 0.3 as well. What changes? *(Answer: the survey is now close to 0.8, because both groups answer equally often.)*
3. In the Lesson 12.2 cell **All 16 samples**, check your answers for **All samples**. *(Answer: use `population = [1, 3, 5]`; the counts are now out of 9, so change both texts with 16.)*
4. In the Lesson 12.2 cell **Ten thousand samples**, use $n = 100$. What happens to the dark hill? *(Answer: it becomes half as wide, because the standard error falls from about 3.1 to about 1.5.)*
5. In the Lesson 12.3 cell **The running average**, use a loaded die that shows 6 with the probability 0.5 and every other number with 0.1. *(Answer: use `rng.choice([1, 2, 3, 4, 5, 6], size=5000, p=[0.1] * 5 + [0.5])`; the averages settle at 4.5, so also change the dashed line.)*
6. In the Lesson 12.3 cell **Estimate a probability**, estimate the probability that the sum of 4 rolls is at least 18. *(Answer: use `np.mean(rolls.sum(axis=1) >= 18)`; the exact value is $\frac{206}{1296} \approx 0.159$.)*
7. In the Lesson 12.4 cell **From skewed to Normal**, use a flat population between 0 and 1. *(Answer: use `mu = 0.5`, `sigma = np.sqrt(1/12)` and `rng.random((20000, n))`; the bell appears already at $n = 5$.)*
8. In the Lesson 12.4 cell **Waiting times: formula and simulation**, use $n = 400$ and the limit 4.4 minutes. Compare the two results. *(Answer: $\text{SE} = 0.2$ and $z = 2$, so the theorem says 0.0228 again. The simulation is now closer to it, about 0.025.)*
9. Complete all four **Your turn** exercises (Lessons 12.1 to 12.4) and take a screenshot of each ✓ message as proof of completion.
10. *(Optional)* Open `week12-sampling-and-limits.ipynb` in Jupyter and run every cell.
