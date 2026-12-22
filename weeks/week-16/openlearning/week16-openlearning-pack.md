# Week 16 OpenLearning pack

Copy-ready material for entering Week 16 into OpenLearning by hand. The same content runs on the course website in `weeks/week-16/`.

**Contents**

1. [Suggested page layout](#1-suggested-page-layout)
2. [Practice quiz (12 items)](#2-practice-quiz-12-items)
3. [Lesson checks](#3-lesson-checks)
4. [Team project: start](#4-team-project-start)
5. [Seatwork prompts](#5-seatwork-prompts)
6. [Laboratory exercises (Python)](#6-laboratory-exercises-python)

> Answers are marked with ✅. This file is in the public repository, so treat the practice quiz as practice, not as a graded assessment.

---

## 1. Suggested page layout

| OpenLearning page | Source on the website | Widgets |
|---|---|---|
| Week 16 Overview | `index.html` | Text |
| 16.1 The modeling cycle | `lesson-16-1.html` | Video (your recording), text with the graphs, quiz widget for the check |
| 16.2 From words to a formulation | `lesson-16-2.html` | Video, text with the graphs, quiz widget |
| 16.3 Difference equations | `lesson-16-3.html` | Video, text with the graphs, quiz widget |
| 16.4 Markov chains | `lesson-16-4.html` | Video, text with the graphs, quiz widget, link to the lesson page or the `.ipynb` |
| Week 16 Practice Quiz | `quiz.html` | Quiz widget |
| Team project: start | section 4 below | Text, group submission |

Keep the lesson order on every page: **Discussion (video first, then the notes) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`. A difference equation is `x_{n+1} = a \, x_n + b`, and a transition matrix is `\begin{bmatrix} 0.8 & 0.4 \\ 0.2 & 0.6 \end{bmatrix}`.

Numeric answers: where an answer is a rounded decimal, set a small tolerance (for example 0.001) so that rounded answers and fractions are accepted. For the answer 28.75 in Lesson 16.3, use a tolerance of 0.06.

Diagrams: on the website they are interactive. For OpenLearning, take a screenshot of each figure (or of the matching slide in `slides/`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week16-mathematical-modeling.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (12 items)

**Q1.** In which order do the four steps of the modeling cycle come? *(Multiple choice)*
- A. solution, formulation, interpretation, validation
- ✅ B. formulation, solution, validation, interpretation
- C. validation, formulation, solution, interpretation
- D. interpretation, solution, formulation, validation

*Feedback:* First make the model, then solve it, then compare it with reality, and then answer the question. If the validation fails, go back to the formulation.

**Q2.** A model predicts 50, 60 and 80. The measured values are 53, 58 and 76. What is the mean absolute error? *(Numeric)*
- ✅ **3**

*Feedback:* The sizes of the errors are 3, 2 and 4, so $\frac{3 + 2 + 4}{3} = 3$.

**Q3.** A model fits the data that you used to build it very well, but it fails on new data. What do you do? *(Multiple choice)*
- A. Use it anyway, because the first fit was good.
- B. Delete the new data.
- ✅ C. Go back to the formulation and improve the model.
- D. Compute the solution with more decimals.

*Feedback:* The validation has found a problem. A new round of the cycle starts with a better formulation or with more data.

**Q4.** “Find the fastest way to school that costs at most 30 pesos.” What are the objective and the constraint? *(Multiple choice)*
- A. objective: the cost, constraint: the time
- ✅ B. objective: the time, constraint: the cost
- C. two objectives and no constraint
- D. no objective and two constraints

*Feedback:* The time should be as small as possible, so it is the objective. The cost has a limit, so it is a constraint.

**Q5.** The income of a stand is $R(p) = p(90 - p)$ for the price $p$. Only 40 cups are available, and $90 - p$ cups are sold. What is the best price? *(Numeric)*
- ✅ **50**

*Feedback:* Without the constraint, $90 - 2p = 0$ gives 45. But then 45 cups are sold. The constraint $90 - p \le 40$ gives $p \ge 50$, so the best price is 50.

**Q6.** You choose whole numbers $x, y \ge 0$ with $x + y \le 5$ and $2x + y \le 8$. What is the largest value of $3x + 2y$? *(Numeric)*
- ✅ **13**

*Feedback:* Both constraints meet at $(3, 2)$, and this gives $9 + 4 = 13$. For comparison, $(4, 0)$ gives 12 and $(0, 5)$ gives 10.

**Q7.** Take $x_{n+1} = 0.5x_n + 30$ with $x_0 = 20$. What is $x_2$? *(Numeric)*
- ✅ **50**

*Feedback:* $x_1 = 10 + 30 = 40$ and $x_2 = 20 + 30 = 50$.

**Q8.** Where does the sequence of the last question settle? *(Numeric)*
- ✅ **60**

*Feedback:* $x^{\ast} = \frac{30}{1 - 0.5} = 60$. Because $\lvert 0.5 \rvert < 1$, the values go there from every start.

**Q9.** A population follows $x_{n+1} = x_n + 0.4x_n \left(1 - \frac{x_n}{500}\right)$ and starts with 20. What happens in the long run? *(Multiple choice)*
- A. It grows without a limit.
- B. It dies out.
- ✅ C. It settles at 500.
- D. It settles at 200.

*Feedback:* The growth stops when the bracket is 0, so at 500. The fixed point 0 is not reached, because small populations grow.

**Q10.** A chain has the matrix $M = \begin{bmatrix} 0.7 & 0.2 \\ 0.3 & 0.8 \end{bmatrix}$ and starts in the first state. What is the probability of the first state after **two** steps? *(Numeric)*
- ✅ **0.55**

*Feedback:* $0.7 \cdot 0.7 + 0.2 \cdot 0.3 = 0.49 + 0.06 = 0.55$.

**Q11.** What is the steady-state probability of the first state for the same matrix? *(Numeric)*
- ✅ **0.4**

*Feedback:* In balance, $0.3a = 0.2b$, so $b = 1.5a$. With $a + b = 1$ you get $a = \frac{1}{2.5} = 0.4$.

**Q12.** What does the Markov assumption say? *(Multiple choice)*
- A. All states have the same probability.
- ✅ B. The next state depends only on the present state.
- C. The system never changes.
- D. Every state is visited exactly once.

*Feedback:* The way to the present state does not matter. Only the present state is important for the next step.

---

## 3. Lesson checks

### Lesson 16.1 check

1. You want to know how many buses a school trip needs. Which step of the cycle is it? *(Matching)*

| Item | ✅ Answer |
|---|---|
| “We assume that 50 students fit into a bus.” | formulation |
| $\frac{180}{50} = 3.6$ | solution |
| “Last year, the same method gave the right number.” | validation |
| “So order 4 buses.” | interpretation |

2. Use the second canteen model $T = 0.8 + 1.2n$. How many minutes do you wait with 6 people in front of you? *(Numeric)* ✅ **8**
3. A model predicts 10, 20 and 30. The measured values are 12, 19 and 33. What is the mean absolute error? *(Numeric)* ✅ **2**
4. All errors of your model are positive and have about the same size. What does this tell you? *(MC)* A. The model is perfect. · B. The data are wrong. · ✅ C. The model misses something systematic, for example a fixed time. · D. You need more decimals.
5. Why do you test a model with new data? *(MC)* A. New data are always more exact. · ✅ B. The model was fitted to the old data, so a good fit there does not prove much. · C. The old data are used up. · D. It makes the mean absolute error smaller.
6. A taxi ride costs 45 pesos plus 15 pesos for each kilometer. You have 200 pesos. How many **full** kilometers can you go? *(Numeric)* ✅ **10**
7. A sunflower grows 5 cm per day in June. Your model says that it will be 18 meters high after one year. What went wrong? *(MC)* A. The multiplication is wrong. · ✅ B. The model was used far outside the range of its data. · C. The mean absolute error is negative. · D. The model has too many details.

### Lesson 16.2 check

1. “I want to read as many pages as possible this week. I have 5 free hours, and I read 30 pages per hour.” Which part is it? *(Matching)*

| Item | ✅ Answer |
|---|---|
| the hours that you read | variable |
| the number of pages | objective |
| at most 5 hours | constraint |
| 30 pages per hour | parameter |

2. 45 guests come to a party, and each one eats 2 slices of pizza. A pizza has 8 slices. How many pizzas do you order? *(Numeric)* ✅ **12**
3. The income of a concert is $R(p) = 200p - p^2$. Which price $p$ gives the largest income? *(Numeric)* ✅ **100**
4. In the same concert, $200 - p$ people come. The hall has 80 seats. Which price is the best now? *(Numeric)* ✅ **120**
5. Which pair is **feasible** for $x + y \le 6$ and $2x + y \le 8$ with $x, y \ge 0$? *(MC)* A. $(3, 3)$ · B. $(4, 1)$ · ✅ C. $(2, 4)$ · D. $(-1, 5)$
6. Use the bake sale: a tray of cookies brings 120 pesos and a tray of brownies 200 pesos. What is the profit of 1 tray of cookies and 4 trays of brownies? *(Numeric)* ✅ **920**
7. A friend says: “Find the cheapest and most comfortable hotel.” What is a good formulation? *(MC)* A. Make the price and the comfort as large as possible. · ✅ B. Find the cheapest hotel with at least 4 stars. · C. There is no constraint. · D. Find a hotel with the average price.

### Lesson 16.3 check

1. Take the rule $x_{n+1} = 2x_n - 3$ with $x_0 = 5$. What is $x_2$? *(Numeric)* ✅ **11**
2. A pond has 400 fish. Every year, 20% of the fish leave, and 100 new fish are added. Which rule is right? *(MC)* A. $x_{n+1} = 0.2x_n + 100$ · ✅ B. $x_{n+1} = 0.8x_n + 100$ · C. $x_{n+1} = 1.2x_n + 100$ · D. $x_{n+1} = x_n + 80$
3. What is the fixed point of $x_{n+1} = 0.8x_n + 100$? *(Numeric)* ✅ **500**
4. What does $x_{n+1} = a \, x_n + 10$ do for each $a$? *(Matching)*

| Item | ✅ Answer |
|---|---|
| $a = 0.5$ | settles from one side |
| $a = -0.5$ | settles with jumps from side to side |
| $a = 1$ | grows by 10 in every step |
| $a = 1.5$ | runs away, faster and faster |

5. A soup has 90 °C in a room with 20 °C. Every minute, the difference to the room becomes half as large. How warm is the soup after 3 minutes, in °C? *(Numeric)* ✅ **28.75**
6. Use the logistic rule with $K = 100$ and $r = 0.5$. The present value is 20. What is the next one? *(Numeric)* ✅ **28**
7. A club gets 5% more members every month. After 6 months, the model $x_{n+1} = 1.05x_n$ fits well. Why should you not use it for the next 20 years? *(MC)* A. 1.05 is not a whole number. · B. The model has no starting value. · ✅ C. The growth will hit a limit, such as the number of people in the town. · D. A difference equation works only for 6 steps.

### Lesson 16.4 check

1. A chain has the matrix $\begin{bmatrix} 0.9 & 0.3 \\ ? & 0.7 \end{bmatrix}$. Which number is missing? *(Numeric)* ✅ **0.1**
2. In the weather matrix $M = \begin{bmatrix} 0.8 & 0.4 \\ 0.2 & 0.6 \end{bmatrix}$ (order: sunny, rainy), what does the number 0.4 mean? *(MC)* A. After a sunny day comes a rainy day with the probability 0.4. · ✅ B. After a rainy day comes a sunny day with the probability 0.4. · C. 40% of all days are rainy. · D. It rains for 0.4 hours.
3. Use the same matrix. Today is **rainy**. What is the probability that the day after tomorrow is sunny? *(Numeric)* ✅ **0.56**
4. For which system is the Markov assumption the worst? *(MC)* A. Your square in a board game with dice · B. A frog that jumps at random between two stones · ✅ C. Your homework grade: it depends on how much you learned in the last months · D. A coin that is tossed again and again
5. A frog sits on stone A or B. From A it jumps to B with 0.3, and from B it jumps to A with 0.1. What is the steady-state probability of A? *(Numeric)* ✅ **0.25**
6. Which vector is a steady state of $M = \begin{bmatrix} 0.5 & 0.25 \\ 0.5 & 0.75 \end{bmatrix}$? *(MC)* A. $\begin{bmatrix} \frac{1}{2} \\ \frac{1}{2} \end{bmatrix}$ · ✅ B. $\begin{bmatrix} \frac{1}{3} \\ \frac{2}{3} \end{bmatrix}$ · C. $\begin{bmatrix} \frac{2}{3} \\ \frac{1}{3} \end{bmatrix}$ · D. $\begin{bmatrix} 1 \\ 2 \end{bmatrix}$
7. Someone notes the mood of a baby for 9 hours: H H C H H H C C H (H = happy, C = crying). Estimate the probability to go from H to C. Use at least 2 decimals. *(Numeric)* ✅ **0.4**

---

## 4. Team project: start

*Copy this text into the project page. The full guide for the report and the presentation follows in Week 17.*

**Your task.** In a team of 3 to 5 people, choose a small real-world question, build a mathematical model for it, and test the model. You present the result in Week 18.

**A good question**

- comes from daily life,
- has an answer with a number or a decision,
- needs only data that you can measure, count or look up in one week.

**Ideas**

1. How many people can the canteen serve in one break?
2. Which price is the best for a school snack?
3. How does a phone battery charge, and when should you unplug it?
4. How fast does a funny video spread in a school?
5. How do shared bikes or umbrellas move between two places?
6. How long does ice stay in a glass of water?
7. How many boxes of tissue does a classroom need in a semester?

**Hand in at the end of Week 16 (one page):**

| Part | Write here |
|---|---|
| Team and names | |
| Question (one sentence with a question mark) | |
| Variables (letter, meaning, unit) | |
| Parameters (known numbers and their source) | |
| Assumptions (each with a short reason) | |
| Objective, if you must decide something | |
| Constraints | |
| First simple model and one computed answer | |
| Data that you will collect for the validation | |

**Checklist for the teacher**

- Is it one question, and can the team answer it with numbers?
- Does every variable have a unit?
- Are the assumptions written down?
- Can the team get data for the validation in one week?

---

## 5. Seatwork prompts

1. **Name the step.** A team wants to know how much rice a party needs. Give one example sentence for each of the four steps of the cycle. *(Sample answer: "Each guest eats 1.5 cups" is formulation, "40 · 1.5 = 60 cups" is solution, "last time, 30 guests ate 46 cups" is validation, and "cook 60 cups" is interpretation.)*
2. **Read the errors.** A model predicts 12, 18 and 30 minutes. Measured are 10, 16 and 28 minutes. Find the mean absolute error, and improve the model. *(Answer: the MAE is 2. All errors, measured − model, are −2, so subtract 2 minutes from every prediction.)*
3. **Write the formulation.** "I have 300 pesos and want to buy as many notebooks and pens as possible. A notebook costs 40 pesos and a pen costs 15 pesos. I need at least 2 notebooks." *(Answer: variables $x$ notebooks and $y$ pens. Objective: $x + y$ as large as possible. Constraints: $40x + 15y \le 300$, $x \ge 2$, $y \ge 0$, whole numbers. The solution is 2 notebooks and 14 pens.)*
4. **A best price.** At the price $p$, a stand sells $60 - p$ cups. Find the best price. Then find it again if only 25 cups are available. *(Answer: $R'(p) = 60 - 2p = 0$ gives $p = 30$ and 30 cups. With 25 cups, $60 - p \le 25$, so $p = 35$.)*
5. **Feasible or not?** Take $x + 2y \le 8$ and $x \le 5$ with $x, y \ge 0$. Test $(5, 2)$, $(4, 2)$ and $(2, 3)$. *(Answer: $(5, 2)$ gives $9 > 8$, so it is not feasible. The other two are feasible, and both give 8.)*
6. **Step by step.** Compute $x_1$, $x_2$ and $x_3$ for $x_{n+1} = 0.5x_n + 8$ with $x_0 = 0$. Where does it settle? *(Answer: 8, 12, 14. The fixed point is $\frac{8}{0.5} = 16$.)*
7. **Write the rule.** A tree nursery has 1000 trees. Every year it sells 25% of the trees and plants 300 new ones. *(Answer: $x_{n+1} = 0.75x_n + 300$. The fixed point is $\frac{300}{0.25} = 1200$.)*
8. **A cold drink.** A juice has 5 °C, and the room has 25 °C. Every minute, the difference becomes 10% smaller. How warm is it after 2 minutes? *(Answer: $25 - 20 \cdot 0.9^2 = 8.8$ °C.)*
9. **Two steps.** Use $M = \begin{bmatrix} 0.6 & 0.5 \\ 0.4 & 0.5 \end{bmatrix}$ and start in state 1. Find the probability of state 1 after 2 steps. *(Answer: $0.6 \cdot 0.6 + 0.5 \cdot 0.4 = 0.56$.)*
10. **The long run.** Find the steady state of the same matrix. *(Answer: $0.4a = 0.5b$ and $a + b = 1$ give $a = \frac{5}{9} \approx 0.556$ and $b = \frac{4}{9} \approx 0.444$.)*
11. **Count the steps.** A student is on time (T) or late (L): T T L T T T L L T T T. Estimate the transition matrix. *(Answer: from T there are 7 steps, 5 to T and 2 to L. From L there are 3 steps, 2 to T and 1 to L. So the columns are $\frac{5}{7}, \frac{2}{7}$ and $\frac{2}{3}, \frac{1}{3}$.)*
12. **Question the assumption.** Name one thing in the late-student model that the Markov assumption ignores. *(Sample answer: the day of the week, the weather, or a promise after being late twice.)*

## 6. Laboratory exercises (Python)

1. In the Lesson 16.1 cell **Round 1: the first model**, change 1.2 to 1.3. Is the mean absolute error smaller? *(Answer: yes, it is about 0.33 instead of 0.8, but the errors now fall from 0.7 to −0.3. There is a new pattern.)*
2. In the Lesson 16.2 cell **The best ticket price**, find the smallest number of seats for which the constraint does not matter. *(Answer: 65.)*
3. In the Lesson 16.2 cell **The bake sale: try everything**, change the profit of a tray of cookies from 120 to 90 pesos. *(Answer: now 5 trays of brownies and no cookies are the best choice, with 1000 pesos.)*
4. In the Lesson 16.3 cell **The game library, week by week**, start with 400 games. *(Answer: the numbers fall: 340, 298, 268.6, and so on. They settle at 200 again.)*
5. In the Lesson 16.3 cell **With and without a limit**, use `r = 2.2`. *(Answer: the values jump above and below 800. This is impossible in a real school, so the step is too large for the model.)*
6. In the Lesson 16.3 cell **Loop and formula**, check your answer for **A cold drink**: use `a = 0.9`, `b = 2.5` and `x0 = 5`. *(Answer: after 2 steps you get 8.8. Change the number of steps in the loop and in the formula. Delete the part with `while`, because it is made for a hot drink.)*
7. In the Lesson 16.4 cell **Weather for the next days**, use the matrix from **Two steps**. *(Answer: 0.6, 0.56, 0.556, and so on. It settles at $\frac{5}{9}$.)*
8. In the Lesson 16.4 cell **Let the cat live**, change 10,000 hours to 24 hours and try the seeds 16, 17 and 18. *(Answer: the shares are very different from day to day. The steady state is a statement about the long run.)*
9. In the Lesson 16.4 cell **A tiny language model**, use your own text of about 50 words. *(Answer: the sentences look right in pairs of words, but they often make no sense as a whole.)*
10. Complete all four **Your turn** exercises (Lessons 16.1 to 16.4) and take a screenshot of each ✓ message as proof of completion.
11. *(Optional)* Open `week16-mathematical-modeling.ipynb` in Jupyter and run every cell.
