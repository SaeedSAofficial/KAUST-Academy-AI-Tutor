# Summer week 1: Computer Vision I: CNN recap and deep unsupervised learning

Builds on Stage 3, then moves from discriminative to **generative** models.

## Schedule and slides (newest official decks)

| Day | Topic | Decks |
|---|---|---|
| 1 | CNN recap | [01 Introduction to Computer Vision and CNNs](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/01_Introduction_to_Computer_Vision_and_CNNs.pdf), [02 Practical Deep Learning](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/02_Practical_Deep_Learning.pdf), [03 CNN Architectures](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/03_CNN_Architectures.pdf) |
| 2 | Deep unsupervised learning overview | [09 Introduction to Deep Unsupervised Learning](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/09_Introduction_to_Deep_Unsupervised_Learning.pdf) |
| 3–4 | Autoencoders and VAEs | [10 Autoencoders and VAE](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/10_Autoencoders_and_VAE.pdf) |
| 5 | Autoregressive models | [11 Autoregressive Models](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/11_Autoregressive_Models.pdf) |

## Key ideas

- **Generative modelling** learns `p(x)` so you can sample new data. Families: autoregressive (exact likelihood), VAEs (lower bound on the likelihood), flows (exact likelihood, invertible), GANs (implicit, adversarial), diffusion (iterative denoising).
- **Autoencoder** = encoder + bottleneck + decoder with a reconstruction loss. The latent space is unstructured, so it can't sample well.
- **VAE**: the encoder outputs `μ, σ`. Sample `z = μ + σ ⊙ ε` with `ε ~ N(0, I)` (the **reparameterisation trick**, so gradients can flow).
  Loss = −**ELBO** = reconstruction + `KL(q(z|x) ‖ N(0,I))`. Known issues: blurry samples (averaging) and prior holes.
  **β-VAE** (β > 1) gives more disentangled latents. **VQ-VAE** uses a discrete codebook, a straight-through gradient, and a codebook + commitment loss, then learns a prior over the codes.
- **Autoregressive**: `p(x) = Π p(x_i | x_<i)`. PixelRNN/**PixelCNN** use **masked convolutions** so each pixel sees only earlier pixels. Likelihood is exact, but sampling is slow (one pixel at a time).

## Labs

| Lab | Open |
|---|---|
| Pytorch Basics | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Pytorch_Basics.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Pytorch_Basics.ipynb) |
| Image Classification CNN CIFAR10 | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Image_Classification_CNN_CIFAR10.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Image_Classification_CNN_CIFAR10.ipynb) |
| Fashion-MNIST CNN from scratch (exercise) | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Fashin_MNIST_CNN_From_Scratch_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Fashin_MNIST_CNN_From_Scratch_Exercise.ipynb) |
| Food images: EDA, dimensionality reduction, clustering | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Introduction_To_AI/Food_Image_EDA_DimReduction_Clustering.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Introduction_To_AI/Food_Image_EDA_DimReduction_Clustering.ipynb) |
| Image Generation AE MNIST | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Image_Generation_AE_MNIST.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Image_Generation_AE_MNIST.ipynb) |
| VAE on anime faces | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Image_Generation_VAE_ANIME.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Image_Generation_VAE_ANIME.ipynb) |
| Anime face Generation VAE | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Anime_face_Generation_VAE.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Anime_face_Generation_VAE.ipynb) |
| PixelCNN on logos | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Pytorch_PixelCNN_Logos.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Pytorch_PixelCNN_Logos.ipynb) |

## Homeworks (solutions next to each one in the official repo)

| Homework | Open |
|---|---|
| VAE homework | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/VAE_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/VAE_Homework_Assignment.ipynb) |
| CNN classification homework | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/Classification_CNN_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/Classification_CNN_Homework_Assignment.ipynb) |

## Self-check

**1.** Why can't you backpropagate through `z ~ N(μ, σ²)` directly, and how does the VAE fix it?
<details><summary>Answer</summary>

Sampling isn't differentiable with respect to μ and σ. Writing `z = μ + σ·ε` with ε ~ N(0,1) moves the randomness into ε, so the gradients flow through μ and σ.
</details>

**2.** What two terms make up the VAE loss?
<details><summary>Answer</summary>

A reconstruction term (e.g. BCE or MSE) plus `KL(q(z|x) ‖ p(z))`, which pulls the posterior towards the prior N(0, I).
</details>

**3.** What does the mask in PixelCNN enforce?
<details><summary>Answer</summary>

Each output pixel depends only on the pixels above and to the left (raster order), so the model is a valid autoregressive factorisation.
</details>

**4.** Trade-off of autoregressive models?
<details><summary>Answer</summary>

Exact likelihood and sharp samples, but slow sequential sampling.
</details>

**5.** What does VQ-VAE's straight-through estimator do?
<details><summary>Answer</summary>

The argmin quantisation isn't differentiable, so the decoder's gradient is copied straight to the encoder output during backprop.
</details>

Ask the tutor for more: `quiz me on summer week 1`.
