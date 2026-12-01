# Stage 2 · Day 2 quiz: ML algorithms

**1.** Why use cross-entropy instead of MSE for logistic regression?
<details><summary>Answer</summary>

With a sigmoid output, MSE gives a non-convex loss and weak gradients when the model is confidently wrong. Cross-entropy (log loss) punishes confident mistakes heavily and is convex for logistic regression.
</details>

**2.** Ridge vs Lasso: which can set coefficients exactly to zero?
<details><summary>Answer</summary>

**Lasso (L1)**, so it also does feature selection. Ridge (L2) shrinks the weights but rarely makes them exactly zero.
</details>

**3.** Why must you scale features before k-NN or an RBF SVM?
<details><summary>Answer</summary>

Both rely on distances, so a feature with a large range (e.g. salary) would dominate one with a small range (e.g. age).
</details>

**4.** In an SVM, what happens when you increase `C`?
<details><summary>Answer</summary>

Misclassification is penalised more, so the margin gets narrower, there is less regularisation, and the risk of overfitting goes up.
</details>

**5.** Random forest vs gradient boosting: which reduces variance and which reduces bias?
<details><summary>Answer</summary>

Random forest (bagging independent de-correlated trees) mainly reduces **variance**. Boosting (trees fit one after another on the residuals) mainly reduces **bias**.
</details>

**6.** What is the sigmoid of 0? What do logits [2, 0] become after softmax?
<details><summary>Answer</summary>

σ(0) = 0.5. softmax([2,0]) = [e²/(e²+1), 1/(e²+1)] ≈ [0.88, 0.12].
</details>

**7.** Do decision trees need feature scaling?
<details><summary>Answer</summary>

No. Splits are thresholds on one feature at a time, so monotonic rescaling doesn't change them.
</details>

**8.** Your multi-class F1 looks great with `average='micro'` but bad with `'macro'`. Why?
<details><summary>Answer</summary>

Micro F1 is dominated by the frequent classes, while macro F1 weights every class equally. The model is weak on the rare classes.
</details>
