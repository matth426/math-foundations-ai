# Week 9 OpenLearning pack: midterm exam

Copy-ready material for entering the 100-item midterm into OpenLearning by hand. The same items run on the course website in `weeks/week-09/midterm.html`.

**Contents**

1. [Setup](#1-setup)
2. [Answer key at a glance](#2-answer-key-at-a-glance)
3. [Part I: Identification (items 1 to 30)](#3-part-i-identification-items-1-to-30)
4. [Part II: Multiple choice (items 31 to 65)](#4-part-ii-multiple-choice-items-31-to-65)
5. [Part III: Computation (items 66 to 90)](#5-part-iii-computation-items-66-to-90)
6. [Part IV: Coding (items 91 to 100)](#6-part-iv-coding-items-91-to-100)

> Answers are marked with ✅. This file is in the public repository, so students can find it. Use these items for practice, and use different items for a graded exam.

---

## 1. Setup

| Part | Items | Points | Time | OpenLearning widget |
|---|---|---|---|---|
| I. Identification | 1 to 30 | 30 | 15 min | Quiz: short answer |
| II. Multiple choice | 31 to 65 | 35 | 45 min | Quiz: multiple choice |
| III. Computation | 66 to 90 | 25 | 70 min | Quiz: numeric or short answer |
| IV. Coding | 91 to 100 | 10 | 45 min | Text with a link to the exam page, plus a file upload for the finished code |

Leave 5 minutes for checking, for a total of 3 hours.

Equations: use OpenLearning's math/LaTeX option and paste the LaTeX shown between `$...$`.

Coding: OpenLearning does not run Python. Students can write the code on the website or in Jupyter and upload it. To score an item, run its test after the student's code. The item earns 1 point when all tests pass.

---

## 2. Answer key at a glance

**Part I. Identification**

| Item | Answer | Item | Answer | Item | Answer |
|---|---|---|---|---|---|
| 1 | NumPy | 11 | domain | 21 | eigenvector |
| 2 | variable | 12 | vertex | 22 | limit |
| 3 | empty set | 13 | norm | 23 | derivative |
| 4 | cardinality | 14 | unit vector | 24 | chain rule |
| 5 | power set | 15 | orthogonal | 25 | partial derivative |
| 6 | disjoint | 16 | cosine similarity | 26 | gradient |
| 7 | Venn diagram | 17 | transpose | 27 | critical point |
| 8 | proposition | 18 | identity matrix | 28 | saddle point |
| 9 | tautology | 19 | augmented matrix | 29 | Riemann sum |
| 10 | contrapositive | 20 | singular | 30 | antiderivative |

**Part II. Multiple choice**

| Item | Answer | Item | Answer | Item | Answer | Item | Answer | Item | Answer |
|---|---|---|---|---|---|---|---|---|---|
| 31 | B | 38 | D | 45 | D | 52 | B | 59 | A |
| 32 | C | 39 | B | 46 | B | 53 | D | 60 | C |
| 33 | A | 40 | C | 47 | A | 54 | B | 61 | D |
| 34 | D | 41 | A | 48 | C | 55 | A | 62 | A |
| 35 | B | 42 | D | 49 | D | 56 | C | 63 | C |
| 36 | C | 43 | B | 50 | A | 57 | D | 64 | B |
| 37 | A | 44 | C | 51 | C | 58 | B | 65 | D |

**Part III. Computation**

| Item | Answer | Item | Answer | Item | Answer | Item | Answer | Item | Answer |
|---|---|---|---|---|---|---|---|---|---|
| 66 | 27 | 71 | 48 | 76 | 23 | 81 | 5 | 86 | 10 |
| 67 | 63 | 72 | 2 | 77 | 6 | 82 | 5 | 87 | 17 |
| 68 | 11 | 73 | -3 | 78 | 4 | 83 | 3 | 88 | 2 |
| 69 | 4 | 74 | 7 | 79 | 10 | 84 | 16 | 89 | 18 |
| 70 | 3 | 75 | 0.96 | 80 | 21 | 85 | 20 | 90 | 36 |

**Part IV. Coding:** see the solutions and tests in the last section.

---

## 3. Part I: Identification (items 1 to 30)

*Directions:* Type the term that fits each description. Capital letters and plural forms do not matter.

**Q1.** The Python library that this course uses for arrays, vectors and matrices. *(Short answer, 1 point)*
- ✅ **NumPy**

*Feedback:* It is usually loaded with `import numpy as np`. Review Lesson 1.3.

**Q2.** A name that stores a value in Python, so that you can use the value again later. *(Short answer, 1 point)*
- ✅ **variable**

*Feedback:* For example, `x = 5` stores 5 in the variable `x`. Review Lesson 1.3.

**Q3.** The set that has no elements. *(Short answer, 1 point)*
- ✅ **empty set**
- Also accept: null set

*Feedback:* It is written $\emptyset$ or $\{\,\}$. Review Lesson 2.1.

**Q4.** The number of elements in a finite set. *(Short answer, 1 point)*
- ✅ **cardinality**

*Feedback:* The cardinality of $A$ is written $|A|$. Review Lesson 2.1.

**Q5.** The set of all subsets of a set $A$. *(Short answer, 1 point)*
- ✅ **power set**

*Feedback:* If $A$ has $n$ elements, its power set has $2^n$ elements. Review Lesson 2.1.

**Q6.** The word for two sets that have no element in common. *(Short answer, 1 point)*
- ✅ **disjoint**
- Also accept: disjoint set

*Feedback:* Two sets are disjoint when $A \cap B = \emptyset$. Review Lesson 2.2.

**Q7.** A drawing that shows sets as overlapping circles inside a rectangle. *(Short answer, 1 point)*
- ✅ **Venn diagram**

*Feedback:* The rectangle stands for the universal set. Review Lesson 2.2.

**Q8.** A statement that is either true or false, but not both. *(Short answer, 1 point)*
- ✅ **proposition**

*Feedback:* Questions and commands are not propositions. Review Lesson 2.3.

**Q9.** A compound statement that is true in every row of its truth table. *(Short answer, 1 point)*
- ✅ **tautology**

*Feedback:* For example, $p \lor \neg p$. A statement that is false in every row is a contradiction. Review Lesson 2.3.

**Q10.** The statement “if not $q$, then not $p$”, compared with “if $p$, then $q$”. *(Short answer, 1 point)*
- ✅ **contrapositive**

*Feedback:* A conditional and its contrapositive always have the same truth value. Review Lesson 2.3.

**Q11.** The set of all inputs that a function accepts. *(Short answer, 1 point)*
- ✅ **domain**

*Feedback:* The set of all outputs is the range. Review Lesson 3.3.

**Q12.** The turning point of a parabola. *(Short answer, 1 point)*
- ✅ **vertex**

*Feedback:* For $f(x) = ax^2 + bx + c$ it is at $x = -\frac{b}{2a}$. Review Lesson 3.3.

**Q13.** The length of a vector, written $\lVert \mathbf{v} \rVert$. *(Short answer, 1 point)*
- ✅ **norm**
- Also accept: norm of the vector, vector norm, magnitude, Euclidean norm

*Feedback:* It is the square root of the sum of the squared components. Review Lesson 4.1.

**Q14.** A vector whose length is exactly 1. *(Short answer, 1 point)*
- ✅ **unit vector**
- Also accept: unit

*Feedback:* Divide a nonzero vector by its norm to get one. Review Lesson 4.1.

**Q15.** The word for two nonzero vectors whose dot product is 0. *(Short answer, 1 point)*
- ✅ **orthogonal**
- Also accept: perpendicular, orthogonal vector, perpendicular vector

*Feedback:* The angle between them is $90^\circ$. Review Lesson 4.2.

**Q16.** A number that measures how alike the directions of two vectors are: their dot product divided by the product of their norms. *(Short answer, 1 point)*
- ✅ **cosine similarity**

*Feedback:* It is the cosine of the angle between the vectors, so it is between $-1$ and $1$. Review Lesson 4.2.

**Q17.** The operation that turns the rows of a matrix into columns. *(Short answer, 1 point)*
- ✅ **transpose**
- Also accept: transposition, transposing, matrix transpose

*Feedback:* The transpose of $A$ is written $A^T$. Review Lesson 4.3.

**Q18.** The square matrix with 1s on the main diagonal and 0s everywhere else. *(Short answer, 1 point)*
- ✅ **identity matrix**
- Also accept: identity

*Feedback:* Multiplying by it changes nothing: $AI = IA = A$. Review Lesson 4.3.

**Q19.** The matrix you get when you write the right-hand sides of a system next to its coefficients. *(Short answer, 1 point)*
- ✅ **augmented matrix**
- Also accept: augmented

*Feedback:* Elimination uses row operations on this matrix. Review Lesson 5.1.

**Q20.** The word for a square matrix that has no inverse. *(Short answer, 1 point)*
- ✅ **singular**
- Also accept: singular matrix, noninvertible, non-invertible, not invertible

*Feedback:* Its determinant is 0. Review Lesson 5.3.

**Q21.** A nonzero vector $\mathbf{v}$ with $A\mathbf{v} = \lambda\mathbf{v}$. Name the vector, not the number $\lambda$. *(Short answer, 1 point)*
- ✅ **eigenvector**

*Feedback:* The number $\lambda$ is the eigenvalue. Review Lesson 5.4.

**Q22.** The value that $f(x)$ gets close to when $x$ gets close to $a$. *(Short answer, 1 point)*
- ✅ **limit**

*Feedback:* It is written $\lim_{x \to a} f(x)$. It does not depend on the value of $f$ at $a$. Review Lesson 6.1.

**Q23.** The rate of change of a function at one point. It is the slope of the tangent line there. *(Short answer, 1 point)*
- ✅ **derivative**
- Also accept: instantaneous rate of change

*Feedback:* It is written $f^{\prime}(x)$. Review Lesson 6.2.

**Q24.** The rule for the derivative of a function inside another function. *(Short answer, 1 point)*
- ✅ **chain rule**

*Feedback:* The derivative of $f(g(x))$ is $f^{\prime}(g(x)) \cdot g^{\prime}(x)$. Review Lesson 6.4.

**Q25.** The derivative of a function of several variables with respect to one of them, with the others held constant. *(Short answer, 1 point)*
- ✅ **partial derivative**
- Also accept: partial

*Feedback:* For $f(x, y)$ they are written $\frac{\partial f}{\partial x}$ and $\frac{\partial f}{\partial y}$. Review Lesson 7.1.

**Q26.** The vector of all the partial derivatives of a function. *(Short answer, 1 point)*
- ✅ **gradient**
- Also accept: gradient vector

*Feedback:* It is written $\nabla f$. Review Lesson 7.2.

**Q27.** An input in the domain where the derivative is 0 or does not exist. *(Short answer, 1 point)*
- ✅ **critical point**
- Also accept: critical number, critical value

*Feedback:* Every local maximum or minimum inside the domain is at one of these. Review Lesson 7.3.

**Q28.** A critical point of $f(x, y)$ that is a minimum in one direction and a maximum in another. *(Short answer, 1 point)*
- ✅ **saddle point**
- Also accept: saddle

*Feedback:* For example, $x^2 - y^2$ has one at $(0, 0)$. Review Lesson 7.4.

**Q29.** A sum of the areas of rectangles that approximates the area under a curve. *(Short answer, 1 point)*
- ✅ **Riemann sum**
- Also accept: rectangle sum

*Feedback:* Left, right and midpoint sums are three examples. Review Lesson 8.1.

**Q30.** A function $F$ whose derivative is $f$. *(Short answer, 1 point)*
- ✅ **antiderivative**
- Also accept: anti-derivative, indefinite integral

*Feedback:* Two of them can differ only by a constant, so we write $F(x) + C$. Review Lesson 8.3.

---

## 4. Part II: Multiple choice (items 31 to 65)

*Directions:* Choose the one best answer.

**Q31.** Which description of a model in AI is the best one? *(Multiple choice, 1 point)*
- A. A list of all the data that was collected
- ✅ B. A function that takes inputs and returns a prediction
- C. A computer that is faster than the others
- D. A graph that shows the results of a test

*Feedback:* A model is a function: data goes in, and a prediction comes out. Review Lesson 1.2.

**Q32.** What is the value of `(2 + 3) * 4 ** 2` in Python? *(Multiple choice, 1 point)*
- A. 400
- B. 50
- ✅ C. 80
- D. 40

*Feedback:* Parentheses first, then the exponent, then the multiplication: $5 \cdot 16 = 80$. Review Lesson 1.3.

**Q33.** $A = \{1, 2, 3, 4, 5, 6\}$ and $B = \{4, 5, 6, 7, 8\}$. What is $A - B$? *(Multiple choice, 1 point)*
- ✅ A. $\{1, 2, 3\}$
- B. $\{7, 8\}$
- C. $\{4, 5, 6\}$
- D. $\{1, 2, 3, 7, 8\}$

*Feedback:* Keep the elements of $A$ that are not in $B$. Review Lesson 2.2.

**Q34.** Which statement is true? *(Multiple choice, 1 point)*
- A. $\{1\} \in \{1, 2, 3\}$
- B. $\{1, 2, 3\} \subset \{1, 2, 3\}$
- C. $4 \in \{1, 2, 3\}$
- ✅ D. $\{1, 2\} \subseteq \{1, 2, 3\}$

*Feedback:* Every element of $\{1, 2\}$ is in $\{1, 2, 3\}$. The set $\{1\}$ is a subset, not an element, and no set is a proper subset of itself. Review Lesson 2.1.

**Q35.** Which set is always equal to $(A \cup B)^{\prime}$? *(Multiple choice, 1 point)*
- A. $A^{\prime} \cup B^{\prime}$
- ✅ B. $A^{\prime} \cap B^{\prime}$
- C. $A \cap B$
- D. $(A \cap B)^{\prime}$

*Feedback:* This is one of De Morgan’s laws. An element outside the union is outside $A$ and also outside $B$. Review Lesson 2.2.

**Q36.** When is $p \rightarrow q$ false? *(Multiple choice, 1 point)*
- A. When $p$ is false and $q$ is true
- B. When both are false
- ✅ C. When $p$ is true and $q$ is false
- D. When both are true

*Feedback:* A conditional is false only when its promise is broken: the condition holds, but the result does not. Review Lesson 2.3.

**Q37.** “If the file is empty, then the program stops. The program did not stop. Therefore, the file is not empty.” What kind of argument is this? *(Multiple choice, 1 point)*
- ✅ A. Valid, by modus tollens
- B. Valid, by modus ponens
- C. Not valid, because it uses the converse
- D. Not valid, because it uses the inverse

*Feedback:* From $p \rightarrow q$ and $\neg q$ you may conclude $\neg p$. Review Lesson 2.3.

**Q38.** What is the converse of “If a number is divisible by 6, then it is even”? *(Multiple choice, 1 point)*
- A. If a number is not divisible by 6, then it is not even
- B. If a number is not even, then it is not divisible by 6
- C. A number is divisible by 6 and it is not even
- ✅ D. If a number is even, then it is divisible by 6

*Feedback:* The converse swaps the two parts. Here the converse is false: 4 is even, but it is not divisible by 6. Review Lesson 2.3.

**Q39.** What is the solution of $-3x + 4 < 10$? *(Multiple choice, 1 point)*
- A. $x < -2$
- ✅ B. $x > -2$
- C. $x > 2$
- D. $x < 2$

*Feedback:* Subtract 4 to get $-3x < 6$. Dividing by $-3$ reverses the sign, so $x > -2$. Review Lesson 3.1.

**Q40.** What is the solution of $x^2 - x - 6 > 0$? *(Multiple choice, 1 point)*
- A. $-2 < x < 3$
- B. $x > 3$ only
- ✅ C. $x < -2$ or $x > 3$
- D. $x < -3$ or $x > 2$

*Feedback:* The factors are $(x - 3)(x + 2)$. The product is positive outside the roots $-2$ and $3$. Review Lesson 3.1.

**Q41.** Which expression is equal to $\log_2 (8x)$ for $x > 0$? *(Multiple choice, 1 point)*
- ✅ A. $3 + \log_2 x$
- B. $8 \log_2 x$
- C. $3 \log_2 x$
- D. $8 + \log_2 x$

*Feedback:* The logarithm of a product is a sum: $\log_2 8 + \log_2 x = 3 + \log_2 x$. Review Lesson 3.2.

**Q42.** Which sum is equal to $1 + 4 + 9 + 16 + 25$? *(Multiple choice, 1 point)*
- A. $\sum_{i=1}^{5} 2i$
- B. $\sum_{i=1}^{25} i$
- C. $\sum_{i=1}^{4} i^2$
- ✅ D. $\sum_{i=1}^{5} i^2$

*Feedback:* The terms are the squares of 1, 2, 3, 4 and 5. Review Lesson 3.2.

**Q43.** What is the domain of $f(x) = \sqrt{x - 5}$? *(Multiple choice, 1 point)*
- A. $x > 5$
- ✅ B. $x \ge 5$
- C. $x \ge 0$
- D. $x \le 5$

*Feedback:* The number under the root cannot be negative, so $x - 5 \ge 0$. The input 5 is allowed because $\sqrt{0} = 0$. Review Lesson 3.3.

**Q44.** Which description fits the graph of $y = \left(\frac{1}{2}\right)^x$? *(Multiple choice, 1 point)*
- A. It rises from left to right and crosses the $x$-axis
- B. It is a parabola that opens down
- ✅ C. It falls from left to right and stays above the $x$-axis
- D. It is a line with slope $\frac{1}{2}$

*Feedback:* The base is between 0 and 1, so this is exponential decay. Its values are always positive. Review Lesson 3.3.

**Q45.** $\mathbf{a} \cdot \mathbf{b}$ is negative. What do you know about the angle between $\mathbf{a}$ and $\mathbf{b}$? *(Multiple choice, 1 point)*
- A. It is less than $90^\circ$
- B. It is exactly $90^\circ$
- C. It is $0^\circ$
- ✅ D. It is more than $90^\circ$

*Feedback:* The dot product has the same sign as the cosine of the angle, and the cosine is negative for angles larger than $90^\circ$. Review Lesson 4.2.

**Q46.** Which unit vector has the same direction as $(5, 12)$? *(Multiple choice, 1 point)*
- A. $\left(\frac{5}{17}, \frac{12}{17}\right)$
- ✅ B. $\left(\frac{5}{13}, \frac{12}{13}\right)$
- C. $(1, 1)$
- D. $\left(\frac{12}{13}, \frac{5}{13}\right)$

*Feedback:* The norm is $\sqrt{25 + 144} = 13$. Divide each component by 13. Review Lesson 4.1.

**Q47.** $A$ is a $2 \times 3$ matrix and $B$ is a $3 \times 4$ matrix. What is the size of $AB$? *(Multiple choice, 1 point)*
- ✅ A. $2 \times 4$
- B. $3 \times 3$
- C. $4 \times 2$
- D. $AB$ is not defined

*Feedback:* The inner sizes match (3 and 3), and the outer sizes give the size of the product. Review Lesson 4.4.

**Q48.** Which matrix sends every vector $(x, y)$ to $(x, -y)$? *(Multiple choice, 1 point)*
- A. $\begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}$
- B. $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$
- ✅ C. $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$
- D. $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$

*Feedback:* The columns are the images of $(1, 0)$ and $(0, 1)$, which are $(1, 0)$ and $(0, -1)$. This is a reflection across the $x$-axis. Review Lesson 4.4.

**Q49.** Which matrix is symmetric? *(Multiple choice, 1 point)*
- A. $\begin{bmatrix} 1 & 4 \\ -4 & 2 \end{bmatrix}$
- B. $\begin{bmatrix} 0 & 1 \\ 2 & 0 \end{bmatrix}$
- C. $\begin{bmatrix} 1 & 2 \\ 3 & 1 \end{bmatrix}$
- ✅ D. $\begin{bmatrix} 1 & 4 \\ 4 & 2 \end{bmatrix}$

*Feedback:* A symmetric matrix is equal to its transpose, so the entries mirror each other across the main diagonal. Review Lesson 4.3.

**Q50.** During elimination you get a row that says $0x + 0y = 5$. How many solutions does the system have? *(Multiple choice, 1 point)*
- ✅ A. None
- B. Exactly one
- C. Exactly two
- D. Infinitely many

*Feedback:* No values of $x$ and $y$ can make $0 = 5$. Review Lesson 5.1.

**Q51.** $A$ is a square matrix and $\det A = 0$. What do you know about the system $A\mathbf{x} = \mathbf{b}$? *(Multiple choice, 1 point)*
- A. It has exactly one solution
- B. It always has no solution
- ✅ C. It has no solution or infinitely many
- D. It has exactly two solutions

*Feedback:* There is exactly one solution only when the determinant is not 0. Review Lesson 5.2.

**Q52.** You swap two rows of a square matrix. What happens to its determinant? *(Multiple choice, 1 point)*
- A. It stays the same
- ✅ B. It changes its sign
- C. It becomes 0
- D. It doubles

*Feedback:* Each swap multiplies the determinant by $-1$. Review Lesson 5.2.

**Q53.** $A$ and $B$ are invertible matrices of the same size. What is $(AB)^{-1}$? *(Multiple choice, 1 point)*
- A. $A^{-1}B^{-1}$
- B. $BA$
- C. $\frac{1}{AB}$
- ✅ D. $B^{-1}A^{-1}$

*Feedback:* The order reverses: to undo two steps, undo the last one first. Review Lesson 5.3.

**Q54.** $\mathbf{v}$ is an eigenvector of $A$ with eigenvalue $-1$. What does $A$ do to $\mathbf{v}$? *(Multiple choice, 1 point)*
- A. It turns $\mathbf{v}$ by $90^\circ$
- ✅ B. It reverses $\mathbf{v}$ and keeps its length
- C. It sends $\mathbf{v}$ to the zero vector
- D. It leaves $\mathbf{v}$ unchanged

*Feedback:* $A\mathbf{v} = -\mathbf{v}$, which has the same length and points the opposite way. Review Lesson 5.4.

**Q55.** $f(3) = 7$, $\lim_{x \to 3^-} f(x) = 5$ and $\lim_{x \to 3^+} f(x) = 5$. What is $\lim_{x \to 3} f(x)$? *(Multiple choice, 1 point)*
- ✅ A. 5
- B. 7
- C. 6
- D. It does not exist

*Feedback:* Both sides agree on 5. The value of $f$ at 3 does not matter for the limit. Review Lesson 6.1.

**Q56.** What is $\lim_{x \to \infty} \frac{1}{1 + e^{-x}}$? *(Multiple choice, 1 point)*
- A. 0
- B. $\frac{1}{2}$
- ✅ C. 1
- D. $\infty$

*Feedback:* As $x$ grows, $e^{-x}$ goes to 0, so the sigmoid function goes to $\frac{1}{1 + 0} = 1$. Review Lesson 6.1.

**Q57.** What is the derivative of $x^2 \ln x$ for $x > 0$? *(Multiple choice, 1 point)*
- A. $2$
- B. $2x \ln x$
- C. $2x + \frac{1}{x}$
- ✅ D. $2x \ln x + x$

*Feedback:* Use the product rule: $2x \cdot \ln x + x^2 \cdot \frac{1}{x} = 2x \ln x + x$. Review Lesson 6.3.

**Q58.** What is the derivative of $(3x + 1)^5$? *(Multiple choice, 1 point)*
- A. $5(3x + 1)^4$
- ✅ B. $15(3x + 1)^4$
- C. $15x^4$
- D. $3(3x + 1)^5$

*Feedback:* The outside gives $5(3x + 1)^4$, and the inside gives a factor of 3. Review Lesson 6.4.

**Q59.** What is the derivative of $\frac{e^x}{x}$? *(Multiple choice, 1 point)*
- ✅ A. $\frac{e^x (x - 1)}{x^2}$
- B. $e^x$
- C. $\frac{e^x (1 - x)}{x^2}$
- D. $\frac{e^x}{x^2}$

*Feedback:* Use the quotient rule: $\frac{e^x \cdot x - e^x \cdot 1}{x^2}$. Review Lesson 6.3.

**Q60.** $f(x, y) = x^3 y^2$. What is $\frac{\partial f}{\partial y}$? *(Multiple choice, 1 point)*
- A. $3x^2 y^2$
- B. $6x^2 y$
- ✅ C. $2x^3 y$
- D. $2y$

*Feedback:* Treat $x^3$ as a constant and differentiate $y^2$. Review Lesson 7.1.

**Q61.** You are at a point where $\nabla f$ is not zero. In which direction does $f$ rise fastest? *(Multiple choice, 1 point)*
- A. Opposite to $\nabla f$
- B. Perpendicular to $\nabla f$
- C. Along the level curve
- ✅ D. In the direction of $\nabla f$

*Feedback:* The gradient points in the direction of steepest increase. Along the level curve, $f$ does not change. Review Lesson 7.2.

**Q62.** $f^{\prime}(c) = 0$ and $f^{\prime\prime}(c) > 0$. What does $f$ have at $c$? *(Multiple choice, 1 point)*
- ✅ A. A local minimum
- B. A local maximum
- C. A saddle point
- D. No derivative

*Feedback:* The slope is zero and increasing, so the graph falls before $c$ and rises after it. Review Lesson 7.3.

**Q63.** What is $\int (6x^2 + 4x)\,dx$? *(Multiple choice, 1 point)*
- A. $12x + 4 + C$
- B. $6x^3 + 4x^2 + C$
- ✅ C. $2x^3 + 2x^2 + C$
- D. $3x^3 + 2x^2 + C$

*Feedback:* Raise each power by 1 and divide by the new power: $\frac{6x^3}{3} + \frac{4x^2}{2} + C$. Review Lesson 8.3.

**Q64.** $f$ is positive and decreasing from $a$ to $b$. Which statement about the left sum $L_n$ and the right sum $R_n$ is true? *(Multiple choice, 1 point)*
- A. Both are too small
- ✅ B. $L_n$ is too large and $R_n$ is too small
- C. $L_n$ is too small and $R_n$ is too large
- D. Both are exact

*Feedback:* In each strip, a decreasing function is highest at the left end and lowest at the right end. Review Lesson 8.1.

**Q65.** $v(t)$ is the velocity of a robot along a line. What does $\int_0^2 v(t)\,dt$ give? *(Multiple choice, 1 point)*
- A. Its speed at time 2
- B. Its highest velocity between 0 and 2
- C. Its acceleration at time 2
- ✅ D. Its change of position from time 0 to time 2

*Feedback:* The integral of a rate of change is the net change. Review Lesson 8.4.

---

## 5. Part III: Computation (items 66 to 90)

*Directions:* Work each one on paper, then type the final answer. Minus signs, decimals and fractions such as 3/4 are fine. No calculator is needed.

**Q66.** $|A| = 18$, $|B| = 15$ and $|A \cap B| = 6$. What is $|A \cup B|$? *(Numeric, 1 point)*
- ✅ **27**

*Feedback:* $18 + 15 - 6 = 27$. Subtract the overlap because it was counted twice. Review Lesson 2.2.

**Q67.** How many **proper** subsets does a set with 6 elements have? *(Numeric, 1 point)*
- ✅ **63**

*Feedback:* There are $2^6 = 64$ subsets. All of them are proper except the set itself. Review Lesson 2.1.

**Q68.** Solve $4(x - 3) = 2x + 10$. What is $x$? *(Numeric, 1 point)*
- ✅ **11**

*Feedback:* $4x - 12 = 2x + 10$, so $2x = 22$ and $x = 11$. Review Lesson 3.1.

**Q69.** What is the **positive** solution of $2x^2 - 5x - 12 = 0$? *(Numeric, 1 point)*
- ✅ **4**

*Feedback:* $x = \frac{5 \pm \sqrt{25 + 96}}{4} = \frac{5 \pm 11}{4}$, so $x = 4$ or $x = -1.5$. Review Lesson 3.1.

**Q70.** What is $\log_3 54 - \log_3 2$? *(Numeric, 1 point)*
- ✅ **3**

*Feedback:* $\log_3 \frac{54}{2} = \log_3 27 = 3$. Review Lesson 3.2.

**Q71.** What is $\sum_{k=1}^{6} (2k + 1)$? *(Numeric, 1 point)*
- ✅ **48**

*Feedback:* $3 + 5 + 7 + 9 + 11 + 13 = 48$. Review Lesson 3.2.

**Q72.** What is the smallest value of $f(x) = x^2 - 6x + 11$? *(Numeric, 1 point)*
- ✅ **2**

*Feedback:* The vertex is at $x = \frac{6}{2} = 3$, and $f(3) = 9 - 18 + 11 = 2$. Review Lesson 3.3.

**Q73.** What is $(2, -1, 3) \cdot (4, 5, -2)$? *(Numeric, 1 point)*
- ✅ **-3**

*Feedback:* $8 - 5 - 6 = -3$. Review Lesson 4.2.

**Q74.** What is the distance between $(1, 2, 3)$ and $(3, 5, 9)$? *(Numeric, 1 point)*
- ✅ **7**

*Feedback:* The difference is $(2, 3, 6)$, and $\sqrt{4 + 9 + 36} = \sqrt{49} = 7$. Review Lesson 4.1.

**Q75.** What is the cosine similarity of $(3, 4)$ and $(4, 3)$? Give a decimal. *(Numeric, 1 point)*
- ✅ **0.96**

*Feedback:* $\frac{12 + 12}{5 \cdot 5} = \frac{24}{25} = 0.96$. Review Lesson 4.2.

**Q76.** Compute $\begin{bmatrix} 2 & -1 \\ 3 & 4 \end{bmatrix} \begin{bmatrix} 5 \\ 2 \end{bmatrix}$. What is the **second** component of the answer? *(Numeric, 1 point)*
- ✅ **23**

*Feedback:* Use the second row: $3 \cdot 5 + 4 \cdot 2 = 23$. Review Lesson 4.4.

**Q77.** Compute $\begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix} \begin{bmatrix} 1 & 4 \\ 5 & -2 \end{bmatrix}$. What is the entry in row 1, column 2 of the answer? *(Numeric, 1 point)*
- ✅ **6**

*Feedback:* Row 1 times column 2: $2 \cdot 4 + 1 \cdot (-2) = 6$. Review Lesson 4.4.

**Q78.** Solve the system $3x + 2y = 16$, $x - y = 2$. What is $x$? *(Numeric, 1 point)*
- ✅ **4**

*Feedback:* From the second equation, $x = y + 2$. Then $3y + 6 + 2y = 16$, so $y = 2$ and $x = 4$. Review Lesson 5.1.

**Q79.** What is $\det \begin{bmatrix} 4 & 7 \\ 2 & 6 \end{bmatrix}$? *(Numeric, 1 point)*
- ✅ **10**

*Feedback:* $4 \cdot 6 - 7 \cdot 2 = 24 - 14 = 10$. Review Lesson 5.2.

**Q80.** What is $\det \begin{bmatrix} 2 & 0 & 1 \\ 1 & 3 & 2 \\ 0 & 1 & 4 \end{bmatrix}$? *(Numeric, 1 point)*
- ✅ **21**

*Feedback:* Along the first row: $2(3 \cdot 4 - 2 \cdot 1) - 0 + 1(1 \cdot 1 - 3 \cdot 0) = 20 + 1 = 21$. Review Lesson 5.2.

**Q81.** What is the **larger** eigenvalue of $\begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$? *(Numeric, 1 point)*
- ✅ **5**

*Feedback:* $(4 - \lambda)(3 - \lambda) - 2 = \lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2)$, so the eigenvalues are 5 and 2. Review Lesson 5.4.

**Q82.** What is $\lim_{x \to 2} \frac{x^2 + x - 6}{x - 2}$? *(Numeric, 1 point)*
- ✅ **5**

*Feedback:* $\frac{(x - 2)(x + 3)}{x - 2} = x + 3$, which goes to 5. Review Lesson 6.1.

**Q83.** $f(x) = x^3 - 4x^2 + 5$. What is $f^{\prime}(3)$? *(Numeric, 1 point)*
- ✅ **3**

*Feedback:* $f^{\prime}(x) = 3x^2 - 8x$, and $f^{\prime}(3) = 27 - 24 = 3$. Review Lesson 6.3.

**Q84.** A model has the error $E(w) = (2w - 10)^2$. What is $E^{\prime}(7)$? *(Numeric, 1 point)*
- ✅ **16**

*Feedback:* By the chain rule, $E^{\prime}(w) = 2(2w - 10) \cdot 2 = 4(2w - 10)$, and $E^{\prime}(7) = 4 \cdot 4 = 16$. Review Lesson 6.4.

**Q85.** $f(x, y) = x^2 y + 3y^2$. What is $\frac{\partial f}{\partial x}$ at $(2, 5)$? *(Numeric, 1 point)*
- ✅ **20**

*Feedback:* $\frac{\partial f}{\partial x} = 2xy$, and $2 \cdot 2 \cdot 5 = 20$. Review Lesson 7.1.

**Q86.** $f(x, y) = x^2 + 2y^2$. What is the largest rate of increase of $f$ at $(3, 2)$? *(Numeric, 1 point)*
- ✅ **10**

*Feedback:* $\nabla f = (2x, 4y) = (6, 8)$. The largest rate is its length, $\sqrt{36 + 64} = 10$. Review Lesson 7.2.

**Q87.** $f(x) = x^3 - 12x + 1$ has one local maximum. What is the **value of $f$** there? *(Numeric, 1 point)*
- ✅ **17**

*Feedback:* $f^{\prime}(x) = 3x^2 - 12 = 0$ at $x = \pm 2$. Since $f^{\prime\prime}(-2) = -12 < 0$, the maximum is at $-2$, and $f(-2) = -8 + 24 + 1 = 17$. Review Lesson 7.3.

**Q88.** What is the smallest value of $f(x, y) = x^2 + y^2 - 4x + 6y + 15$? *(Numeric, 1 point)*
- ✅ **2**

*Feedback:* $\nabla f = (2x - 4, 2y + 6)$ is zero at $(2, -3)$, and $f(2, -3) = 4 + 9 - 8 - 18 + 15 = 2$. Review Lesson 7.4.

**Q89.** What is $\int_1^3 (3x^2 - 2x)\,dx$? *(Numeric, 1 point)*
- ✅ **18**

*Feedback:* $\left[ x^3 - x^2 \right]_1^3 = (27 - 9) - (1 - 1) = 18$. Review Lesson 8.3.

**Q90.** What is the area between $y = x^2$ and $y = 6x$? *(Numeric, 1 point)*
- ✅ **36**

*Feedback:* They meet at $x = 0$ and $x = 6$, and the line is on top: $\int_0^6 (6x - x^2)\,dx = 108 - 72 = 36$. Review Lesson 8.4.

---

## 6. Part IV: Coding (items 91 to 100)

*Directions:* Complete each program and press **Run**. The tests run right after your code. An item earns its point when all of its tests pass, and you may run it as often as you like. If you change the code, run it again before you submit.

**Q91.** `viewed` and `bought` are sets of customer names. Use set operations to find the customers who did **both**, and the customers who viewed but did **not** buy. *(Coding, 1 point)*

```python
viewed = {"Ana", "Ben", "Carla", "Dino", "Ella"}
bought = {"Ben", "Ella", "Finn"}

both = None
viewed_only = None

print(both)
print(viewed_only)
```

✅ **One correct solution**

```python
viewed = {"Ana", "Ben", "Carla", "Dino", "Ella"}
bought = {"Ben", "Ella", "Finn"}

both = viewed & bought
viewed_only = viewed - bought

print(both)
print(viewed_only)
```

**Test.** Run it after the student’s code:

```python
def _check():
    try:
        ok = both == {"Ben", "Ella"} and viewed_only == {"Ana", "Carla", "Dino"}
    except Exception as e:
        print("Not yet:", type(e).__name__ + ":", e)
        return
    print("✓ All tests passed." if ok else "Not yet. At least one test failed.")
_check()
```

*Feedback:* `&` is the intersection and `-` is the difference. Review Lesson 2.2.

**Q92.** Complete the function so that it returns the truth value of $p \rightarrow q$ for any `p` and `q` (each is `True` or `False`). *(Coding, 1 point)*

```python
def implies(p, q):
    return None

for p in [True, False]:
    for q in [True, False]:
        print(p, q, implies(p, q))
```

✅ **One correct solution**

```python
def implies(p, q):
    return (not p) or q

for p in [True, False]:
    for q in [True, False]:
        print(p, q, implies(p, q))
```

**Test.** Run it after the student’s code:

```python
def _check():
    try:
        ok = [implies(True, True), implies(True, False), implies(False, True), implies(False, False)] == [True, False, True, True]
    except Exception as e:
        print("Not yet:", type(e).__name__ + ":", e)
        return
    print("✓ All tests passed." if ok else "Not yet. At least one test failed.")
_check()
```

*Feedback:* $p \rightarrow q$ is equivalent to $\neg p \lor q$. Review Lesson 2.3.

**Q93.** Complete the function so that it returns the **larger** solution of $ax^2 + bx + c = 0$. You may assume that $a > 0$ and that there are two real solutions. *(Coding, 1 point)*

```python
import math

def larger_root(a, b, c):
    d = None      # the discriminant
    return None   # the larger solution

print(larger_root(1, -5, 6))   # should be 3.0
```

✅ **One correct solution**

```python
import math

def larger_root(a, b, c):
    d = b**2 - 4*a*c # the discriminant
    return (-b + math.sqrt(d)) / (2*a) # the larger solution

print(larger_root(1, -5, 6))   # should be 3.0
```

**Test.** Run it after the student’s code:

```python
def _check():
    try:
        ok = all(abs(larger_root(*k) - r) < 1e-6 for k, r in [((1, -5, 6), 3), ((2, -5, -12), 4), ((1, 7, 10), -2), ((1, 0, -9), 3)])
    except Exception as e:
        print("Not yet:", type(e).__name__ + ":", e)
        return
    print("✓ All tests passed." if ok else "Not yet. At least one test failed.")
_check()
```

*Feedback:* With $a > 0$, the plus sign in $\frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$ gives the larger solution. Review Lesson 3.1.

**Q94.** Complete the function so that it returns the unit vector in the direction of the nonzero vector `v`. *(Coding, 1 point)*

```python
import numpy as np

def unit(v):
    return None

print(unit(np.array([3, 4])))   # should be [0.6 0.8]
```

✅ **One correct solution**

```python
import numpy as np

def unit(v):
    return v / np.linalg.norm(v)

print(unit(np.array([3, 4])))   # should be [0.6 0.8]
```

**Test.** Run it after the student’s code:

```python
def _check():
    try:
        ok = all(np.allclose(unit(np.array(a)), b) for a, b in [([3, 4], [0.6, 0.8]), ([0, -5], [0, -1]), ([2, 3, 6], [2/7, 3/7, 6/7])])
    except Exception as e:
        print("Not yet:", type(e).__name__ + ":", e)
        return
    print("✓ All tests passed." if ok else "Not yet. At least one test failed.")
_check()
```

*Feedback:* Divide the vector by its norm. Review Lesson 4.1.

**Q95.** Complete the function so that it returns the cosine similarity of the nonzero vectors `a` and `b`. *(Coding, 1 point)*

```python
import numpy as np

def cosine(a, b):
    return None

print(cosine(np.array([1, 0]), np.array([3, 4])))   # should be 0.6
```

✅ **One correct solution**

```python
import numpy as np

def cosine(a, b):
    return (a @ b) / (np.linalg.norm(a) * np.linalg.norm(b))

print(cosine(np.array([1, 0]), np.array([3, 4])))   # should be 0.6
```

**Test.** Run it after the student’s code:

```python
def _check():
    try:
        ok = all(abs(cosine(np.array(a), np.array(b)) - c) < 1e-9 for a, b, c in [([1, 0], [3, 4], 0.6), ([3, 4], [4, 3], 0.96), ([1, 2], [-2, 1], 0), ([1, 1, 1], [-2, -2, -2], -1)])
    except Exception as e:
        print("Not yet:", type(e).__name__ + ":", e)
        return
    print("✓ All tests passed." if ok else "Not yet. At least one test failed.")
_check()
```

*Feedback:* Divide the dot product by the product of the two norms. Review Lesson 4.2.

**Q96.** Use NumPy to solve the system $x + y + z = 6$, $2x - y + z = 3$, $x + 2y - z = 2$. Store the answer $(x, y, z)$ in `solution`. *(Coding, 1 point)*

```python
import numpy as np

A = None
b = None
solution = None

print(solution)
```

✅ **One correct solution**

```python
import numpy as np

A = np.array([[1, 1, 1],
              [2, -1, 1],
              [1, 2, -1]])
b = np.array([6, 3, 2])
solution = np.linalg.solve(A, b)

print(solution)
```

**Test.** Run it after the student’s code:

```python
def _check():
    try:
        ok = solution is not None and np.allclose(np.asarray(solution).ravel(), [1, 2, 3])
    except Exception as e:
        print("Not yet:", type(e).__name__ + ":", e)
        return
    print("✓ All tests passed." if ok else "Not yet. At least one test failed.")
_check()
```

*Feedback:* Each row of `A` holds the coefficients of one equation. The solution is $(1, 2, 3)$. Review Lesson 5.1.

**Q97.** Complete the function so that it returns `True` when the square matrix `A` has an inverse, and `False` when it does not. Rounding can turn an exact 0 into something like `1e-17`, so treat a determinant smaller than `1e-9` in size as 0. *(Coding, 1 point)*

```python
import numpy as np

def has_inverse(A):
    return None

print(has_inverse(np.array([[1, 2], [3, 4]])))   # should be True
print(has_inverse(np.array([[1, 2], [2, 4]])))   # should be False
```

✅ **One correct solution**

```python
import numpy as np

def has_inverse(A):
    return abs(np.linalg.det(A)) > 1e-9

print(has_inverse(np.array([[1, 2], [3, 4]])))   # should be True
print(has_inverse(np.array([[1, 2], [2, 4]])))   # should be False
```

**Test.** Run it after the student’s code:

```python
def _check():
    try:
        ok = [bool(has_inverse(np.array(M))) if has_inverse(np.array(M)) is not None else None for M in ([[1, 2], [3, 4]], [[1, 2], [2, 4]], [[2, 1], [1, 0]], [[1, 2, 3], [4, 5, 6], [7, 8, 9]])] == [True, False, True, False]
    except Exception as e:
        print("Not yet:", type(e).__name__ + ":", e)
        return
    print("✓ All tests passed." if ok else "Not yet. At least one test failed.")
_check()
```

*Feedback:* A square matrix has an inverse exactly when its determinant is not 0. Use `abs`, because a determinant can be negative. Review Lesson 5.3.

**Q98.** Complete the function so that it estimates the derivative of `f` at `x` with the average rate of change from `x` to `x + h`. *(Coding, 1 point)*

```python
def slope(f, x, h=0.00001):
    return None

print(slope(lambda x: x**2, 3))   # should be close to 6
```

✅ **One correct solution**

```python
def slope(f, x, h=0.00001):
    return (f(x + h) - f(x)) / h

print(slope(lambda x: x**2, 3))   # should be close to 6
```

**Test.** Run it after the student’s code:

```python
def _check():
    try:
        ok = all(abs(slope(f, x) - d) < 1e-3 for f, x, d in [(lambda t: t**2, 3, 6), (lambda t: 5*t - 1, 2, 5), (lambda t: t**3, -1, 3)]) and abs(slope(lambda t: t**2, 1, 1) - 3) < 1e-9
    except Exception as e:
        print("Not yet:", type(e).__name__ + ":", e)
        return
    print("✓ All tests passed." if ok else "Not yet. At least one test failed.")
_check()
```

*Feedback:* This is $\frac{f(x + h) - f(x)}{h}$ with a small $h$. Review Lesson 6.2.

**Q99.** $f(x, y) = x^2 + 3xy$. Work out both partial derivatives by hand, then complete the function so that it returns the gradient of $f$ at $(x, y)$ as a NumPy array. *(Coding, 1 point)*

```python
import numpy as np

def gradient(x, y):
    fx = None
    fy = None
    return np.array([fx, fy])

print(gradient(1, 2))
```

✅ **One correct solution**

```python
import numpy as np

def gradient(x, y):
    fx = 2*x + 3*y
    fy = 3*x
    return np.array([fx, fy])

print(gradient(1, 2))
```

**Test.** Run it after the student’s code:

```python
def _check():
    try:
        ok = all(np.allclose(np.array(gradient(a, b), dtype=float), [2*a + 3*b, 3*a]) for a, b in [(1, 2), (0, 0), (-2, 5), (0.5, -1)])
    except Exception as e:
        print("Not yet:", type(e).__name__ + ":", e)
        return
    print("✓ All tests passed." if ok else "Not yet. At least one test failed.")
_check()
```

*Feedback:* $\frac{\partial f}{\partial x} = 2x + 3y$ and $\frac{\partial f}{\partial y} = 3x$, so the gradient at $(1, 2)$ is $(8, 3)$. Review Lesson 7.2.

**Q100.** Complete the function so that it returns the **right** sum of `f` from `a` to `b` with `n` rectangles. *(Coding, 1 point)*

```python
def right_sum(f, a, b, n):
    dx = (b - a) / n
    total = 0
    for i in range(1, n + 1):
        total = total + 0   # replace 0 with the area of rectangle i
    return total

print(right_sum(lambda x: x**2, 0, 3, 3))   # should be 14.0
```

✅ **One correct solution**

```python
def right_sum(f, a, b, n):
    dx = (b - a) / n
    total = 0
    for i in range(1, n + 1):
        total = total + f(a + i*dx) * dx
    return total

print(right_sum(lambda x: x**2, 0, 3, 3))   # should be 14.0
```

**Test.** Run it after the student’s code:

```python
def _check():
    try:
        ok = all(abs(right_sum(f, a, b, n) - s) < 1e-9 for f, a, b, n, s in [(lambda t: t**2, 0, 3, 3, 14), (lambda t: 2*t + 1, 1, 3, 4, 11), (lambda t: 5, 0, 2, 10, 10)])
    except Exception as e:
        print("Not yet:", type(e).__name__ + ":", e)
        return
    print("✓ All tests passed." if ok else "Not yet. At least one test failed.")
_check()
```

*Feedback:* The right end of strip $i$ is $a + i\,\Delta x$, so its rectangle has area $f(a + i\,\Delta x)\,\Delta x$. Review Lesson 8.1.
