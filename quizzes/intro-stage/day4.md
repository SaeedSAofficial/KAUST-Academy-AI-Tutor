# Stage 2 · Day 4 quiz: unsupervised learning

**1.** List the K-means steps.
<details><summary>Answer</summary>

Initialise K centroids → assign each point to its nearest centroid → recompute each centroid as the mean of its points → repeat until the assignments stop changing.
</details>

**2.** How do you choose K?
<details><summary>Answer</summary>

The **elbow method**: plot inertia (within-cluster SSE) against K and pick the bend. Silhouette score and domain knowledge also help.
</details>

**3.** Name two situations where K-means fails.
<details><summary>Answer</summary>

Non-spherical clusters (e.g. moons or rings), clusters of very different sizes or densities, strong outliers, and unscaled features.
</details>

**4.** PCA's first principal component is…
<details><summary>Answer</summary>

The direction of **maximum variance**: the eigenvector of the covariance matrix with the largest eigenvalue.
</details>

**5.** Can you use t-SNE to transform new test points, or trust the distances between clusters on a t-SNE plot?
<details><summary>Answer</summary>

No to both. t-SNE has no transform for new data, and global distances and cluster sizes are not meaningful. Use it for visualisation only.
</details>

**6.** How can an autoencoder detect anomalies?
<details><summary>Answer</summary>

Train it on normal data only. Anomalies reconstruct badly, so a high reconstruction error flags them.
</details>

**7.** PCA on MNIST: 90% of the variance needs about 87 of 784 components. What does that tell you?
<details><summary>Answer</summary>

The pixels are highly redundant, so the data lies close to a much lower-dimensional subspace.
</details>

**8.** Why does an MLP on MNIST flatten the images, and what is lost?
<details><summary>Answer</summary>

`nn.Linear` expects vectors, so 28×28 becomes 784. The 2D spatial structure (which pixels are neighbours) is lost, which is why Stage 3 introduces CNNs.
</details>
