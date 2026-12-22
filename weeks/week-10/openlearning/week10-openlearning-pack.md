# Week 10 OpenLearning pack

Copy-ready material for entering Week 10 into OpenLearning by hand. The same content runs on the course website in `weeks/week-10/`.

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
| Week 10 Overview | `index.html` | Text |
| 10.1 Counting without listing | `lesson-10-1.html` | Video (your recording), text with the graphs, quiz widget for the check |
| 10.2 The rules of probability | `lesson-10-2.html` | Video, text with the graphs, quiz widget |
| 10.3 Conditional probability and independence | `lesson-10-3.html` | Video, text with the graphs, quiz widget |
| 10.4 Bayes' theorem | `lesson-10-4.html` | Video, text with the graphs, quiz widget, link to the lesson page or the `.ipynb` |
| Week 10 Practice Quiz | `quiz.html` | Quiz widget |

Keep the lesson order on every page: **Discussion (video first, then the notes) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`. A combination is `\binom{n}{r}`, a union is `A \cup B`, an intersection is `A \cap B`, and a conditional probability is `P(A \mid B)`.

Numeric answers: where an answer is a rounded decimal, set a small tolerance (for example 0.005) so that rounded answers and fractions are accepted.

Diagrams: on the website they are interactive. For OpenLearning, take a screenshot of each figure (or of the matching slide in `slides/`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week10-probability.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (12 items)

**Q1.** A username has 2 letters (26 options each) followed by 1 digit. How many usernames are possible? *(Numeric)*
- ✅ **6760**

*Feedback:* $26 \cdot 26 \cdot 10 = 6760$.

**Q2.** Eight teams play in a league. In how many ways can the first, second and third place be filled? *(Multiple choice)*
- A. $\binom{8}{3} = 56$
- ✅ B. $P(8, 3) = 336$
- C. $8^3 = 512$
- D. $3! = 6$

*Feedback:* The places are different, so the order matters, and no team can take two places: $8 \cdot 7 \cdot 6 = 336$.

**Q3.** In how many ways can you choose 2 of 12 photos for a poster? *(Numeric)*
- ✅ **66**

*Feedback:* $\binom{12}{2} = \frac{12 \cdot 11}{2} = 66$.

**Q4.** You roll two dice. What is the probability of a double (both numbers the same)? You can type a fraction. *(Numeric)*
- ✅ **0.16667**

*Feedback:* 6 of the 36 outcomes are doubles: $\frac{6}{36} = \frac{1}{6}$.

**Q5.** In a group, 50% like tea, 70% like coffee, and 30% like both. What is the probability that a person likes **neither**? *(Numeric)*
- ✅ **0.1**

*Feedback:* Tea or coffee: $0.5 + 0.7 - 0.3 = 0.9$. Neither: $1 - 0.9 = 0.1$.

**Q6.** A committee of 2 is chosen at random from 3 women and 4 men. What is the probability that both are women? *(Numeric)*
- ✅ **0.142857**

*Feedback:* $\frac{\binom{3}{2}}{\binom{7}{2}} = \frac{3}{21} = \frac{1}{7} \approx 0.143$.

**Q7.** Of 200 users, 80 are students. Of the students, 60 use the dark theme. Of the others, 30 do. What is $P(\text{student} \mid \text{dark theme})$? *(Multiple choice)*
- A. $\frac{60}{80}$
- B. $\frac{60}{200}$
- ✅ C. $\frac{60}{90}$
- D. $\frac{90}{200}$

*Feedback:* The condition is the dark theme: $60 + 30 = 90$ users. Of them, 60 are students.

**Q8.** A model answers easy questions correctly with the probability 0.9 and hard ones with 0.4. 70% of the questions are easy. What is the probability of a correct answer? *(Numeric)*
- ✅ **0.75**

*Feedback:* $0.7 \cdot 0.9 + 0.3 \cdot 0.4 = 0.63 + 0.12 = 0.75$.

**Q9.** $A$ and $B$ are independent with $P(A) = 0.6$ and $P(B) = 0.5$. What is $P(A \cup B)$? *(Multiple choice)*
- A. 1.1
- B. 0.3
- ✅ C. 0.8
- D. 0.55

*Feedback:* $P(A \cap B) = 0.6 \cdot 0.5 = 0.3$, so $P(A \cup B) = 0.6 + 0.5 - 0.3 = 0.8$.

**Q10.** A sensor misses a fault with the probability 0.2. Three independent sensors watch the same machine. What is the probability that at least one notices the fault? *(Numeric)*
- ✅ **0.992**

*Feedback:* All three miss it with $0.2^3 = 0.008$, and $1 - 0.008 = 0.992$.

**Q11.** 2% of the payments in a shop are fraud. An alarm goes off for 95% of the fraud and for 3% of the honest payments. The alarm goes off. What is the probability of fraud? Round to two decimals. *(Numeric)*
- ✅ **0.39**

*Feedback:* $\frac{0.02 \cdot 0.95}{0.02 \cdot 0.95 + 0.98 \cdot 0.03} = \frac{0.019}{0.0484} \approx 0.39$.

**Q12.** You believe a claim with the odds 1 to 1. New evidence is 4 times as likely if the claim is true. What do you believe now? *(Multiple choice)*
- ✅ A. 0.8
- B. 0.4
- C. 4
- D. 0.75

*Feedback:* New odds: $1 \cdot 4 = 4$. Probability: $\frac{4}{1 + 4} = 0.8$.

---

## 3. Lesson checks

### Lesson 10.1 check

1. A canteen offers 4 main dishes, 3 drinks and 2 desserts. How many different meals with one of each are there? *(Numeric)* ✅ **24**
2. A code has 5 places, and each place is 0 or 1. How many codes are there? *(Numeric)* ✅ **32**
3. What is $P(6, 2)$? *(Numeric)* ✅ **30**
4. What is $\binom{7}{2}$? *(Numeric)* ✅ **21**
5. Match each question with the right count. *(Matching)*

| Item | ✅ Answer |
|---|---|
| a president and a secretary from 8 people | 8 · 7 = 56 |
| two cleaners from 8 people | 8 · 7 / 2 = 28 |
| a 2-digit code with the digits 1 to 8 | 8 · 8 = 64 |

6. How many 2-digit PINs (00 to 99) contain **at least one** 7? *(Numeric)* ✅ **19**
7. Why is $\binom{20}{18}$ equal to $\binom{20}{2}$? *(MC)* A. Both are equal to $20 \cdot 18$. · ✅ B. Choosing 18 items to take is the same as choosing 2 items to leave. · C. The order matters in both. · D. It is only true for even numbers.

### Lesson 10.2 check

1. You roll one die. What is the probability of a number less than 3? You can type a fraction. *(Numeric)* ✅ **0.3333**
2. You roll two dice. What is the probability that the sum is 10? *(Numeric)* ✅ **0.08333**
3. The probability of rain tomorrow is 0.35. What is the probability of no rain? *(Numeric)* ✅ **0.65**
4. $P(A) = 0.7$, $P(B) = 0.5$ and $P(A \cap B) = 0.3$. What is $P(A \cup B)$? *(Numeric)* ✅ **0.9**
5. Which of these cannot be the probabilities of the three outcomes of an experiment? *(MC)* A. 0.2, 0.3, 0.5 · B. 0, 0.4, 0.6 · ✅ C. 0.5, 0.4, 0.3 · D. $\frac{1}{3}, \frac{1}{3}, \frac{1}{3}$
6. $A$ is “it rains” and $B$ is “the bus is late”. Match each sentence with the event. *(Matching)*

| Item | ✅ Answer |
|---|---|
| It rains or the bus is late. | A ∪ B |
| It rains, but the bus is on time. | A ∩ B' |
| It rains and the bus is late. | A ∩ B |
| It does not rain and the bus is on time. | A' ∩ B' |

7. You flip a coin 3 times. What is the probability of **at least one** head? *(Numeric)* ✅ **0.875**

### Lesson 10.3 check

1. You roll a die and learn that the number is more than 2. What is the probability that it is a 5? *(Numeric)* ✅ **0.25**
2. $P(A \cap B) = 0.12$ and $P(B) = 0.4$. What is $P(A \mid B)$? *(Numeric)* ✅ **0.3**
3. Of 50 emails, 20 are ads. Of the 20 ads, 15 have a picture. Of the other 30 emails, 5 have a picture. You pick an email **with a picture**. What is the probability that it is an ad? *(Numeric)* ✅ **0.75**
4. A bag has 4 red and 6 blue marbles. You take two without putting the first back. What is the probability that both are red? *(Numeric)* ✅ **0.13333**
5. It rains on 20% of all days. The bus is late on 50% of the rainy days and on 10% of the other days. On what share of all days is the bus late? Give a number between 0 and 1. *(Numeric)* ✅ **0.18**
6. $P(A) = 0.5$, $P(B) = 0.4$ and $P(A \cap B) = 0.2$. What is true? *(MC)* A. $A$ and $B$ are disjoint. · ✅ B. $A$ and $B$ are independent. · C. $A$ and $B$ are neither. · D. You need more information.
7. A message gets through with the probability 0.5. You send it 4 times, independently. What is the probability that it gets through at least once? *(Numeric)* ✅ **0.9375**

### Lesson 10.4 check

1. A test looks for a disease. Match each probability with its name. *(Matching)*

| Item | ✅ Answer |
|---|---|
| $P(\text{ill})$ | prior |
| $P(\text{positive} \mid \text{ill})$ | likelihood |
| $P(\text{ill} \mid \text{positive})$ | posterior |

2. $P(A) = 0.2$, $P(B \mid A) = 0.6$ and $P(B) = 0.3$. What is $P(A \mid B)$? *(Numeric)* ✅ **0.4**
3. Half of all photos in an app show food. A detector says “food” for 80% of the food photos and for 20% of the others. It says “food”. What is the probability that the photo shows food? *(Numeric)* ✅ **0.8**
4. The same detector is used where only 10% of the photos show food. It says “food”. What is the probability now? *(Numeric)* ✅ **0.3077**
5. A test for a very rare problem is positive. Why is it still likely that there is no problem? *(MC)* A. The test must be broken. · B. Probabilities do not work for rare events. · C. A positive result has no meaning. · ✅ D. There are so many cases without the problem that their false alarms outnumber the real ones.
6. The odds of an event are $\frac{1}{4}$. Evidence with the likelihood ratio 12 arrives. What is the new **probability**? *(Numeric)* ✅ **0.75**
7. The word “the” is in 95% of the spam emails and in 95% of the other emails. An email contains “the”. What happens to the probability of spam? *(MC)* A. It goes up a lot. · ✅ B. It does not change. · C. It goes down. · D. It becomes 0.95.

---

## 4. Seatwork prompts

1. **Codes.** A code has 2 letters followed by 3 digits. How many codes are there if letters and digits may repeat? How many if all characters must be different? *(Answers: $26^2 \cdot 10^3 = 676000$; $26 \cdot 25 \cdot 10 \cdot 9 \cdot 8 = 468000$.)*
2. **Order or not?** From 7 people, choose (a) a chairperson and a treasurer, (b) two people to carry a table. *(Answers: $P(7, 2) = 42$; $\binom{7}{2} = 21$.)*
3. **At least one.** How many 4-digit PINs contain at least one 0? *(Answer: $10^4 - 9^4 = 10000 - 6561 = 3439$.)*
4. **Letters.** In how many ways can the letters of the word LEVEL be arranged? *(Answer: $\frac{5!}{2! \cdot 2!} = 30$.)*
5. **Two dice.** Find the probability that (a) the sum is at least 10, (b) the two numbers are different. *(Answers: $\frac{6}{36} = \frac{1}{6}$; $\frac{30}{36} = \frac{5}{6}$.)*
6. **Addition rule.** $P(A) = 0.45$, $P(B) = 0.35$ and $P(A \cup B) = 0.6$. Find $P(A \cap B)$ and the probability that neither happens. *(Answers: 0.2; 0.4.)*
7. **From a table.** Of 80 users, 50 have version 1 and 30 have version 2. The app crashed for 5 users of version 1 and for 6 users of version 2. Find $P(\text{crash} \mid \text{version 1})$, $P(\text{crash} \mid \text{version 2})$ and $P(\text{version 2} \mid \text{crash})$. *(Answers: 0.1; 0.2; $\frac{6}{11} \approx 0.545$.)*
8. **Without putting back.** A box has 5 red and 3 green pens. You take two. Find the probability that both are green, and the probability that the colors are different. *(Answers: $\frac{3}{8} \cdot \frac{2}{7} = \frac{3}{28} \approx 0.107$; $2 \cdot \frac{5}{8} \cdot \frac{3}{7} = \frac{15}{28} \approx 0.536$.)*
9. **Independent?** Draw one card from 52. Are "the card is a heart" and "the card is a king" independent? Show both sides. *(Answer: yes, $\frac{1}{52} = \frac{1}{4} \cdot \frac{1}{13}$.)*
10. **At least once.** A robot grips a part with the probability 0.7 in each independent try. What is the probability that it succeeds within 3 tries? *(Answer: $1 - 0.3^3 = 0.973$.)*
11. **Bayes.** 5% of the messages in a forum are harmful. A filter flags 90% of the harmful messages and 10% of the others. A message is flagged. What is the probability that it is harmful? Solve it by counting 1,000 messages first. *(Answer: $\frac{45}{45 + 95} = \frac{45}{140} \approx 0.321$.)*
12. **Find the mistake.** A classmate writes: "The test finds 99% of the ill people. My test is positive, so I am ill with a probability of 99%." *(Answer: this mixes up $P(\text{positive} \mid \text{ill})$ and $P(\text{ill} \mid \text{positive})$. The second one also depends on how common the disease is and on the false alarms.)*

## 5. Laboratory exercises (Python)

1. In the Lesson 10.1 cell **Factorials, permutations and combinations**, check your answers for **Order or not?**. *(Answer: use `math.perm(7, 2)` and `math.comb(7, 2)`.)*
2. In the Lesson 10.1 cell **Check a count by brute force**, count the 4-digit PINs with at least one 0. *(Answer: use `repeat=4` and the condition `0 in p`; 3439.)*
3. In the Lesson 10.2 cell **Count the outcomes of two dice**, change the condition to check your answers for **Two dice**. *(Answer: `a + b >= 10` and `a != b`.)*
4. In the Lesson 10.2 cell **A birthday in common**, find the smallest group for which the probability of a shared birthday is more than 0.9. *(Answer: 41 people, about 0.903.)*
5. In the Lesson 10.3 cell **Read a table**, enter the numbers from **From a table**. *(Answer: use the rows `[5, 45]` and `[6, 24]`.)*
6. In the Lesson 10.3 cell **Total probability with a dot product**, add a third machine: the shares are 0.5, 0.3 and 0.2, and the faulty shares are 0.02, 0.05 and 0.01. *(Answer: 0.027.)*
7. In the Lesson 10.4 cell **Bayes in three lines**, check your answer for **Bayes**. *(Answer: use the prior `[0.05, 0.95]` and the likelihood `[0.9, 0.1]`.)*
8. In the Lesson 10.4 cell **Update again and again**, try the results in a different order. Does the final probability change? *(Answer: no. The odds are multiplied by the same numbers.)*
9. Complete all four **Your turn** exercises (Lessons 10.1 to 10.4) and take a screenshot of each ✓ message as proof of completion.
10. *(Optional)* Open `week10-probability.ipynb` in Jupyter and run every cell.
