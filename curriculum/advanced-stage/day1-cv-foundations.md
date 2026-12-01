# Day 1: Introduction to Computer Vision, CNNs and Autoencoders

**Slides:** [2026 Day 1](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI/blob/main/Slides/computer_vision_day_1.pdf) · deeper: [CV 01](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/01_Introduction_to_Computer_Vision_and_CNNs.pdf), [CV 03 architectures](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/03_CNN_Architectures.pdf), [CV 10 autoencoders](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/10_Autoencoders_and_VAE.pdf)
**Summary sheet:** [Day 1 summary](../../summaries/advanced-stage/Day1_Computer_Vision_Summary.pdf)
**Quiz:** [`quizzes/advanced-stage/day1.md`](../../quizzes/advanced-stage/day1.md)

## Learning outcomes

By the end of Day 1 you should be able to:

1. Name the main CV tasks (classification, retrieval, detection, segmentation) and say what each one outputs.
2. Explain why fully-connected networks don't scale to images, and what convolution fixes.
3. Compute output shapes and parameter counts for `Conv2d` and pooling layers.
4. Write the course's four-part PyTorch pipeline: **Dataset → Model → train/val loops → run & plot**.
5. Build and train an autoencoder, and explain what the bottleneck (`encoding_dim`) controls.

## 1. Images as tensors

- A grayscale image is `H × W`; an RGB image is `3 × H × W`. In PyTorch a batch is **`[B, C, H, W]`**.
- The shape operations from `Day1_1_Pytorch_Basics`:

| Op | Example | Use |
|---|---|---|
| `flatten(1)` | `[32,3,28,28] → [32,2352]` | before a `Linear` layer |
| `squeeze()` / `unsqueeze(0)` | `[1,3,28,28] ↔ [3,28,28]` | add or remove the batch dimension for one image |
| `permute(0,3,1,2)` | `[B,H,W,C] → [B,C,H,W]` | numpy/PIL layout → PyTorch layout |
| `view(B,-1)` | like `reshape` | needs contiguous memory |

- `.to(device)` moves **both** the model and every batch. Mismatched devices are the #1 Day-1 error.
- `.float()` for inputs; `.long()` for class labels used with `CrossEntropyLoss`.

## 2. Why CNNs

A fully-connected layer on a 224×224×3 image needs 150,528 weights **per neuron**, ignores spatial
structure, and is not translation-invariant. Convolution fixes this with:

- **Local connectivity**: each output looks at a small receptive field.
- **Weight sharing**: the same kernel slides over the whole image.
- **Hierarchy**: early layers find edges, later layers find parts and objects.

## 3. Convolution mechanics (exam favourite)

**Output size** (per spatial dim):

```
O = floor( (W − K + 2P) / S ) + 1
```

with `W` input size, `K` kernel, `P` padding, `S` stride. With dilation `D`, replace `K` by `D·(K−1)+1`.

- "Same" padding for odd `K` and `S=1`: `P = (K−1)/2` (e.g. `K=3 → P=1`).
- **Parameters** of `Conv2d(C_in, C_out, K)`: `C_out · (C_in · K · K) + C_out` (the last term is the biases).
- Each filter spans **all** input channels and produces **one** output channel.
- **Pooling** (max/avg) has no parameters and usually halves `H, W` (`kernel=2, stride=2`).
- **Activations**: ReLU in hidden layers; softmax is folded into `CrossEntropyLoss`, so the model outputs **raw logits**.
- **Flatten + FC** at the end maps features to class scores.

Worked example (from the 2026 AlexNet32 cell): input `3×32×32`, `Conv2d(3,96,k=11,s=2,p=5)`
gives `floor((32−11+10)/2)+1 = 16`, so the output is `96×16×16`. Then `MaxPool(3,2)` gives `floor((16−3)/2)+1 = 7`, so `96×7×7`.

## 4. The course's PyTorch pipeline (every lab follows it)

```python
# 1) Dataset: torchvision.datasets.CIFAR10(..., transform=transforms.Compose([...]))
# 2) DataLoader(train_ds, batch_size=64, shuffle=True)   # shuffle only the training set
# 3) Model: class CNN(nn.Module) with __init__ (layers) and forward (data flow)
# 4) Loop:
model.train()
for x, y in train_loader:
    x, y = x.to(device), y.to(device)
    logits = model(x)
    loss = criterion(logits, y)
    optimizer.zero_grad(); loss.backward(); optimizer.step()
model.eval()
with torch.no_grad():
    ...  # validation: no backward, no optimizer step
```

Labs: [`Day1_2_Image_Classification_CNN_And_AlexNet_CIFAR10`](../../labs/advanced-stage/day1/Day1_2_Image_Classification_CNN_And_AlexNet_CIFAR10.ipynb).
The 2026 version also trains an AlexNet adapted to 32×32 inputs, so you can compare a small CNN
with a deeper classic architecture.

## 5. Autoencoders

- **Encoder** compresses `x` → latent `z` (size `encoding_dim`), **decoder** reconstructs `x̂`.
- Trained with **reconstruction loss** (`nn.MSELoss` in the lab). It is unsupervised, because the labels are ignored.
- Smaller `encoding_dim` → blurrier reconstructions but a more compressed representation. The lab's
  exercise asks you to vary it and compare.
- The 2026 lab adds **dropout** inside the encoder and decoder as regularisation.
- Uses: dimensionality reduction, denoising, anomaly detection (high reconstruction error = anomaly),
  colorisation, super-resolution.
- Limitation: the latent space is not organised, so sampling a random `z` gives garbage. This is the
  motivation for **VAEs** (CV 10 deck), which are covered later in the Summer program.

Lab: [`Day1_3_Image_Generation_AE_MNIST`](../../labs/advanced-stage/day1/Day1_3_Image_Generation_AE_MNIST.ipynb).

## 6. Industry case studies (new in 2026 slides)

Pipeline corrosion and defect analysis, equipment defect classification, and oil-spill detection are
CV classification and detection problems that show up in Saudi industry.

## Common mistakes

- Applying `softmax` before `CrossEntropyLoss`. Pass raw logits.
- Forgetting `optimizer.zero_grad()`, which makes gradients accumulate across batches.
- Validation without `model.eval()` / `torch.no_grad()`, which leaves dropout and batch-norm in training mode.
- Hard-coding the flatten size wrong. Print `x.shape` before the first `Linear`, or use `nn.LazyLinear`.

## Practice

- [`Day1_Exercise`](../../labs/advanced-stage/day1/Day1_Exercise.ipynb): CNN from scratch on Fashion-MNIST, plus a confusion matrix.
