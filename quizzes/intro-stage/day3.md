# Stage 2 · Day 3 quiz: deep-learning fundamentals

**1.** Why does a network need non-linear activations?
<details><summary>Answer</summary>

Without them, any stack of linear layers collapses into a single linear transformation and cannot learn non-linear patterns.
</details>

**2.** A layer `nn.Linear(10, 32)`: how many parameters?
<details><summary>Answer</summary>

10·32 + 32 = 352.
</details>

**3.** Put these in order: `loss.backward()`, `optimizer.step()`, `optimizer.zero_grad()`, `loss = criterion(model(x), y)`.
<details><summary>Answer</summary>

`zero_grad` → forward and loss → `backward` → `step`. (`zero_grad` can also come right after `step`. What matters is that the gradients are cleared before each backward pass.)
</details>

**4.** Your classifier ends with `nn.Softmax` and uses `nn.CrossEntropyLoss`. What's wrong?
<details><summary>Answer</summary>

`CrossEntropyLoss` already includes log-softmax. Output raw logits instead.
</details>

**5.** Binary task: `nn.BCELoss` or `nn.BCEWithLogitsLoss` when the last layer has no sigmoid?
<details><summary>Answer</summary>

`BCEWithLogitsLoss`. It applies the sigmoid internally and is numerically more stable.
</details>

**6.** 1,000 samples, batch size 50, 20 epochs. How many optimizer steps?
<details><summary>Answer</summary>

1000/50 = 20 steps per epoch × 20 epochs = **400** steps.
</details>

**7.** What does Adam combine?
<details><summary>Answer</summary>

Momentum (first moment) and RMSProp-style adaptive step sizes (second moment), plus bias correction.
</details>

**8.** The loss explodes to NaN in the first few iterations. What's the first thing to try?
<details><summary>Answer</summary>

Lower the learning rate (then check the input scaling and for NaNs in the data).
</details>
