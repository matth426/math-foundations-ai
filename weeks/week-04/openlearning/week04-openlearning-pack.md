# Week 4 OpenLearning pack

Copy-ready material for entering Week 4 into OpenLearning by hand. The same content runs on the course website in `weeks/week-04/`.

**Contents**

1. [Suggested page layout](#1-suggested-page-layout)
2. [Practice quiz (10 items)](#2-practice-quiz-10-items)
3. [Lesson checks](#3-lesson-checks)
4. [Seatwork prompts](#4-seatwork-prompts)
5. [Laboratory exercises (Python)](#5-laboratory-exercises-python)

> Answers are marked with ✅. This file is in the public repository, so treat the practice quiz as practice, not as a graded assessment.

---

## 1. Suggested page layout

| OpenLearning page | Source on the website | Widgets |
|---|---|---|
| Week 4 Overview | `index.html` | Text, checklist |
| 4.1 Vectors and norms | `lesson-4-1.html` | Video (your recording), text with the arrow diagrams, quiz widget for the check |
| 4.2 Dot products and angles | `lesson-4-2.html` | Video, text with the angle diagrams, quiz widget |
| 4.3 Matrices and matrix multiplication | `lesson-4-3.html` | Video, text with the diagrams, quiz widget, link to the lesson page or the `.ipynb` |
| Week 4 Practice Quiz | `quiz.html` | Quiz widget |

Keep the lesson order on every page: **Discussion (video first, then the notes) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`. Matrices use `\begin{bmatrix} ... \end{bmatrix}`, with `&` between columns and `\\` between rows.

Diagrams: on the website they are drawn in the page. For OpenLearning, take a screenshot of each figure (or of the matching slide in `slides/`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week04-vectors-and-matrices.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (10 items)

**Q1.** Let $\mathbf{a} = (4, -2, 1)$ and $\mathbf{b} = (1, 3, -5)$. What is the **third** component of $\mathbf{a} + 2\mathbf{b}$? *(Numeric)*
- ✅ **-9**

*Feedback:* $2\mathbf{b} = (2, 6, -10)$, so $\mathbf{a} + 2\mathbf{b} = (6, 4, -9)$.

**Q2.** What is $\lVert (2, -3, 6) \rVert$? *(Numeric)*
- ✅ **7**

*Feedback:* $\sqrt{4 + 9 + 36} = \sqrt{49} = 7$.

**Q3.** Which unit vector has the same direction as $(-8, 6)$? *(Multiple choice)*
- A. $(0.8, -0.6)$
- ✅ B. $(-0.8, 0.6)$
- C. $(-4, 3)$
- D. $(-1, 1)$

*Feedback:* The norm is $\sqrt{64 + 36} = 10$. Divide both components by 10: $(-0.8, 0.6)$.

**Q4.** What is the distance between $(1, -2)$ and $(-2, 2)$? *(Numeric)*
- ✅ **5**

*Feedback:* The difference is $(-3, 4)$ and $\sqrt{9 + 16} = 5$.

**Q5.** What is $(3, -1, 2) \cdot (2, 5, 4)$? *(Numeric)*
- ✅ **9**

*Feedback:* $6 - 5 + 8 = 9$.

**Q6.** $\lVert \mathbf{a} \rVert = 3$, $\lVert \mathbf{b} \rVert = 4$ and $\mathbf{a} \cdot \mathbf{b} = -12$. What is the angle between $\mathbf{a}$ and $\mathbf{b}$? *(Multiple choice)*
- A. $0^\circ$
- B. $90^\circ$
- C. $120^\circ$
- ✅ D. $180^\circ$

*Feedback:* $\cos\theta = \frac{-12}{(3)(4)} = -1$, so $\theta = 180^\circ$. The vectors point in exactly opposite directions.

**Q7.** What is the cosine similarity of $(1, 2)$ and $(2, 1)$? Give a decimal. *(Numeric)*
- ✅ **0.8**

*Feedback:* The dot product is 4 and both norms are $\sqrt{5}$, so $\cos\theta = \frac{4}{5} = 0.8$.

**Q8.** Compute $\begin{bmatrix} 2 & -1 \\ 4 & 3 \end{bmatrix} \begin{bmatrix} 3 \\ 5 \end{bmatrix}$. What is the **second** component of the answer? *(Numeric)*
- ✅ **27**

*Feedback:* The second row gives $(4)(3) + (3)(5) = 27$. The whole answer is $(1, 27)$.

**Q9.** A matrix sends $(1, 0)$ to $(0, 1)$ and $(0, 1)$ to $(-1, 0)$. Which matrix is it? *(Multiple choice)*
- A. $\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$
- B. $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$
- ✅ C. $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$
- D. $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$

*Feedback:* The columns are the places where $(1, 0)$ and $(0, 1)$ land: first column $(0, 1)$, second column $(-1, 0)$. It rotates every vector a quarter turn counterclockwise.

**Q10.** What is $\begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 3 & 0 \\ 1 & 2 \end{bmatrix}$? *(Multiple choice)*
- ✅ A. $\begin{bmatrix} 5 & 4 \\ 1 & 2 \end{bmatrix}$
- B. $\begin{bmatrix} 3 & 6 \\ 1 & 4 \end{bmatrix}$
- C. $\begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}$
- D. $\begin{bmatrix} 4 & 2 \\ 1 & 3 \end{bmatrix}$

*Feedback:* Rows with columns: $(1)(3) + (2)(1) = 5$, $(1)(0) + (2)(2) = 4$, then 1 and 2. The second option is the product in the other order.

---

## 3. Lesson checks

### Lesson 4.1 check

1. How many components does the vector $(5, -2, 0, 7)$ have? *(Numeric)* ✅ **4**
2. Let $\mathbf{a} = (2, -1)$ and $\mathbf{b} = (3, 4)$. What is $\mathbf{a} + \mathbf{b}$? *(MC)* A. $(1, 5)$ · B. $(5, 5)$ · ✅ C. $(5, 3)$ · D. $8$
3. With the same vectors, what is the **second** component of $3\mathbf{a} - \mathbf{b}$? *(Numeric)* ✅ **-7**
4. What is $\lVert (5, 12) \rVert$? *(Numeric)* ✅ **13**
5. What is the distance between $(2, 1)$ and $(8, 9)$? *(Numeric)* ✅ **10**
6. Which unit vector has the same direction as $(0, -4)$? *(MC)* ✅ A. $(0, -1)$ · B. $(0, 1)$ · C. $(-1, 0)$ · D. $(0, -\frac{1}{4})$
7. If $\lVert \mathbf{v} \rVert = 6$, what is $\lVert -2\mathbf{v} \rVert$? *(Numeric)* ✅ **12**

### Lesson 4.2 check

1. What is $(1, 2, 3) \cdot (4, -5, 6)$? *(Numeric)* ✅ **12**
2. A shop sells 2 notebooks at ₱50 and 3 pens at ₱20. Write the total as $(2, 3) \cdot (50, 20)$. What is it, in pesos? *(Numeric)* ✅ **160**
3. What is the angle between $(2, -3)$ and $(6, 4)$? *(MC)* A. less than $90^\circ$ · ✅ B. exactly $90^\circ$ · C. more than $90^\circ$ · D. $0^\circ$
4. $\lVert \mathbf{a} \rVert = 4$, $\lVert \mathbf{b} \rVert = 5$ and the angle between them is $60^\circ$. What is $\mathbf{a} \cdot \mathbf{b}$? (Use $\cos 60^\circ = 0.5$.) *(Numeric)* ✅ **10**
5. What is $\cos\theta$ for the angle between $(1, 0)$ and $(3, 4)$? *(Numeric)* ✅ **0.6**
6. For which $k$ is $(k, 2)$ perpendicular to $(3, -6)$? *(Numeric)* ✅ **4**
7. You know only that $\mathbf{a} \cdot \mathbf{b} = -7$. What must be true? *(MC)* A. $\mathbf{a}$ is shorter than $\mathbf{b}$. · B. One of the norms is negative. · C. The vectors are perpendicular. · ✅ D. The angle between them is more than $90^\circ$.

### Lesson 4.3 check

1. What is the size of $\begin{bmatrix} 1 & 0 & 2 \\ 4 & -1 & 3 \end{bmatrix}$? *(MC)* A. $3 \times 2$ · ✅ B. $2 \times 3$ · C. $2 \times 2$ · D. $6 \times 1$
2. In the same matrix, what is the entry $a_{21}$? *(Numeric)* ✅ **4**
3. Compute $\begin{bmatrix} 1 & -2 \\ 3 & 1 \end{bmatrix} \begin{bmatrix} 5 \\ 2 \end{bmatrix}$. What is the **second** component of the answer? *(Numeric)* ✅ **17**
4. Match each matrix with what it does to a vector. *(Matching)*

| Matrix | ✅ Answer |
|---|---|
| $\begin{bmatrix} 3 & 0 \\ 0 & 3 \end{bmatrix}$ | makes it 3 times as long |
| $\begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}$ | reflects across the y-axis |
| $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ | rotates a quarter turn |
| $\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$ | changes nothing |

5. $A$ is $2 \times 3$ and $B$ is $3 \times 5$. What is the size of $AB$? *(MC)* ✅ A. $2 \times 5$ · B. $3 \times 3$ · C. $5 \times 2$ · D. It is not defined.
6. Let $C = \begin{bmatrix} 1 & 3 \\ 2 & 0 \end{bmatrix} \begin{bmatrix} 4 & 1 \\ 2 & 5 \end{bmatrix}$. What is the entry $c_{12}$? *(Numeric)* ✅ **16**
7. $A$ is $4 \times 2$ and $B$ is $2 \times 4$. Which statement is true? *(MC)* A. $AB = BA$ · B. Only $AB$ is defined. · C. Neither product is defined. · ✅ D. Both are defined, but they have different sizes.

---

## 4. Seatwork prompts

1. **Vector operations.** For $\mathbf{a} = (2, -3)$ and $\mathbf{b} = (-1, 4)$, find (a) $\mathbf{a} + \mathbf{b}$, (b) $\mathbf{a} - \mathbf{b}$, (c) $3\mathbf{a} + 2\mathbf{b}$. Draw $\mathbf{a}$, $\mathbf{b}$ and $\mathbf{a} + \mathbf{b}$ tip to tail. *(Answers: $(1, 1)$; $(3, -7)$; $(4, -1)$.)*
2. **Length and distance.** Find (a) $\lVert (8, -15) \rVert$, (b) $\lVert (1, 2, -2) \rVert$, (c) the unit vector in the direction of $(1, 2, -2)$, (d) the distance between $(3, 0, 1)$ and $(1, 2, 2)$. *(Answers: 17; 3; $(\frac{1}{3}, \frac{2}{3}, -\frac{2}{3})$; 3.)*
3. **Dot products and signs.** Find each dot product and say whether the angle is less than, equal to or more than $90^\circ$: (a) $(4, 1) \cdot (2, -3)$, (b) $(1, 2) \cdot (-6, 3)$, (c) $(0, 5) \cdot (7, -1)$. *(Answers: 5, less; 0, equal; $-5$, more.)*
4. **Finding an angle.** Find the angle between $(1, 1)$ and $(0, 3)$. *(Answer: $\cos\theta = \frac{3}{3\sqrt{2}} \approx 0.707$, so $45^\circ$.)*
5. **Matrix sizes.** $A$ is $3 \times 2$, $B$ is $2 \times 2$ and $C$ is $2 \times 3$. Which of $AB$, $BA$, $AC$, $CA$, $BC$ and $CB$ are defined, and what are their sizes? *(Answers: $AB$ is $3 \times 2$, $AC$ is $3 \times 3$, $CA$ is $2 \times 2$, $BC$ is $2 \times 3$; $BA$ and $CB$ are not defined.)*
6. **Order matters.** For $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$ and $B = \begin{bmatrix} 3 & 0 \\ 1 & 4 \end{bmatrix}$, compute $AB$ and $BA$. *(Answers: $\begin{bmatrix} 4 & 4 \\ 2 & 8 \end{bmatrix}$ and $\begin{bmatrix} 3 & 3 \\ 1 & 9 \end{bmatrix}$.)*
7. **What does it do?** Apply $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ to $(3, 1)$ and to $(1, 2)$. Draw each vector before and after, and describe the effect in one sentence. *(Answers: $(1, 3)$ and $(2, 1)$; it swaps the components, a reflection across the line $y = x$.)*

## 5. Laboratory exercises (Python)

1. In the Lesson 4.1 cell **Unit vectors and distance**, check your seatwork answers for the unit vector of $(1, 2, -2)$ and the distance between $(3, 0, 1)$ and $(1, 2, 2)$.
2. In the Lesson 4.1 cell **Drawing vectors**, draw $\mathbf{a} = (2, -3)$, $\mathbf{b} = (-1, 4)$ and $\mathbf{a} + \mathbf{b}$. Change the axis limits so that all three arrows are visible.
3. In the Lesson 4.2 cell **Finding an angle**, find the angle between $(1, 1)$ and $(0, 3)$, and compare it with your seatwork.
4. In the Lesson 4.3 cell **What a matrix does to a vector**, use $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ and confirm your drawings.
5. In the Lesson 4.3 cell **AB is not BA**, enter the two seatwork matrices and compare all three outputs. Which one is not a matrix product?
6. Complete all three **Your turn** exercises (Lessons 4.1, 4.2 and 4.3) and take a screenshot of each ✓ message as proof of completion.
7. *(Optional)* Open `week04-vectors-and-matrices.ipynb` in Jupyter and run every cell.
