# Week 5 OpenLearning pack

Copy-ready material for entering Week 5 into OpenLearning by hand. The same content runs on the course website in `weeks/week-05/`.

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
| Week 5 Overview | `index.html` | Text, checklist |
| 5.1 Systems of linear equations | `lesson-5-1.html` | Video (your recording), text with the line graphs, quiz widget for the check |
| 5.2 Determinants | `lesson-5-2.html` | Video, text with the area diagrams, quiz widget |
| 5.3 Matrix inverses | `lesson-5-3.html` | Video, text, quiz widget |
| 5.4 Eigenvalues and eigenvectors | `lesson-5-4.html` | Video, text with the diagrams, quiz widget, link to the lesson page or the `.ipynb` |
| Week 5 Practice Quiz | `quiz.html` | Quiz widget |

Keep the lesson order on every page: **Discussion (video first, then the notes) → Check your understanding → Python tutorial**.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`. Matrices use `\begin{bmatrix} ... \end{bmatrix}`, with `&` between columns and `\\` between rows. Determinants use `vmatrix` in the same way, and systems of equations use `aligned`.

Diagrams: on the website they are drawn in the page. For OpenLearning, take a screenshot of each figure (or of the matching slide in `slides/`) and upload it as an image.

Python: the in-page Python cells need the website. In OpenLearning, link to the lesson page, or attach `lab/week05-systems-inverses-eigenvalues.ipynb` for students who use Jupyter.

---

## 2. Practice quiz (12 items)

**Q1.** Solve $2x + 3y = 12$, $x - y = 1$. What is $y$? *(Numeric)*
- ✅ **2**

*Feedback:* From the second equation, $x = 1 + y$. Then $2 + 2y + 3y = 12$, so $y = 2$ and $x = 3$.

**Q2.** Elimination turns the augmented matrix of a system in $x$ and $y$ into $\begin{bmatrix} 1 & 2 & 3 \\ 0 & 0 & 5 \end{bmatrix}$. How many solutions does the system have? *(Multiple choice)*
- A. exactly one
- ✅ B. none
- C. exactly two
- D. infinitely many

*Feedback:* The second row says $0 = 5$, which is never true.

**Q3.** Elimination leaves $x + y + z = 4$, $y + 2z = 5$ and $3z = 6$. What is $x$? *(Numeric)*
- ✅ **1**

*Feedback:* $z = 2$, then $y = 5 - 4 = 1$, then $x = 4 - 1 - 2 = 1$.

**Q4.** What is $\begin{vmatrix} 6 & -2 \\ 4 & 3 \end{vmatrix}$? *(Numeric)*
- ✅ **26**

*Feedback:* $(6)(3) - (-2)(4) = 18 + 8 = 26$.

**Q5.** A shape has area 2. What is its area after you apply $\begin{bmatrix} 1 & 4 \\ 2 & 3 \end{bmatrix}$? *(Numeric)*
- ✅ **10**

*Feedback:* The determinant is $3 - 8 = -5$. Areas are multiplied by $|-5| = 5$, and the minus sign means that the shape is flipped. $5 \times 2 = 10$.

**Q6.** For which $k$ does $\begin{bmatrix} 2 & k \\ 3 & 9 \end{bmatrix}$ have no inverse? *(Numeric)*
- ✅ **6**

*Feedback:* $18 - 3k = 0$ gives $k = 6$.

**Q7.** Find the inverse of $\begin{bmatrix} 3 & 5 \\ 1 & 2 \end{bmatrix}$. What is its entry in row 1, column 2? *(Numeric)*
- ✅ **-5**

*Feedback:* The determinant is 1, so the inverse is $\begin{bmatrix} 2 & -5 \\ -1 & 3 \end{bmatrix}$.

**Q8.** $A^{-1} = \begin{bmatrix} 2 & -5 \\ -1 & 3 \end{bmatrix}$. What is the solution of $A\mathbf{x} = \begin{bmatrix} 4 \\ 1 \end{bmatrix}$? *(Multiple choice)*
- ✅ A. $(3, -1)$
- B. $(13, 3)$
- C. $(8, 3)$
- D. $(-1, 3)$

*Feedback:* $A^{-1}\mathbf{b} = (8 - 5, \; -4 + 3) = (3, -1)$.

**Q9.** $A$ and $B$ are invertible matrices of the same size. Which statement is **not** true in general? *(Multiple choice)*
- A. $\det(AB) = (\det A)(\det B)$
- B. $(AB)^{-1} = B^{-1}A^{-1}$
- C. $(A^{-1})^{-1} = A$
- ✅ D. $(A + B)^{-1} = A^{-1} + B^{-1}$

*Feedback:* There is no such rule for sums. With $A = B = I$, the left side is $\frac{1}{2}I$ and the right side is $2I$. The other three are theorems.

**Q10.** $(1, 1)$ is an eigenvector of $\begin{bmatrix} 1 & 3 \\ 2 & 2 \end{bmatrix}$. What is its eigenvalue? *(Numeric)*
- ✅ **4**

*Feedback:* $A(1, 1) = (4, 4) = 4(1, 1)$.

**Q11.** $\mathbf{v}$ is an eigenvector of $A$ with eigenvalue $\frac{1}{2}$. What does $A$ do to $\mathbf{v}$? *(Multiple choice)*
- A. turns it by half a turn
- B. makes it twice as long
- ✅ C. makes it half as long and keeps its direction
- D. nothing

*Feedback:* $A\mathbf{v} = \frac{1}{2}\mathbf{v}$: the same direction and half the length.

**Q12.** What is the **smaller** eigenvalue of $\begin{bmatrix} 6 & 2 \\ 2 & 3 \end{bmatrix}$? *(Numeric)*
- ✅ **2**

*Feedback:* $\lambda^2 - 9\lambda + 14 = (\lambda - 7)(\lambda - 2)$, so the eigenvalues are 7 and 2.

---

## 3. Lesson checks

### Lesson 5.1 check

1. Solve $x + y = 10$, $x - y = 4$. What is $x$? *(Numeric)* ✅ **7**
2. Which pair is the solution of $2x + y = 7$, $x - y = 2$? *(MC)* A. $(2, 3)$ · B. $(4, 2)$ · ✅ C. $(3, 1)$ · D. $(1, 5)$
3. Which matrix equation is the system $3x - y = 4$, $2y + x = 5$? *(MC)* A. $\begin{bmatrix} 3 & -1 \\ 2 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 4 \\ 5 \end{bmatrix}$ · ✅ B. $\begin{bmatrix} 3 & -1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 4 \\ 5 \end{bmatrix}$ · C. $\begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 4 \\ 5 \end{bmatrix}$
4. Start with $\begin{bmatrix} 1 & 3 & 5 \\ 2 & 4 & 6 \end{bmatrix}$ and subtract 2 times row 1 from row 2. What is the **middle** entry of the new row 2? *(Numeric)* ✅ **-2**
5. Match each system with its number of solutions. *(Matching)*

| Item | ✅ Answer |
|---|---|
| $x + y = 3, \; x - y = 1$ | exactly one |
| $x + y = 3, \; 2x + 2y = 6$ | infinitely many |
| $x + y = 3, \; x + y = 5$ | no solution |

6. Elimination leaves $x + y + z = 9$, $y - z = 1$ and $2z = 6$. What is $x$? *(Numeric)* ✅ **2**
7. Two adult tickets and one child ticket cost ₱250. One adult ticket and one child ticket cost ₱150. How much is a **child** ticket, in pesos? *(Numeric)* ✅ **50**

### Lesson 5.2 check

1. What is $\begin{vmatrix} 5 & 2 \\ 3 & 4 \end{vmatrix}$? *(Numeric)* ✅ **14**
2. Which matrix has determinant 0? *(MC)* A. $\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$ · B. $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ · C. $\begin{bmatrix} 2 & 3 \\ 4 & 5 \end{bmatrix}$ · ✅ D. $\begin{bmatrix} 2 & 3 \\ 4 & 6 \end{bmatrix}$
3. A triangle has area 3. What is its area after you apply $\begin{bmatrix} 2 & 1 \\ 0 & 4 \end{bmatrix}$? *(Numeric)* ✅ **24**
4. What is $\begin{vmatrix} 2 & 0 & 1 \\ 1 & 3 & 0 \\ 0 & 1 & 1 \end{vmatrix}$? *(Numeric)* ✅ **7**
5. $\det A = 4$ and $\det B = -3$. What is $\det(AB)$? *(Numeric)* ✅ **-12**
6. $A$ is a $2 \times 2$ matrix with $\det A = 5$. What is $\det(2A)$? *(MC)* A. $10$ · ✅ B. $20$ · C. $25$ · D. $7$
7. For which $k$ does the system $kx + 4y = 1$, $3x + 6y = 2$ **not** have exactly one solution? *(Numeric)* ✅ **2**

### Lesson 5.3 check

1. Find the inverse of $\begin{bmatrix} 4 & 1 \\ 7 & 2 \end{bmatrix}$. What is its entry in row 2, column 1? *(Numeric)* ✅ **-7**
2. Which matrix has **no** inverse? *(MC)* A. $\begin{bmatrix} 1 & 0 \\ 0 & 5 \end{bmatrix}$ · ✅ B. $\begin{bmatrix} 3 & 6 \\ 1 & 2 \end{bmatrix}$ · C. $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ · D. $\begin{bmatrix} 3 & 6 \\ 2 & 1 \end{bmatrix}$
3. What is the entry in row 2, column 2 of the inverse of $\begin{bmatrix} 2 & 0 \\ 0 & 5 \end{bmatrix}$? Give a decimal. *(Numeric)* ✅ **0.2**
4. You know that $A^{-1} = \begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$. What is $x$ in the solution $(x, y)$ of $A\mathbf{x} = \begin{bmatrix} 4 \\ 1 \end{bmatrix}$? *(Numeric)* ✅ **6**
5. $A$ and $B$ are invertible. Which expression equals $(AB)^{-1}$? *(MC)* A. $A^{-1}B^{-1}$ · B. $BA$ · ✅ C. $B^{-1}A^{-1}$ · D. $(BA)^{-1}$
6. $\det A = 4$. What is $\det(A^{-1})$? Give a decimal. *(Numeric)* ✅ **0.25**
7. $A$ is invertible and $AX = B$. What is $X$? *(MC)* ✅ A. $A^{-1}B$ · B. $BA^{-1}$ · C. $B - A$ · D. $AB^{-1}$

### Lesson 5.4 check

1. $\mathbf{v} = (2, 1)$ is an eigenvector of $\begin{bmatrix} 5 & -2 \\ 1 & 2 \end{bmatrix}$. What is its eigenvalue? *(Numeric)* ✅ **4**
2. Which vector is an eigenvector of $\begin{bmatrix} 2 & 0 \\ 0 & 5 \end{bmatrix}$? *(MC)* A. $(1, 1)$ · B. $(2, 5)$ · C. $(0, 0)$ · ✅ D. $(0, 3)$
3. Match each eigenvalue with what happens to its eigenvector. *(Matching)*

| Item | ✅ Answer |
|---|---|
| $\lambda = 3$ | becomes 3 times as long |
| $\lambda = 1$ | stays the same |
| $\lambda = \frac{1}{2}$ | becomes half as long |
| $\lambda = -1$ | points the opposite way |
| $\lambda = 0$ | becomes the zero vector |

4. $\mathbf{v} = (3, 1)$ is an eigenvector of $A$ with eigenvalue $-2$. What is the **first** component of $A\mathbf{v}$? *(Numeric)* ✅ **-6**
5. What is the **larger** eigenvalue of $\begin{bmatrix} 1 & 2 \\ 4 & 3 \end{bmatrix}$? *(Numeric)* ✅ **5**
6. A $2 \times 2$ matrix has the eigenvalues 3 and 4. What is its determinant? *(Numeric)* ✅ **12**
7. Why does a rotation by $90^\circ$ have no real eigenvectors? *(MC)* A. Its determinant is 0. · B. It makes every vector longer. · ✅ C. It turns every nonzero vector to a new direction. · D. It has no inverse.

---

## 4. Seatwork prompts

1. **Two unknowns.** Solve by elimination and check your answer: (a) $x + 3y = 9$, $2x - y = 4$; (b) $3x + 2y = 7$, $x + y = 3$. *(Answers: $(3, 2)$; $(1, 2)$.)*
2. **Three unknowns.** Write the augmented matrix of $x + y + z = 4$, $x + 2y + 3z = 9$, $2x + y - z = 1$ and solve the system. *(Answer: $(1, 1, 2)$.)*
3. **How many solutions?** Without solving completely, say how many solutions each system has: (a) $x - 2y = 3$, $2x - 4y = 6$; (b) $x - 2y = 3$, $2x - 4y = 5$; (c) $x - 2y = 3$, $2x + 4y = 6$. *(Answers: infinitely many; none; exactly one.)*
4. **From words to a system.** A class sells 30 tickets, some at ₱40 and some at ₱60, and collects ₱1,400. How many tickets of each kind were sold? *(Answer: 20 at ₱40 and 10 at ₱60.)*
5. **Determinants.** Find (a) $\begin{vmatrix} 7 & 3 \\ 2 & 1 \end{vmatrix}$, (b) $\begin{vmatrix} -2 & 5 \\ 4 & -10 \end{vmatrix}$, (c) $\begin{vmatrix} 1 & 0 & 2 \\ 3 & 1 & 0 \\ 0 & 4 & 1 \end{vmatrix}$. Which of these matrices has no inverse? *(Answers: 1; 0; 25; the matrix in (b).)*
6. **Area.** Draw the unit square and its image under $\begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}$. Find the area of the image from the determinant, then check it by cutting up a rectangle. *(Answer: 5. The $3 \times 4$ rectangle has area 12, and the parts outside have total area 7.)*
7. **Inverses.** Find the inverse of (a) $\begin{bmatrix} 5 & 2 \\ 7 & 3 \end{bmatrix}$ with the formula and (b) $\begin{bmatrix} 1 & 3 \\ 2 & 7 \end{bmatrix}$ by row operations. Check each one by multiplying. *(Answers: $\begin{bmatrix} 3 & -2 \\ -7 & 5 \end{bmatrix}$; $\begin{bmatrix} 7 & -3 \\ -2 & 1 \end{bmatrix}$.)*
8. **Solving with an inverse.** Use your answer to 7(a) to solve $5x + 2y = 1$, $7x + 3y = 2$. *(Answer: $(-1, 3)$.)*
9. **A short proof.** Suppose $A$ is invertible and $AB = AC$. Show that $B = C$. Then explain in one sentence why this can fail when $\det A = 0$. *(Answer: multiply both sides on the left by $A^{-1}$: $A^{-1}AB = A^{-1}AC$, so $B = C$. When $\det A = 0$ there is no $A^{-1}$ to multiply by.)*
10. **Eigenvectors.** For $A = \begin{bmatrix} 3 & 1 \\ 2 & 2 \end{bmatrix}$, test $(1, 1)$, $(1, -2)$ and $(2, 1)$. Give the eigenvalue when there is one, and explain its meaning in your own words. *(Answers: eigenvalue 4; eigenvalue 1; not an eigenvector, because $A(2, 1) = (7, 6)$. The first direction becomes 4 times as long, and the second does not change.)*
11. **Finding eigenvalues.** Find the eigenvalues of $\begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$ and check them with the sum and the product. *(Answer: 6 and 1; the sum is $7 = 5 + 2$ and the product is $6 = 10 - 4$.)*

## 5. Laboratory exercises (Python)

1. In the Lesson 5.1 cell **Solving a system**, check your seatwork answers for **Two unknowns** and **From words to a system**.
2. In the Lesson 5.1 cell **Three unknowns**, change the matrix and the row operations so that they solve the **Three unknowns** seatwork.
3. In the Lesson 5.1 cell **When there is no single answer**, enter systems (a) and (b) from **How many solutions?** What does each last row say? *(Answer: $0 = 0$, infinitely many; $0 = -1$, none.)*
4. In the Lesson 5.2 cell **Seeing the area**, draw the shape from the **Area** seatwork.
5. In the Lesson 5.2 cell **3 × 3 determinants**, check answer (c) of the **Determinants** seatwork.
6. In the Lesson 5.3 cell **The formula**, check both answers of the **Inverses** seatwork. Then try $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ and explain what happens. *(Answer: the function divides by 0, because the determinant is 0. NumPy shows `inf` entries, which are not a real answer.)*
7. In the Lesson 5.4 cell **Letting NumPy find them**, enter the matrix from **Finding eigenvalues** and compare. Are the two eigenvectors perpendicular? *(Answer: yes, because the matrix is symmetric.)*
8. In the Lesson 5.4 cell **Repeating a step**, start with 300 users on app Y and none on app X. Where do the numbers settle? *(Answer: still at 200 and 100.)*
9. Complete all four **Your turn** exercises (Lessons 5.1 to 5.4) and take a screenshot of each ✓ message as proof of completion.
10. *(Optional)* Open `week05-systems-inverses-eigenvalues.ipynb` in Jupyter and run every cell.
