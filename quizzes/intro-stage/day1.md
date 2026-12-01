# Stage 2 · Day 1 quiz: ML foundations

**1.** A model scores 99% on training data and 70% on test data. What's happening, and name two fixes.
<details><summary>Answer</summary>

**Overfitting** (high variance). Fixes: more data, a simpler model or regularisation, cross-validation for model selection, early stopping, feature selection.
</details>

**2.** Why fit `StandardScaler` on the training set only?
<details><summary>Answer</summary>

Fitting on all the data leaks test-set statistics (mean and std) into training, so the test score becomes optimistic.
</details>

**3.** When should you pass `stratify=y` to `train_test_split`?
<details><summary>Answer</summary>

For classification, especially with imbalanced classes. It keeps the class proportions the same in train and test.
</details>

**4.** A dataset is 95% class A. A model always predicts A. What are its accuracy and its recall for class B?
<details><summary>Answer</summary>

Accuracy is 95%, but recall for B is 0. This is why accuracy alone is misleading on imbalanced data; use F1, recall and the confusion matrix.
</details>

**5.** One-hot encoding or label encoding for a `color` feature (red/green/blue) in a linear model?
<details><summary>Answer</summary>

One-hot. Label encoding would invent an order (red < green < blue) that the linear model would treat as meaningful.
</details>

**6.** What does 5-fold cross-validation give you that a single split doesn't?
<details><summary>Answer</summary>

Every sample is used for validation once, and averaging the five scores gives a more reliable estimate with less dependence on one lucky or unlucky split.
</details>

**7.** Name the three pillars of learning.
<details><summary>Answer</summary>

Model `f_θ`, loss function `J(θ)`, and optimizer (closed form or gradient descent).
</details>

**8.** RMSE = 2,000 and MAE = 800 on a car-price model. What does the gap suggest?
<details><summary>Answer</summary>

RMSE squares the errors, so a much larger RMSE means a few **large** errors (outliers) dominate.
</details>
