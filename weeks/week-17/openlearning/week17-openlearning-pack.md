# Week 17 OpenLearning pack

Copy-ready material for entering Week 17 into OpenLearning by hand. The same content runs on the course website in `weeks/week-17/`.

**Contents**

1. [Suggested page layout](#1-suggested-page-layout)
2. [Practice quiz (12 items)](#2-practice-quiz-12-items)
3. [Lesson checks](#3-lesson-checks)
4. [Team project: report, presentation and rubric](#4-team-project-report-presentation-and-rubric)
5. [Seatwork prompts](#5-seatwork-prompts)
6. [Laboratory exercises (Python)](#6-laboratory-exercises-python)

> Answers are marked with ✅. This file is in the public repository, so treat the practice quiz as practice, not as a graded assessment.

---

## 1. Suggested page layout

| OpenLearning page | Source on the website | Widgets |
|---|---|---|
| Week 17 Overview | `index.html` | Text |
| 17.1 What if? One change at a time | `lesson-17-1.html` | Video (your recording), text with the graphs, quiz widget for the check |
| 17.2 Derivatives measure sensitivity | `lesson-17-2.html` | Video, text with the graphs, quiz widget |
| 17.3 Many uncertain inputs | `lesson-17-3.html` | Video, text with the graphs, quiz widget |
| 17.4 Report and present your model | `lesson-17-4.html` | Video, text with the graphs, quiz widget, link to the lesson page or the `.ipynb` |
| Week 17 Practice Quiz | `quiz.html` | Quiz widget |
| Team project: report and presentation | section 4 below | Text, group submission |

Keep the lesson order on every page: **Discussion (video first, then the notes) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`. The relative sensitivity is `E = \frac{\partial f}{\partial x} \cdot \frac{x}{f}`.

Numeric answers: where an answer is a rounded decimal, set a small tolerance (for example 0.001). Some questions ask for a percentage with the shortcut. Use a tolerance that also accepts the exact value: 0.13 for the ball and 0.7 for the members in Lesson 17.2, and 0.1 for the square in the practice quiz.

Diagrams: on the website they are interactive. For OpenLearning, take a screenshot of each figure (or of the matching slide in `slides/`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week17-sensitivity-and-project.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (12 items)

**Q1.** What does a sensitivity analysis find out? *(Multiple choice)*
- A. if the code has a syntax error
- ✅ B. how much the result changes when the inputs change
- C. how many people like the model
- D. which computer is the fastest

*Feedback:* You change the inputs a little and watch the result. So you see which inputs matter and if you can trust the answer.

**Q2.** A stand has the profit $P = N(p - c) - R$ with $N = 80$, $p = 30$, $c = 20$ and $R = 500$. The number of sales $N$ is between 60 and 110. What is the swing of the profit? *(Numeric)*
- ✅ **500**

*Feedback:* The profit goes from $600 - 500 = 100$ to $1100 - 500 = 600$, so the swing is 500.

**Q3.** Take the same stand ($p = 30$, $c = 20$, $R = 500$). At how many sales is the profit exactly 0? *(Numeric)*
- ✅ **50**

*Feedback:* $10N - 500 = 0$ gives $N = 50$. Even the lowest value of the range, 60, is above this threshold, so the decision to open the stand is robust.

**Q4.** In a tornado chart, what does the bar at the top show? *(Multiple choice)*
- ✅ A. the input with the largest swing
- B. the cheapest input
- C. the best result
- D. the input that you measured first

*Feedback:* The bars are sorted by their swing. The input at the top makes your answer the most uncertain.

**Q5.** For $f(x, y) = 3x + y^2$ at $x = 1$, $y = 4$: by about how much does $f$ change if $y$ grows by 0.05? Use the partial derivative. *(Numeric)*
- ✅ **0.4**

*Feedback:* $\frac{\partial f}{\partial y} = 2y = 8$, and $8 \cdot 0.05 = 0.4$.

**Q6.** The area of a square is $A = s^2$. You measure the side 3% too long. By about how many percent is the area too large? *(Numeric)*
- ✅ **6**

*Feedback:* The exponent is 2, so $E = 2$ and the error is about $2 \cdot 3 = 6$ percent. The exact value is 6.09 percent.

**Q7.** The relative sensitivity of a result to the input $x$ is $E = 0.1$. What do you do? *(Multiple choice)*
- A. Measure $x$ much more carefully.
- ✅ B. Use the present value of $x$, and spend your time on other inputs.
- C. Throw the model away.
- D. Multiply $x$ by 10.

*Feedback:* An error of 10% in this input changes the result by only about 1%. Other inputs are more important.

**Q8.** A system follows $x_{n+1} = 0.5x_n + 40$, so it settles at 80. Where does it settle if 0.5 is really 0.6? *(Numeric)*
- ✅ **100**

*Feedback:* $\frac{40}{1 - 0.6} = 100$. So 20% more in the input gives 25% more in the long run.

**Q9.** When is a Monte Carlo simulation better than changing one input at a time? *(Multiple choice)*
- A. when the model has only one input
- ✅ B. when you want to know what is likely if all inputs are uncertain at once
- C. when you have no computer
- D. when all inputs are known exactly

*Feedback:* It changes all inputs together and shows how often each result happens.

**Q10.** In a simulation with 5,000 runs, the battery is empty before the evening in 400 runs. Estimate the probability of an empty battery. Use decimals. *(Numeric)*
- ✅ **0.08**

*Feedback:* $\frac{400}{5000} = 0.08$, so 8%.

**Q11.** Which sentence belongs to the **limitations** of a report? *(Multiple choice)*
- A. “The best price is 140 pesos.”
- ✅ B. “We asked only students, so we do not know what teachers would pay.”
- C. “Let $p$ be the price in pesos.”
- D. “The mean absolute error is 0.1 minutes.”

*Feedback:* It says for whom the model was not tested. The others are the answer, the formulation and the validation.

**Q12.** A bar chart compares 98 and 100 points, and its axis starts at 97. What is the problem? *(Multiple choice)*
- A. There is no problem.
- ✅ B. One bar looks three times as long as the other, but the difference is only about 2%.
- C. The numbers are wrong.
- D. Bar charts must be horizontal.

*Feedback:* The bars have the lengths 1 and 3. For bars, start the axis at 0.

---

## 3. Lesson checks

### Lesson 17.1 check

1. Which word fits? *(Matching)*

| Item | ✅ Answer |
|---|---|
| the result with your best values | baseline |
| “between 70 and 130 cups” | range |
| highest result minus lowest result | swing |
| the value where your decision changes | threshold |

2. A taxi ride costs $40 + 15k$ pesos for $k$ kilometers. The distance is between 9 and 12 km. What is the swing of the price? *(Numeric)* ✅ **45**
3. A cookie stand has $P = N(p - c) - R$ with $N = 50$, $p = 20$, $c = 8$ and $R = 300$. The baseline is 300 pesos. What is the profit if only the price changes to 22? *(Numeric)* ✅ **400**
4. In the same cookie stand ($p = 20$, $c = 8$, $R = 300$), how many cookies must you sell so that the profit is exactly 0? *(Numeric)* ✅ **25**
5. Your tornado chart has the walking speed at the top and the length of the bridge at the bottom. You have one free hour. What do you do? *(MC)* A. Measure the bridge again. · ✅ B. Measure the walking speed of more people. · C. Remove the walking speed from the model. · D. Make both bars equally long.
6. Why can the order of the bars change when you use other ranges? *(MC)* A. The model changes. · ✅ B. The swing depends on the effect of an input and also on how far you move it. · C. Tornado charts are random. · D. It cannot change.
7. What can a one-at-a-time analysis **not** show? *(MC)* A. which input has the largest swing · ✅ B. what happens when two inputs change together · C. the effect of the rent · D. the baseline

### Lesson 17.2 check

1. Take $f(x, y) = x^2 y$ at the point $x = 3$, $y = 2$. By about how much does $f$ change when $x$ grows by 0.1? Use the partial derivative. *(Numeric)* ✅ **1.2**
2. A model gives $f = 200$ for the input $x = 20$, and its derivative there is 5. What is the relative sensitivity $E$? *(Numeric)* ✅ **0.5**
3. The volume of a ball is $V = \frac{4}{3} \pi r^3$. The radius is measured 2% too large. By about how many percent is the volume too large? *(Numeric)* ✅ **6**
4. The relative sensitivity of the delivery time to the number of drivers is $E = -0.7$. What does it mean? *(MC)* ✅ A. 1% more drivers make the delivery time about 0.7% shorter. · B. 1% more drivers make the delivery time about 0.7% longer. · C. The time falls by 0.7 minutes for each driver. · D. The model is wrong, because it is negative.
5. What does each value of $E$ say about an error of 1% in the input? *(Matching)*

| Item | ✅ Answer |
|---|---|
| $E = 0$ | the output hardly changes |
| $E = 0.3$ | the error becomes smaller |
| $E = 1$ | the error stays at 1% |
| $E = 4$ | the error becomes larger |

6. You found the best price with a derivative. A friend wants to round it from 48.7 to 50 pesos. What do you say? *(MC)* A. No, the income falls a lot after every small change. · ✅ B. Yes. Close to a maximum the curve is flat, so the income hardly changes. · C. Yes, because the price is not in the model. · D. No, because 50 is larger than 48.7.
7. The number of members is $M = 40 \cdot g^{12}$ after 12 months. Your growth factor $g$ is 1% too large. By about how many percent is your prediction too large? (Use the shortcut.) *(Numeric)* ✅ **12**

### Lesson 17.3 check

1. A system follows $x_{n+1} = 0.7x_n + 90$, so it settles at 300. Where does it settle if 0.7 is really 0.8? *(Numeric)* ✅ **450**
2. You are not sure about the starting value $x_0$ of a model with $x_{n+1} = 0.6x_n + 20$. How does this change the long run? *(MC)* A. It changes the fixed point a lot. · ✅ B. It does not change the fixed point. · C. The model runs away. · D. The fixed point becomes negative.
3. For which growth factor should you be the most careful with your answer to “Will it grow or disappear?” *(MC)* A. $a = 0.4 \pm 0.05$ · ✅ B. $a = 0.99 \pm 0.05$ · C. $a = 1.3 \pm 0.05$ · D. $a = 2 \pm 0.05$
4. The profit is $P = x \cdot m - 100$. The number of sales $x$ is between 40 and 60, and the profit per sale $m$ is between 5 and 8 pesos. What is the profit if **everything** goes wrong? *(Numeric)* ✅ **100**
5. A Monte Carlo simulation has 10,000 runs. In 1,200 of them, the team misses the bus. Estimate the probability to **catch** the bus. Use decimals. *(Numeric)* ✅ **0.88**
6. You fix one input at its best value, and the spread of the results falls from 20 to 19. What do you learn? *(MC)* A. This input causes most of the uncertainty. · ✅ B. This input is not very important for the uncertainty. · C. The model is wrong. · D. You need fewer runs.
7. Which report about a trained AI model is the most honest one? *(MC)* A. “The best of 20 runs had 91% right answers.” · ✅ B. “The mean of 20 runs is 86%, and the runs lie between 82% and 91%.” · C. “Our model has 91% right answers.” · D. “It works very well.”

### Lesson 17.4 check

1. In which part of the report does the sentence belong? *(Matching)*

| Item | ✅ Answer |
|---|---|
| “We assume that all buses have 50 seats.” | formulation |
| “On three new days, the mean absolute error was 0.2 minutes.” | validation |
| “The number of guests has the largest swing.” | sensitivity |
| “We have no data for rainy days.” | limitations |

2. Which sentence is the best start for a report? *(MC)* A. “This report has seven parts.” · B. “We used Python and NumPy for our project.” · ✅ C. “A price of 140 pesos brings the most money, about 8400 pesos, because the room has only 60 seats.” · D. “Mathematics is everywhere in our life.”
3. Your simulation gives a mean of 847.3218 pesos, and 90% of the results lie between 404 and 1340. What do you write? *(MC)* A. “The profit is 847.3218 pesos.” · ✅ B. “The profit is about 850 pesos, and probably between 400 and 1350 pesos.” · C. “The profit is somewhere between 0 and 10,000 pesos.” · D. “The profit cannot be computed.”
4. Two bars show the values 105 and 120. The axis starts at 100. How many times as long does the larger bar **look**? *(Numeric)* ✅ **4**
5. Which one is a strong limitation? *(MC)* A. “There could be mistakes.” · B. “Models are never perfect.” · ✅ C. “We counted people only on Mondays, so we do not know if the model works on Fridays.” · D. “We had not enough time.”
6. Your team measures 5, 9 and 14 minutes on three new days. The model predicts 5.5, 8.8 and 14.8. Which mean absolute error do you write in the validation part? *(Numeric)* ✅ **0.5**
7. After your talk, someone asks: “What if your assumption about the price is wrong?” What is the best answer? *(MC)* A. “It is not wrong.” · ✅ B. “With 10% more or less, the profit changes by 250 pesos, but we would still open the stand.” · C. “Good question. We do not know.” · D. “The computer said so.”

---

## 4. Team project: report, presentation and rubric

*Copy this text into the project page. The points are a suggestion. Change them to fit your class.*

**What to do this week**

1. **Validate.** Test your first model from Week 16 with data that you did not use for the fit. Compute the mean absolute error.
2. **Improve.** If the errors show a pattern, go around the cycle once more.
3. **Analyze.** Choose a realistic range for each input, make a tornado chart, and find the threshold where your decision changes.
4. **Write** the report. Hand it in before the presentation in Week 18.
5. **Practice** the presentation once with a clock.

### Report template (3 to 5 pages)

| Part | What to write | Length |
|---|---|---|
| 1. Question and answer | The question in one sentence. The answer in one or two sentences, with a number, a unit and a range. | 5 lines |
| 2. Formulation | Table of the variables and parameters with units and sources. Table of the assumptions: assumption, reason, what happens if it is wrong. Objective and constraints, if you have them. | 1 page |
| 3. Solution | The equations and how you solved them. Put long code at the end. | half a page to 1 page |
| 4. Validation | A graph with the measured points and the model. The mean absolute error on new data. | half a page |
| 5. Sensitivity | The ranges and why you chose them, a tornado chart, the threshold, and one sentence with the conclusion. | half a page to 1 page |
| 6. Limitations | Three concrete sentences: where does the model stop working, and why? | 5 lines |
| 7. Sources and team | Data sources and tools. One line for each person: who did what? | 5 lines |

### Presentation (10 minutes + 5 minutes of questions)

| Slide | Content | Time |
|---|---|---|
| 1 | The question, and why it is interesting | 1 min |
| 2 | The answer in one sentence | 1 min |
| 3 | Variables and the most important assumptions | 2 min |
| 4 | The model, and one graph with the real data | 3 min |
| 5 | The tornado chart: what matters most? | 2 min |
| 6 | Limitations and the next step | 1 min |

Everybody in the team speaks.

### Rubric (suggested, 100 points)

| Criterion | Points | Strong | Acceptable | Needs work |
|---|---|---|---|---|
| Formulation | 20 | 17–20: clear question, all variables with units, each assumption with a reason | 10–16: the question is clear, but some units or reasons are missing | 0–9: the question or the variables are not clear |
| Solution | 15 | 13–15: mathematics and code are right and easy to follow | 8–12: small mistakes, or some steps are missing | 0–7: the result cannot be checked |
| Validation | 15 | 13–15: tested with real data that were not used for the fit, and the errors are discussed | 8–12: compared only with the data used for the fit | 0–7: no comparison with real data |
| Sensitivity analysis | 20 | 17–20: realistic ranges, a graph, a threshold or a clear conclusion | 10–16: inputs are changed, but the ranges or the conclusion are missing | 0–9: only one result, no "what if?" |
| Interpretation and limitations | 15 | 13–15: an answer in ordinary words, with concrete limits | 8–12: the answer is there, but the limits are general | 0–7: only numbers |
| Report and presentation | 15 | 13–15: clear, well organized, on time, everybody takes part | 8–12: understandable, but too long, or one person does everything | 0–7: hard to follow |

### Questions that the audience can ask

1. What happens if this assumption is wrong?
2. Which number did you measure, and which one did you guess?
3. For which cases should nobody use your model?
4. What would you do with one more week?

### Team form (each student fills it in alone)

| Question | Answer |
|---|---|
| What did I do in this project? | |
| What did each of the others do? | |
| What worked well in our team? | |
| What would I change next time? | |

---

## 5. Seatwork prompts

1. **Baseline and swing.** A babysitter earns $80h + 50$ pesos for $h$ hours. The baseline is 3 hours, and the range is 2 to 5 hours. Find the baseline result and the swing. *(Answer: 290 pesos. The swing is $450 - 210 = 240$ pesos.)*
2. **A small tornado.** A trip costs $C = \frac{d}{k} \cdot f$, with $d = 120$ km, $k = 12$ km per liter and $f = 60$ pesos per liter. Change $d$ to 100 and 140, and then $k$ to 10 and 15. Which bar is longer? *(Answer: the baseline is 600 pesos. For $d$: 500 and 700, swing 200. For $k$: 720 and 480, swing 240. So the bar of $k$ is longer.)*
3. **Find the threshold.** A school club sells tickets for 50 pesos each. The hall costs 1,500 pesos. How many tickets must it sell? It expects between 45 and 80. Is the decision robust? *(Answer: 30 tickets. Even the lowest value, 45, is enough, so it is robust.)*
4. **Realistic ranges.** Write a baseline, a low value and a high value for the time that you need to get to school. Give a reason for the high value. *(Sample answer: 25 minutes, between 20 and 45. On rainy days, the traffic is slow.)*
5. **Partial derivatives.** Take $f(x, y) = xy + 2y$ at $x = 4$, $y = 5$. By about how much does $f$ change if $x$ grows by 0.2? And if $y$ grows by 0.2? *(Answer: $\frac{\partial f}{\partial x} = y = 5$ gives 1. $\frac{\partial f}{\partial y} = x + 2 = 6$ gives 1.2.)*
6. **Relative sensitivity.** Compute $E$ for both inputs in the last question. *(Answer: $f = 30$. $E_x = 5 \cdot \frac{4}{30} \approx 0.67$ and $E_y = 6 \cdot \frac{5}{30} = 1$.)*
7. **Powers.** The energy of a moving ball is $\frac{1}{2} m v^2$. You throw it 10% faster. By about how many percent does the energy grow? What is the exact value? *(Answer: about 20 percent. Exactly: $1.1^2 = 1.21$, so 21 percent.)*
8. **The long run.** For $x_{n+1} = 0.8x_n + 50$, find the fixed point. Then change 0.8 to 0.9. *(Answer: 250 and 500. The fixed point doubles.)*
9. **Worst case and best case.** A cake needs between 20 and 30 minutes to prepare, 40 to 50 minutes in the oven, and 15 to 40 minutes to cool. Give the shortest and the longest total time. Why is the longest time not very likely? *(Answer: 75 and 120 minutes. All three parts must be slow on the same day.)*
10. **Read a simulation.** In 2,000 runs, the cake was ready in time in 1,700 runs. Write one sentence for a person who does not know mathematics. *(Sample answer: "In about 85 of 100 cases the cake is ready in time, so start a little earlier to be safe.")*
11. **Repair the sentence.** "The model gives 34.2871 minutes." Make it ready for a report. The results lie between 30 and 39 minutes in 90% of the cases. *(Sample answer: "It takes about 34 minutes, and in most cases between 30 and 39 minutes.")*
12. **Repair the limitation.** "Our model is not perfect." Write a strong limitation for the canteen model. *(Sample answer: "We measured only at lunch with one cashier, so the model does not work when a second cashier opens.")*

## 6. Laboratory exercises (Python)

1. In the Lesson 17.1 cell **A table of swings**, change the range of the cups to 95 to 105, as if you had taken orders. *(Answer: the swing falls from 900 to 150. Now the price has the largest swing.)*
2. In the Lesson 17.1 cell **When does the order change?**, use pizzas with 10 slices. *(Answer: write `pizzas(per_pizza=10)`. The baseline is now 9 pizzas.)*
3. In the Lesson 17.2 cell **Relative sensitivity for every model**, add the model of your team, or the trip from seatwork 2. *(Answer for the trip: 1 for the distance, about −1 for the km per liter, and 1 for the price of the fuel.)*
4. In the Lesson 17.2 cell **The flat top**, find the lowest price that loses less than 1%. *(Answer: 117 pesos. It loses exactly 1%, so 118 pesos if you want less than 1%.)*
5. In the Lesson 17.3 cell **10,000 days at the fair**, use only 100 runs and the seeds 17, 18 and 19. *(Answer: the mean and the limits change from run to run. With 10,000 runs, they hardly move.)*
6. In the same cell, replace the uniform cups by `rng.normal(100, 10, n)`. *(Answer: the spread becomes smaller, because values far from 100 are now rare.)*
7. In the Lesson 17.3 cell **Almost the same factor, two stories**, use 300 days. *(Answer: 0.99 gives about 5 people and 1.01 gives about 1,979.)*
8. In the Lesson 17.4 cell **How to lie with an axis**, start the left axis at 8000. *(Answer: the bars have the lengths 450 and 400. The difference now looks like about 13%, which is still too much.)*
9. In the Lesson 17.4 cell **A complete small project**, put in the model of your team: the function, the baseline, the ranges and the data.
10. Complete all four **Your turn** exercises (Lessons 17.1 to 17.4) and take a screenshot of each ✓ message as proof of completion.
11. *(Optional)* Open `week17-sensitivity-and-project.ipynb` in Jupyter and run every cell.
