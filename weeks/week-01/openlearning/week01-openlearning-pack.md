# Week 1 OpenLearning pack

Copy-ready material for entering Week 1 into OpenLearning by hand. The same content runs on the course website in `weeks/week-01/`.

**Contents**

1. [Suggested page layout](#1-suggested-page-layout)
2. [Practice quiz (10 items)](#2-practice-quiz-10-items)
3. [Lesson checks](#3-lesson-checks)
4. [Seatwork prompts](#4-seatwork-prompts)
5. [Oral recitation prompts](#5-oral-recitation-prompts)
6. [Hands-on setup exercise](#6-hands-on-setup-exercise)

> Answers are marked with ✅. This file is in the public repository, so treat the practice quiz as practice, not as a graded assessment.

---

## 1. Suggested page layout

| OpenLearning page | Source on the website | Widgets |
|---|---|---|
| Week 1 Overview | `index.html` | Text, checklist |
| 1.1 Welcome and how this course works | `lesson-1-1.html` | Video (your recording), text, quiz widget for the check |
| 1.2 Why mathematics matters in AI | `lesson-1-2.html` | Video, text, quiz widget, reflection post |
| 1.3 Your first Python calculations | `lesson-1-3.html` | Video, text, quiz widget, link to the lesson page or the `.ipynb` |
| Week 1 Practice Quiz | `quiz.html` | Quiz widget |

Keep the lesson order on every page: **Discussion (video or text) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`.

---

## 2. Practice quiz (10 items)

**Q1.** Which is the correct order of the three steps in every lesson? *(Multiple choice)*
- ✅ A. Discussion → Check your understanding → Python tutorial
- B. Python tutorial → Discussion → Check your understanding
- C. Check your understanding → Discussion → Python tutorial
- D. Discussion → Python tutorial → Check your understanding

*Feedback:* Discussion (video, then notes), then Check your understanding, then the Python tutorial.

**Q2.** How is a 3-hour weekend session divided? *(Multiple choice)*
- A. 3 hours of lecture
- B. 1 hour of lecture and 2 hours of laboratory
- C. 90 minutes of lecture and 90 minutes of quizzes
- ✅ D. 2 hours of lecture and 1 hour of guided laboratory

*Feedback:* Each session has about 2 hours of lecture and 1 hour of guided laboratory.

**Q3.** In the suggested grading scheme, the midterm score is made up of… *(Multiple choice)*
- A. 100% midterm assessment
- ✅ B. 50% activities and 50% midterm assessment
- C. 30% activities and 70% midterm assessment
- D. 50% activities and 50% final assessment

*Feedback:* $\text{Midterm score} = \frac{1}{2}(\text{Activities}) + \frac{1}{2}(\text{Midterm assessment})$

**Q4.** Carla's second-half activities average 92 and her final assessment is 78. What is her final score? *(Numeric)*
- ✅ **85**

*Feedback:* $\frac{92 + 78}{2} = \frac{170}{2} = 85$

**Q5.** Which area of mathematics lets an AI system store an image as a grid of numbers? *(Multiple choice)*
- A. Probability
- B. Calculus
- ✅ C. Linear algebra
- D. Numerical methods

*Feedback:* A grayscale image is a matrix (table) of pixel values.

**Q6.** A team tests a new model on 200 sample messages and wants to know whether it is truly better than the old model. Which topic helps most? *(Multiple choice)*
- ✅ A. Statistical inference
- B. Linear algebra
- C. Discrete and algebraic foundations
- D. Calculus

*Feedback:* Inference uses a sample to draw conclusions about the whole population.

**Q7.** Which idea from calculus helps find the point where a model's error is smallest? *(Multiple choice)*
- A. The confidence interval
- ✅ B. The derivative as a rate of change
- C. The truth table
- D. The Markov chain

*Feedback:* Where the derivative equals zero, we find minimum and maximum points.

**Q8.** What does Python print for `print(2 + 3 * 2**3)`? *(Numeric)*
- ✅ **26**

*Feedback:* $2^3 = 8$, then $3 \times 8 = 24$, then $2 + 24 = 26$.

**Q9.** Which Python operator gives the remainder of a division? *(Multiple choice)*
- A. `//`
- B. `**`
- ✅ C. `%`
- D. `^`

*Feedback:* `%` gives the remainder; `//` the whole-number quotient; `**` the power.

**Q10.** What is the mean of the list `[4, 8, 6, 10, 7]`? *(Numeric)*
- ✅ **7**

*Feedback:* $\bar{x} = \frac{4 + 8 + 6 + 10 + 7}{5} = \frac{35}{5} = 7$

---

## 3. Lesson checks

### Lesson 1.1 check

1. In every lesson, what comes right after the discussion? *(MC)* A. The Python tutorial · ✅ B. A short check of your understanding · C. The practice quiz · D. The video
2. How many hours does the whole course take? *(Numeric)* ✅ **54** ($18 \times 3$)
3. In which week is the midterm assessment given? *(MC)* A. Week 8 · B. Week 10 · ✅ C. Week 9 · D. Week 18
4. Ben's first-half activities average 90 and his midterm assessment is 76. What is his midterm score? *(Numeric)* ✅ **83**
5. Ben's midterm score is 83 and his final score is 85. What is his final grade? *(Numeric)* ✅ **84**

### Lesson 1.2 check

1. Match each AI task with the mathematics behind it *(Matching)*:

| AI task | ✅ Answer |
|---|---|
| Storing a photo as a grid of pixel values | Linear algebra |
| Saying “70% chance of rain tomorrow” | Probability |
| Finding the setting that makes a model's error smallest | Calculus |
| Deciding if a new model is really better, using a sample of test results | Statistical inference |
| Understanding why a computer gets 0.30000000000000004 for 0.1 + 0.2 | Numerical methods |
| Predicting tomorrow's weather state from today's | Mathematical modeling |
| A filter rule: flag if “winner” AND sender NOT in contacts | Discrete and algebraic foundations |

2. At its simplest, an AI model is best described as… *(MC)* A. a set of photos · B. a list of rules that never change · ✅ C. a function that maps an input to an output · D. a random number generator
3. *(Reflection post)* In two or three sentences, describe an AI tool you use and name one area of mathematics it depends on.

### Lesson 1.3 check (by hand, before coding)

| # | Question | ✅ Answer |
|---|---|---|
| 1 | $2 + 3 \times 4^2$ | 50 |
| 2 | $(2 + 3) \times 4$ | 20 |
| 3 | `17 // 5` | 3 |
| 4 | `17 % 5` | 2 |
| 5 | $\sqrt{144}$ | 12 |
| 6 | Mean of 85, 90, 78, 92, 80 | 85 |

---

## 4. Seatwork prompts

1. **Grade calculator by hand.** Make up activity and assessment scores for yourself and compute your midterm score, final score and final grade with the suggested scheme. Show every step.
2. **Course map.** Without looking, list the eight topics in order with their weeks. Then check against the course map.
3. **AI in my day.** List three AI tools you used this week. For each, name one area of mathematics from the course it depends on and explain why in one sentence.
4. **Order of operations.** Evaluate by hand, then check in Python: $5 + 2 \times 3^2$, $(5 + 2) \times 3^2$, `23 // 4`, `23 % 4`.

## 5. Oral recitation prompts

1. Explain the three steps of every lesson and why the check comes before the Python.
2. Why do activities matter as much as the assessments in the suggested grading scheme?
3. Choose one topic of the course and explain, in your own words, one job it does inside an AI system.
4. Why is an AI model often described as a function? Give your own example of an input and an output.
5. What is the difference between `/`, `//` and `%` in Python? Give an example of each.

## 6. Hands-on setup exercise

1. Open the Lesson 1.3 page and press **Run** on the first cell. Confirm that Python loads and prints `50`, `20`, `3 2` and `3.5`.
2. Change `4**2` to `4**3` and predict the new first line before you run it again. *(Answer: 194)*
3. *(Optional)* Install Jupyter locally with `pip install notebook numpy scipy`, open `week01-first-python-calculations.ipynb`, and run every cell.
4. Complete the **Your turn** exercise and take a screenshot of the ✓ message as proof of completion.
