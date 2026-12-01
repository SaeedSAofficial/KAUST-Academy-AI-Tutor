# Stage 2, Day 2: Machine Learning Algorithms

**Slides:** [Stage_2_2026_Day2.pdf](../../slides/intro-stage/Stage_2_2026_Day2.pdf) · deeper: [Intro 02](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Introduction_To_AI/02_Machine_Learning_Algorithms.pdf), [06 Decision Trees](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Introduction_To_AI/06_Decision_Trees.pdf), [07 Linear Regression](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Introduction_To_AI/07_Linear_Regression.pdf), [08 SVMs](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Introduction_To_AI/08_Support_Vector_Machines.pdf)
**Summary:** [Day 2 summary](../../summaries/intro-stage/Day_2_Machine_Learning_Algorithms_Summary.pdf) · **Quiz:** [`day2.md`](../../quizzes/intro-stage/day2.md)

## 1. Losses

| Task | Loss | Why |
|---|---|---|
| Regression | **MSE** `1/n Σ (y − ŷ)²` | smooth and differentiable; punishes big errors (MAE has a sharp point at 0) |
| Binary classification | **Binary cross-entropy** `−[y log p + (1−y) log(1−p)]` | MSE on probabilities gives weak gradients; the log heavily penalises confident wrong answers |
| Multi-class | **Cross-entropy** `−Σ_k y_k log p_k` with softmax | generalises BCE to K classes |

## 2. The four model families

| Family | Models | Idea | Key hyperparameters |
|---|---|---|---|
| **Linear** | Linear regression, **Ridge** (L2), **Lasso** (L1: some weights go to exactly 0), Logistic regression | `ŷ = wᵀx + b`; logistic passes it through `σ(z) = 1/(1+e^{−z})`; multi-class uses softmax | `alpha` (regularisation strength), learning rate |
| **Distance-based** | k-NN | predict from the k nearest training points; **needs scaling** | `n_neighbors` |
| **Kernel-based** | SVM / SVR | maximise the **margin** between classes; the kernel trick (`rbf`, `poly`) gives non-linear boundaries | `C` (small = wider margin and more regularisation), `kernel`, `gamma` |
| **Tree-based** | Decision tree, **Random Forest** (bagging: averages many de-correlated trees, which reduces variance), **Gradient Boosting / XGBoost** (trees fit the residuals one after another, which reduces bias) | greedy splits that maximise purity (Gini or entropy for classification, MSE for regression); no scaling needed | `max_depth`, `n_estimators`, `learning_rate` |

## 3. From scratch (labs, Part A)

```python
# linear regression with gradient descent (Day2_Lab1)
y_hat = X @ theta
grad = (2 / n) * X.T @ (y_hat - y)
theta -= learning_rate * grad
# logistic regression (Day2_Lab2): y_hat = sigmoid(X @ theta); grad = X.T @ (y_hat - y) / n
# multi-class (Day2_Lab3): softmax over K columns of theta
```

## 4. Evaluating properly

- Compare every model against a **baseline** (predicting the mean, or the majority class).
- Use `KFold` / `StratifiedKFold` cross-validation instead of a single split.
- Multi-class F1 needs `average='macro'` (each class counts equally) or `'weighted'`.
- Tree models give `feature_importances_`, which help explain what drives the predictions.

## Labs

- [`Day2_Lab1_Regression`](../../labs/intro-stage/day2/Day2_Lab1_Regression.ipynb): advertising → sales. Linear regression from scratch, then Ridge, Lasso, SVR, tree and forest, compared with R² and K-fold.
- [`Day2_Lab2_BinaryClassification`](../../labs/intro-stage/day2/Day2_Lab2_BinaryClassification.ipynb): campus placement. Logistic regression from scratch, then k-NN, SVC, tree, RF, XGBoost; accuracy, precision, recall, F1 and feature importance.
- [`Day2_Lab3_MultiClassClassification`](../../labs/intro-stage/day2/Day2_Lab3_MultiClassClassification.ipynb): air-quality levels (4 classes). Softmax regression and the same model zoo, with stratified CV.
- Exercise [`Exercise_Multi_ClassClassification_ToDo`](../../labs/intro-stage/day2/Exercise_Multi_ClassClassification_ToDo.ipynb): mushroom dataset.

## Common mistakes

k-NN or SVM on unscaled features · reading an R² near 1 on training data as success · tuning hyperparameters on the test set · confusing `C` in SVM with `alpha` in Ridge (they work in opposite directions).
