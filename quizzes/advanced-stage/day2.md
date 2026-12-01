# Day 2 quiz: datasets, augmentation, transfer learning, image search

**1.** Which two methods must every custom `torch.utils.data.Dataset` implement?
<details><summary>Answer</summary>

`__len__` (dataset size) and `__getitem__(idx)` (returns one `(sample, label)`).
</details>

**2.** Should `RandomHorizontalFlip` be in your validation transforms? Why or why not?
<details><summary>Answer</summary>

No. Validation must measure performance on unmodified data, so it gets only deterministic transforms (`Resize`, `ToTensor`, `Normalize`).
</details>

**3.** Why do the fine-tuning labs normalise with `mean=[0.485,0.456,0.406]`, `std=[0.229,0.224,0.225]`?
<details><summary>Answer</summary>

These are the ImageNet channel statistics. The pretrained weights were learned on inputs normalised this way, so your inputs must match.
</details>

**4.** You fine-tune EfficientNet-B0 for cats vs dogs with a single output. Which loss do you use, and what dtype and shape must the labels have?
<details><summary>Answer</summary>

`nn.BCEWithLogitsLoss()`. Labels must be **float** with the same shape as the output, e.g. `[B, 1]` (use `labels.float().unsqueeze(1)`).
</details>

**5.** You have 800 images that look like ImageNet photos. Do you freeze the backbone or fine-tune everything?
<details><summary>Answer</summary>

Freeze the backbone and train the new head first (feature extraction). With so little data, full fine-tuning risks overfitting. You can then unfreeze the last blocks with a small learning rate (partial unfreezing, as the Cats & Dogs lab shows).
</details>

**6.** Three binary classifiers give P(class A) = 0.9, 0.4 and 0.4. What do hard voting and soft voting predict?
<details><summary>Answer</summary>

Hard voting: the votes are A, B, B, so the prediction is **B**. Soft voting: the mean P(A) is `(0.9+0.4+0.4)/3 ≈ 0.57 > 0.5`, so the prediction is **A**.
</details>

**7.** What do BatchNorm's learnable `γ` and `β` add?
<details><summary>Answer</summary>

After normalising to zero mean and unit variance, `γ` (scale) and `β` (shift) let the network recover whatever distribution it actually needs. It could even undo the normalisation.
</details>

**8.** What is the cosine similarity between `[1, 0]` and `[1, 1]`?
<details><summary>Answer</summary>

`1 / (1·√2) ≈ 0.707`.
</details>

**9.** In the image-search lab, why is PCA applied to the EfficientNetV2 features?
<details><summary>Answer</summary>

The flattened features are very high-dimensional. PCA keeps the main directions of variance, which makes similarity search faster and less noisy.
</details>

**10.** What problem did ResNet's skip connections solve?
<details><summary>Answer</summary>

Degradation: very deep plain networks trained *worse* (even on training data) than shallower ones. Learning a residual `F(x)` and outputting `F(x)+x` makes identity mappings easy and lets gradients flow.
</details>

**11.** Why are MobileNets cheap?
<details><summary>Answer</summary>

They use depthwise-separable convolutions: a per-channel `k×k` depthwise conv followed by a `1×1` pointwise conv. Compared with a standard conv, the cost falls by roughly a factor of `1/C_out + 1/k²`.
</details>

**12.** The images are in one folder and the labels in `labels.csv`. Outline your `Dataset.__init__`.
<details><summary>Answer</summary>

Read the CSV with pandas, build the full file paths, map class names to integer ids, and (if there is no split) use `train_test_split(..., stratify=labels)` to create train/val index lists. Store the transform. `__getitem__` opens the image with `.convert("RGB")`, applies the transform and returns `(img, label)`.
</details>
