# Day 1 quiz: CV foundations, CNNs, autoencoders

Try each question before opening the answer. Ask the tutor `quiz me on day 1` for an interactive version.

**1.** Input `3×64×64`, layer `nn.Conv2d(3, 16, kernel_size=5, stride=1, padding=2)`. What is the output shape, and how many parameters does the layer have?
<details><summary>Answer</summary>

`16×64×64`, because `(64 − 5 + 4)/1 + 1 = 64`. Parameters: `16·(3·5·5) + 16 = 1,216`.
</details>

**2.** A `32×32` feature map passes through `Conv2d(k=3, s=2, p=1)`. What is the spatial size?
<details><summary>Answer</summary>

`floor((32 − 3 + 2)/2) + 1 = floor(15.5) + 1 = 16`, so `16×16`.
</details>

**3.** How many learnable parameters does `nn.MaxPool2d(2, 2)` have?
<details><summary>Answer</summary>

Zero. Pooling is a fixed operation (max or average) with no weights.
</details>

**4.** Your model ends with `nn.Softmax(dim=1)` and you train with `nn.CrossEntropyLoss`. What's wrong?
<details><summary>Answer</summary>

`CrossEntropyLoss` already applies `log_softmax`. Applying softmax twice squashes the gradients and slows or breaks learning. Output raw logits.
</details>

**5.** A batch loaded from numpy has shape `[32, 28, 28, 3]`. Which call makes it PyTorch-ready?
<details><summary>Answer</summary>

`x.permute(0, 3, 1, 2)` gives `[32, 3, 28, 28]`, i.e. `[B, C, H, W]`.
</details>

**6.** What is the effective kernel size of a `3×3` convolution with `dilation=2`?
<details><summary>Answer</summary>

`D·(K−1)+1 = 2·2+1 = 5`, so it sees a `5×5` area with only 9 weights.
</details>

**7.** A feature map `[64, 128, 4, 4]` goes into `nn.Linear`. What `in_features` do you need?
<details><summary>Answer</summary>

`128·4·4 = 2048`. After `x.flatten(1)` the shape is `[64, 2048]`.
</details>

**8.** Give two things that change when you call `model.eval()`.
<details><summary>Answer</summary>

Dropout is turned off, and BatchNorm uses its running mean and variance instead of the batch statistics. (`eval()` does **not** turn off gradients. Use `torch.no_grad()` for that.)
</details>

**9.** You get `RuntimeError: Expected all tensors to be on the same device`. What's the usual fix?
<details><summary>Answer</summary>

Move both the model (`model.to(device)`) and every batch (`x, y = x.to(device), y.to(device)`) to the same device inside the loop.
</details>

**10.** Does the MNIST autoencoder use the digit labels during training? What loss does it use?
<details><summary>Answer</summary>

No, it is unsupervised: the target is the input image itself. Loss: `nn.MSELoss()` between the reconstruction and the input.
</details>

**11.** In the AE lab, what happens when you shrink `encoding_dim` from 32 to 2?
<details><summary>Answer</summary>

The bottleneck carries less information, so reconstructions get blurrier. In exchange you get a very compact latent space (which you can plot in 2D).
</details>

**12.** Why can't you sample a random latent vector from a plain autoencoder to generate new digits?
<details><summary>Answer</summary>

Its latent space isn't regularised. Codes sit in scattered regions, so a random `z` usually decodes to garbage. VAEs fix this by pushing the latent distribution towards `N(0, I)` with a KL term.
</details>
