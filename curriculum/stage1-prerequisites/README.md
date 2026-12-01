# Stage 1: Prerequisites (Python and maths) and the placement test

Stage 1 is self-paced on **Coursera** (about 3–5 weeks) and ends with a **placement test**. You complete two
specializations: **"Python 3 Programming"** (University of Michigan) and **"Mathematics for Machine Learning and Data Science"**
(DeepLearning.AI). Program page: <https://academy.kaust.edu.sa/courses/ai-specialization>

> Enrolment is time-limited. You must accept the Coursera invitation within a few days and finish on schedule, or the seat is revoked.
> Check the official page for the current deadlines.

**Quiz:** [`quizzes/stage1/placement-readiness.md`](../../quizzes/stage1/placement-readiness.md) (modelled on the official sample-test topics)

## Recommended 4-week agenda (official)

| Week | Module 1 | Module 2 |
|---|---|---|
| 1 | Linear Algebra for ML & Data Science | Calculus for ML & Data Science |
| 2 | Probability & Statistics for ML & Data Science | Python Basics |
| 3 | Python Functions, Files, and Dictionaries | Data Collection and Processing with Python |
| 4 | Python Classes and Inheritance | Introduction to Data Science in Python |

## What you must be able to do

### Python

| Topic | Be able to… | Watch out for |
|---|---|---|
| Lists and slicing | `b = a[:]` / `a.copy()` makes a **shallow copy**; `b = a` only makes a second name for the same list | Nested lists are still shared after a shallow copy (`copy.deepcopy`) |
| Strings | slicing, `.split()`, `.join()`, f-strings | strings are immutable |
| Dicts | `.get(k, default)`, `.items()`, counting patterns | iterating while modifying |
| Functions | default args, `*args`, `**kwargs`, `lambda`, `sorted(key=…)` | mutable default arguments (`def f(x=[])`) |
| Comprehensions, `zip`, `enumerate`, `map`, `filter` | `list(zip([1,2,3], "ab"))` → `[(1,'a'), (2,'b')]` (stops at the shortest) | `zip` is a one-shot iterator |
| Files and CSV | `with open(p, "w", newline="") as f: csv.writer(f).writerow([...])` | forgetting `newline=""` on Windows (blank lines) |
| Classes | `__init__`, methods, `super().__init__()`, overriding, `__str__` | instance vs class attributes |
| pandas | `read_csv`, `head/info/describe`, boolean filtering, `groupby(...).agg/mean`, `merge`, `apply` | `groupby` returns a grouped object; you need an aggregation |
| numpy | shapes, broadcasting, `axis=0` (down the rows) vs `axis=1` (across the columns) | integer division and dtype surprises |

### Linear algebra

- Vectors, dot product, norms. Matrix multiply: `(m×n)(n×p) = (m×p)`. Transpose, identity, inverse (only when det ≠ 0).
- Systems of equations and rank: singular means no unique solution.
- **Eigenvalues/eigenvectors**: `Av = λv`. Find λ from the **characteristic equation** `det(A − λI) = 0`.
  For 2×2: `λ² − tr(A)·λ + det(A) = 0`.
- Why it matters: PCA (Stage 2 day 4) is eigen-decomposition of the covariance matrix.

### Calculus

- Derivatives (power, product and chain rules), partial derivatives, the **gradient** ∇f.
- **Hessian** = the matrix of second partial derivatives `H_ij = ∂²f/∂x_i∂x_j`. It is symmetric for smooth f.
  Positive-definite at a critical point means a local minimum.
- **Gradient descent**: `θ ← θ − η∇J(θ)`. The learning rate η is too small → slow; too big → divergence. This is the engine of everything in Stages 2–4.

### Probability and statistics

- Mean, variance, standard deviation. Common distributions (Bernoulli, binomial, normal).
- Conditional probability and **Bayes' rule** `P(A|B) = P(B|A)P(A)/P(B)`.
- **Correlation coefficient** `r = cov(X,Y)/(σ_X σ_Y)` ∈ [−1, 1]. It measures *linear* association only, and does not imply causation.
- **Standard (z-score) scaling** `z = (x − μ)/σ` gives mean 0 and std 1. Fit μ and σ on the **training set only**.
- MLE intuition, confidence intervals and hypothesis tests at a conceptual level.

## Study tips

- Finish the Coursera graded items first, because they gate your eligibility.
- Do the readiness quiz, then ask the tutor `quiz me on <weakest topic>`.
- Before Stage 2, skim the [Python cheat sheet](../../slides/intro-stage/Python_Cheat_Sheet.pdf) used on Stage 2 day 1.
