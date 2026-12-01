# Summer week 2: Computer Vision II: detection, flows, GANs, diffusion

Object detection at Summer depth, then the three big generative families.

## Schedule and slides (newest official decks)

| Day | Topic | Decks |
|---|---|---|
| 6 | Object detection | [04 Object Detection](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/04_Object_Detection.pdf) |
| 7 | Normalizing flows | [12 Normalizing Flow Models](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/12_Normalizing_Flow_Models.pdf) |
| 8–9 | GANs, conditional GANs, image-to-image | [13 Generative Adversarial Networks](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/13_Generative_Adversarial_Networks.pdf) |
| 10 | Diffusion models (+ advanced generation and Stable Diffusion) | [14 Diffusion Models](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/14_Diffusion_Models.pdf), [15 Advanced Image Generation Models](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/15_Advanced_Image_Generation_Models.pdf), [16 Stable Diffusion](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/16_Stable_Diffusion.pdf) |

## Key ideas

- **Detection** (recap from Stage 3): IoU, NMS, mAP; two-stage R-CNN → Fast → Faster (RPN) → Mask R-CNN; FPN; one-stage YOLO v1→v12; transformer detectors (DETR/RT-DETR: set prediction with Hungarian matching, no NMS).
- **Normalizing flows**: an invertible `x = f(z)` with a tractable Jacobian, giving the exact likelihood `log p(x) = log p(z) + log|det ∂z/∂x|`. Coupling layers (RealNVP/Glow) keep the determinant cheap. **Flow matching** learns a velocity field that carries noise to data.
- **GANs**: a generator G and a discriminator D play the minimax game `min_G max_D E[log D(x)] + E[log(1 − D(G(z)))]`. Use the non-saturating G loss in practice. Failure modes: **mode collapse** and instability (fixes: DCGAN rules, WGAN/gradient penalty, spectral norm).
  **cGAN** conditions on a label. **Pix2Pix** = paired translation (cGAN + L1). **CycleGAN** = unpaired translation with a **cycle-consistency** loss `‖F(G(x)) − x‖`.
- **Diffusion (DDPM)**: the forward process adds Gaussian noise over T steps, `x_t = √ᾱ_t x_0 + √(1−ᾱ_t) ε`; a network learns to predict ε (MSE). Sampling reverses the steps.
  **DDIM** = deterministic, far fewer steps. **Score-based**: learn `∇ log p`. **Latent diffusion / Stable Diffusion** works in a VAE latent space with a U-Net + text cross-attention.
  **Classifier-free guidance**: `ε̂ = ε_uncond + w(ε_cond − ε_uncond)`.

## Labs

| Lab | Open |
|---|---|
| Object Detection FasterRCNN | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Object_Detection_FasterRCNN.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Object_Detection_FasterRCNN.ipynb) |
| Object Detection Yolo | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Object_Detection_Yolo.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Object_Detection_Yolo.ipynb) |
| RT-DETR detection | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Object_Detection_rtdetr.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Object_Detection_rtdetr.ipynb) |
| PPE detection | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Object_Detection_for_PPE.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Object_Detection_for_PPE.ipynb) |
| Normalizing Flow With AutoEncoder | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Normalizing_Flow_With_AutoEncoder.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Normalizing_Flow_With_AutoEncoder.ipynb) |
| Normalizing Flow With AutoEncoder pets | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Normalizing_Flow_With_AutoEncoder_pets.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Normalizing_Flow_With_AutoEncoder_pets.ipynb) |
| Normalizing flows on CIFAR-10 | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/normalizing_flows_cifar10.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/normalizing_flows_cifar10.ipynb) |
| Flow matching (anime) | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/flow_matching_anime.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/flow_matching_anime.ipynb) |
| GANs on anime faces | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/GANs_Anime_updated.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/GANs_Anime_updated.ipynb) |
| Conditional GAN (faces) | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/CGANs_Faces.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/CGANs_Faces.ipynb) |
| Conditional GAN (animals) | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/CGANs_Animals.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/CGANs_Animals.ipynb) |
| CycleGAN Monet ↔ photo | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/CycleGAN_Monet2Photo.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/CycleGAN_Monet2Photo.ipynb) |
| DDPM on anime | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Diffusion_Anime.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Diffusion_Anime.ipynb) |
| DDIM | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/DDIM.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/DDIM.ipynb) |
| Score Based Diffusion Models | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Score_Based_Diffusion_Models.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Score_Based_Diffusion_Models.ipynb) |
| Latent diffusion | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Latent_Diffusion_models%28LDM%29.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Latent_Diffusion_models%28LDM%29.ipynb) |
| Stable Diffusion + classifier-free guidance | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Stable_Diffusion_Latent_Diffusion_Models_Classifer_Free_Guidance.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Stable_Diffusion_Latent_Diffusion_Models_Classifer_Free_Guidance.ipynb) |

## Homeworks (solutions next to each one in the official repo)

| Homework | Open |
|---|---|
| Faster R-CNN homework | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/FasterRCNN_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/FasterRCNN_Homework_Assignment.ipynb) |
| Oriented YOLO homework | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/Oriented_YOLO_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/Oriented_YOLO_Homework_Assignment.ipynb) |
| CycleGAN homework | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/Cycle_GANs_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/Cycle_GANs_Homework_Assignment.ipynb) |
| Pix2Pix homework | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/Image_Translation_using_Conditional_GAN_Pix2Pix_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/Image_Translation_using_Conditional_GAN_Pix2Pix_Homework_Assignment.ipynb) |
| Fine-tune Stable Diffusion | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/Finetuning_Stable_Diffusion.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/Finetuning_Stable_Diffusion.ipynb) |

## Self-check

**1.** Why does CycleGAN need a cycle-consistency loss?
<details><summary>Answer</summary>

With unpaired data, many mappings fool the discriminator. Requiring F(G(x)) ≈ x keeps the content, so only the style changes.
</details>

**2.** What is mode collapse?
<details><summary>Answer</summary>

The generator produces only a few kinds of outputs that fool D, so it ignores the diversity of the data.
</details>

**3.** Why must flow layers be invertible with a cheap Jacobian determinant?
<details><summary>Answer</summary>

The exact likelihood needs `z = f⁻¹(x)` and `log|det J|`. Coupling layers make J triangular, so the determinant is the product of its diagonal.
</details>

**4.** In DDPM training, what does the network predict and with what loss?
<details><summary>Answer</summary>

The noise ε added at a random timestep t, with MSE between the predicted and true ε.
</details>

**5.** What does raising the classifier-free guidance scale w do?
<details><summary>Answer</summary>

Samples follow the prompt more closely but lose diversity (and can look over-saturated when w is very high).
</details>

**6.** What does DETR remove from the detection pipeline?
<details><summary>Answer</summary>

Hand-designed anchors and NMS. It predicts a fixed set of boxes, matched to the ground truth with Hungarian matching.
</details>

Ask the tutor for more: `quiz me on summer week 2`.
