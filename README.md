# Mathematical Foundations for AI

Open courseware for **Mathematical Foundations for AI**, designed to run over one semester (about 5 months). It is a standalone course that can also be adapted to a learning platform such as OpenLearning.

The course gives students the mathematical language behind AI and machine learning: how intelligent systems represent information, recognize patterns, learn from data and make predictions. It stresses intuition, worked examples, visuals and short guided Python exercises over programming proficiency.

**Course website:** https://matth426.github.io/math-foundations-ai/

## Delivery

- **Format:** 18 weekend sessions of 3 hours (2 h lecture + 1 h lab), 54 hours total
- **Length:** one semester, about 5 months
- **Platforms:** works standalone or imported into a learning platform such as OpenLearning
- **Tools:** Python, NumPy, SciPy, running in the browser with Pyodide (Jupyter notebooks optional)

## Course Learning Outcomes

1. **CLO1.** Appreciate the importance of the course in relation to the goals of the program, the College and the University.
2. **CLO2.** Apply basic concepts of set theory, discrete algebra, linear algebra, calculus and numerical methods that underlie AI algorithms.
3. **CLO3.** Use probability and statistical inference to reason about uncertainty and draw conclusions from data, using Python.
4. **CLO4.** Formulate, as a team, a simple real-world problem as a mathematical model and evaluate its solution.

## Schedule

| Week | Topic |
|------|-------|
| 1 | Course Orientation and Overview |
| 2–3 | Discrete and Algebraic Foundations |
| 4–5 | Linear Algebra |
| 6–8 | Calculus |
| 9 | Midterm Examination |
| 10–11 | Probability |
| 12–13 | Statistical Inference |
| 14–15 | Numerical Methods |
| 16–17 | Introduction to Mathematical Modeling (team project) |
| 18 | Final Examination |

## What each weekly module will contain

- **Overview:** intended learning outcomes, why the topic matters in AI, time estimate
- **Concept discussion:** the idea explained by hand with an intuitive explanation, worked example and visual. The 5–10 minute lesson video (with slides) opens the discussion, and the written notes below it cover the same material for review
- **Check your understanding:** a short activity or question with on-page answer input and instant feedback
- **Python tutorial:** guided NumPy/SciPy code that runs inside the lesson page
- **Practice quiz:** 8–12 self-checking items mapped to the ILOs, plus seatwork prompts
- **AI connection:** one real-world AI example per week

Content is added week by week.

| Week | Module | Status |
|------|--------|--------|
| 1 | [Course Orientation and Overview](weeks/week-01/) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 2 | [Discrete Foundations: Sets and Logic](weeks/week-02/) (Topic 2, part 1) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 3 | [Algebraic Foundations: Equations to Functions](weeks/week-03/) (Topic 2, part 2) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 4 | [Linear Algebra: Vectors and Matrices](weeks/week-04/) (Topic 3, part 1) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 5 | [Linear Algebra: Systems, Inverses and Eigenvectors](weeks/week-05/) (Topic 3, part 2) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 6 | [Calculus: Limits and Derivatives](weeks/week-06/) (Topic 4, part 1) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 7 | [Calculus: Gradients, Maxima and Minima](weeks/week-07/) (Topic 4, part 2) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 8 | [Calculus: Area Under a Curve](weeks/week-08/) (Topic 4, part 3) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 9 | Midterm (Topics 1 to 4) | Given in class; not published here |
| 10 | [Probability: Counting, Rules and Bayes](weeks/week-10/) (Topic 5, part 1) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 11 | [Probability: Random Variables and Distributions](weeks/week-11/) (Topic 5, part 2) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 12 | [Statistical Inference: Samples and the Laws of Averages](weeks/week-12/) (Topic 6, part 1) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 13 | [Statistical Inference: Confidence Intervals and Hypothesis Tests](weeks/week-13/) (Topic 6, part 2) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 14 | [Numerical Methods: Errors and Root Finding](weeks/week-14/) (Topic 7, part 1) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 15 | [Numerical Methods: Derivatives, Integrals and Monte Carlo](weeks/week-15/) (Topic 7, part 2) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 16 | [Mathematical Modeling: From a Question to a Model](weeks/week-16/) (Topic 8, part 1) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |
| 17 | [Mathematical Modeling: Test It and Present It](weeks/week-17/) (Topic 8, part 2) | Pages, slides, practice quiz, notebook and OpenLearning pack ready; videos to be recorded |

## Repository layout

- `index.html`: course landing page
- `assets/`: shared CSS and JavaScript for the course pages (KaTeX math, self-checking questions, in-page Python via Pyodide), animated and interactive lesson graphs (`assets/js/figures.js`, with one file per week in `assets/js/figures/`), plus the animated illustrations and icons in `assets/img/`
- `tools/illustrations/build.py`: draws every illustration and icon in the course palette; run it after editing a scene
- `weeks/week-NN/`: one folder per week, with `slides/`, `videos/`, `lab/` and `openlearning/` subfolders
- `tools/slides/`: the Beamer-style PowerPoint builder

## Main references

1. Deisenroth, M. P., Faisal, A. A., & Ong, C. S. (2020). *Mathematics for Machine Learning*. Cambridge University Press. https://mml-book.github.io/
2. Stewart, J. (2020). *Calculus: Early Transcendentals* (9th ed.). Cengage Learning.
3. Chapra, S. C., & Canale, R. P. (2020). *Numerical Methods for Engineers* (8th ed.). McGraw-Hill Education.
4. Lay, D. C., Lay, S. R., & McDonald, J. J. (2021). *Linear Algebra and Its Applications* (6th ed.). Pearson.
5. Strang, G. (2023). *Introduction to Linear Algebra* (6th ed.). Wellesley-Cambridge Press.

## License

This work is licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You are free to share and adapt it for any purpose, including commercially, as long as you give appropriate credit, link to the license and indicate if changes were made. See [LICENSE](LICENSE).

**Suggested attribution:** "Mathematical Foundations for AI" open courseware, licensed under CC BY 4.0.
