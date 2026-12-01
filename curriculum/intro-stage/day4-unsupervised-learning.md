# Stage 2, Day 4: Unsupervised Learning (+ images with PyTorch)

**Slides:** [Stage_2_2026_Day4.pdf](../../slides/intro-stage/Stage_2_2026_Day4.pdf) · deeper: [Intro 04](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Introduction_To_AI/04_Unsupervised_Learning.pdf)
**Summary:** [Day 4 summary](../../summaries/intro-stage/Day_4_Unsupervised_Learning_Summary.pdf) · **Quiz:** [`day4.md`](../../quizzes/intro-stage/day4.md)

## 1. Why unsupervised

Labels are expensive and most real data is unlabelled. The four tasks are **clustering**, **dimensionality reduction**, **anomaly detection** and **generation**.

## 2. K-Means

1. Initialise K centroids. 2. Assign each point to its nearest centroid. 3. Move each centroid to the mean of its points. 4. Repeat until nothing changes.

- It minimises the within-cluster sum of squares (inertia). Choose K with the **elbow method** (inertia vs K).
- Use `n_init=10` restarts, because the result depends on the initialisation.
- **Limitations**: it assumes spherical, similar-sized clusters, is sensitive to outliers and scaling, and needs K up front.
  Alternatives include hierarchical clustering and DBSCAN.
- Example from the slides: customer segmentation into inactive, bargain-hunter, big-spender and loyal groups.

## 3. PCA

1. Centre the data. 2. Compute the covariance matrix. 3. Find its eigenvectors (principal components) ordered by eigenvalue (variance explained). 4. Project onto the top k.

- Linear, fast and invertible. Use the cumulative explained-variance curve to choose k. The MNIST lab finds the k that keeps a target share of the variance.
- Uses: compression, de-noising, visualisation, and speeding up later models.

## 4. t-SNE

Non-linear embedding into 2D/3D that **preserves local neighbourhoods**. It is good for visualisation only:
distances between clusters and cluster sizes are not meaningful, it is slow, and it has no `transform` for new points. `perplexity` is roughly the effective number of neighbours.

## 5. Autoencoders

Encoder → bottleneck `z` → decoder, trained to reconstruct the input with MSE. Uses: non-linear compression,
denoising, anomaly detection (high reconstruction error = anomaly), and a first step towards generative models. VAEs come in the Summer program.

## 6. Images in PyTorch

An image is a tensor `[C, H, W]`. An MLP must flatten it (28×28 → 784), which throws away the spatial structure. That is the motivation for CNNs in Stage 3.

## Labs

- [`Day4_Lab1_Images_with_PyTorch`](../../labs/intro-stage/day4/Day4_Lab1_Images_with_PyTorch.ipynb): MNIST with a 3-layer MLP, `CrossEntropyLoss`, Adam; save and load.
- [`Day4_Lab2_UnsupervisedLearning`](../../labs/intro-stage/day4/Day4_Lab2_UnsupervisedLearning.ipynb): MNIST with PCA (explained variance), t-SNE, K-Means on PCA vs t-SNE features, and an autoencoder.
- Exercise [`Day4_exercise`](../../labs/intro-stage/day4/Day4_exercise.ipynb): CIFAR-10 with an MLP (then try to beat it).
