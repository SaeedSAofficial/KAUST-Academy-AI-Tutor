# Stage 2, Day 3: Fundamentals of Deep Learning

**Slides:** [Stage_2_2026_Day3.pdf](../../slides/intro-stage/Stage_2_2026_Day3.pdf) · deeper: [Intro 03](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Introduction_To_AI/03_Fundamentals_of_Deep_Learning.pdf)
**Summary:** [Day 3 summary](../../summaries/intro-stage/Day_3_Fundamentals_Of_Deep_Learning_Summary.pdf) · **Quiz:** [`day3.md`](../../quizzes/intro-stage/day3.md)

## 1. Why deep learning now

More data, faster compute (GPUs) and better algorithms. Classical ML plateaus as data grows, while deep learning keeps improving.
Neural networks are stacks of simple blocks, and the **Universal Approximation Theorem** says a large enough network can approximate any continuous function.

## 2. Anatomy

- **Neuron**: `z = wᵀx + b`, then `a = g(z)`.
- **Layers**: input → hidden → output. `a⁽ˡ⁾ = g(W⁽ˡ⁾ a⁽ˡ⁻¹⁾ + b⁽ˡ⁾)`.
- **Why activations**: stacking linear layers without them is still one linear function. Common choices are ReLU `max(0,z)` (the default for hidden layers), sigmoid, tanh, and Leaky ReLU.
- **Output layer and loss**:

| Task | Output | Loss (PyTorch) |
|---|---|---|
| Regression | 1 (or k) linear units | `nn.MSELoss` |
| Binary classification | 1 unit + sigmoid | `nn.BCELoss` (or 1 raw logit + `nn.BCEWithLogitsLoss`) |
| Multi-class | K raw logits | `nn.CrossEntropyLoss` (applies the softmax internally) |

## 3. Training

1. **Forward pass**: compute the predictions and the loss.
2. **Backward pass (backpropagation)**: the chain rule sends `∂J/∂w` backwards through every layer.
3. **Update**: the optimizer steps the weights.

In PyTorch: `optimizer.zero_grad(); loss.backward(); optimizer.step()`.
Epoch = one full pass over the data; batch = a subset of samples used for one update.

## 4. Optimizers

| Optimizer | Idea |
|---|---|
| (Batch) GD | gradient on all the data; stable but slow |
| SGD / mini-batch | noisy but cheap steps; the noise can help escape poor regions |
| Momentum | accumulates velocity, which damps oscillations |
| RMSProp | per-parameter step sizes from recent squared gradients |
| **Adam** | momentum + RMSProp + bias correction; the default choice |
| AdamW | Adam with decoupled weight decay (used in the tabular lab) |

The learning rate is the most important hyperparameter: too high diverges, too low crawls.

## 5. The PyTorch workflow (labs)

Tensors → `TensorDataset` / `DataLoader` → `class Net(nn.Module)` with `__init__` and `forward` → train and validation loops →
`torch.save(model.state_dict(), "model.pth")` → `model.load_state_dict(torch.load(...))`.

## Labs

- [`Day3_Lab1_PyTorchBasics`](../../labs/intro-stage/day3/Day3_Lab1_PyTorchBasics.ipynb): tensors, shapes and operations; a first network on breast-cancer data with the MSE/BCE/CE losses compared.
- [`Day3_Lab2_Tabular_With_Pytorch`](../../labs/intro-stage/day3/Day3_Lab2_Tabular_With_Pytorch.ipynb): weather-type classification with a 4-layer MLP, `CrossEntropyLoss` and `AdamW`; saving and loading.
- Exercise [`Day3_exercise`](../../labs/intro-stage/day3/Day3_exercise.ipynb): diamond-price regression network.

## Common mistakes

A softmax layer before `CrossEntropyLoss` · `BCELoss` on raw logits (use `BCEWithLogitsLoss`) · `float64` numpy arrays fed into a `float32` model · forgetting to scale tabular inputs · not calling `zero_grad`.
