# Summer week 3: Computer Vision III: sequences, transformers, self-supervision

From RNNs to Vision Transformers, then learning without labels. The newest decks go well beyond the 2025 summer.

## Schedule and slides (newest official decks)

| Day | Topic | Decks |
|---|---|---|
| 11 | RNNs (image captioning) | [06 Recurrent Neural Networks](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/06_Recurrent_Neural_Networks.pdf) |
| 12 | Transformers | [07 Transformers](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/07_Transformers.pdf) |
| 13 | Vision Transformers | [08 Vision Transformers](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/08_Vision_Transformers.pdf) |
| 14 | Self-supervised learning | [19 Self Supervised Learning](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/19_Self_Supervised_Learning.pdf) |
| 15 | Contrastive learning, JEPA | [20 Contrastive Learning Methods](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/20_Contrastive_Learning_Methods.pdf), [22 Advanced SSL and JEPA Models](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/22_Advanced_SSL_and_JEPA_Models.pdf) |
| extra | Video, vision+text, foundation models, VLMs, 3D, restoration, world models | [17 Learning from Videos](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/17_Learning_from_Videos.pdf), [18 Video Generation](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/18_Video_Generation.pdf), [21 Vision and Text Integration](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/21_Vision_and_Text_Integration.pdf), [23 Foundation Models](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/23_Foundation_Models.pdf), [25 Vision Language Models](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/25_Vision_Language_Models.pdf), [26 Geometric and 3D Vision](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/26_Geometric_and_3D_Vision.pdf), [27 Image Restoration and Real World Applications](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/27_Image_Restoration_and_Real_World_Applications.pdf), [28 World Models](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/28_World_Models.pdf) |

## Key ideas

- **RNN/LSTM/GRU**: `h_t = f(W_h h_{t−1} + W_x x_t)`. Vanishing gradients motivate LSTM gates (forget, input, output). Captioning = a CNN encoder followed by an LSTM decoder, with teacher forcing during training.
- **Attention**: `Attention(Q,K,V) = softmax(QKᵀ/√d_k) V`. **Multi-head** attention looks at several relations at once. Transformers = attention + MLP + residual connections + LayerNorm + positional encoding.
- **ViT**: split the image into 16×16 patches → linear embedding + position embedding + `[CLS]` token → transformer encoder. It has weak inductive bias, so it needs a lot of data or pretraining (DeiT, Swin with windowed attention).
- **Self-supervised learning**: pretext tasks (rotation, jigsaw, colorisation) → **contrastive** learning (SimCLR: two augmented views, InfoNCE loss, large batches; MoCo: queue + momentum encoder) → **non-contrastive** methods (BYOL/SimSiam: predictor + stop-gradient, no negatives) → **JEPA** (predict *embeddings* of masked regions, not pixels) and **MAE** (reconstruct masked patches).
- **Vision + text**: CLIP's contrastive image–text pretraining gives zero-shot classification. VLMs (LLaVA-style) connect a vision encoder to an LLM.

## Labs

| Lab | Open |
|---|---|
| RNN Image Captioning | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/RNN_Image_Captioning.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/RNN_Image_Captioning.ipynb) |
| Captioning with LSTM + attention | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Image_Captioning_LSTM_and_attention.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Image_Captioning_LSTM_and_attention.ipynb) |
| Transformer image captioning | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Transformer_image_captioning.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Transformer_image_captioning.ipynb) |
| ViT fine-tuning | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/VIT_Fine_Tuning.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/VIT_Fine_Tuning.ipynb) |
| SSL pretext: rotation | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/SSL_PreText_Rotation_with_Exercise.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/SSL_PreText_Rotation_with_Exercise.ipynb) |
| SimCLR | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/SimCLR_New.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/SimCLR_New.ipynb) |
| BYOL | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/BYOL.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/BYOL.ipynb) |
| I-JEPA | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/I_JEPA.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/I_JEPA.ipynb) |
| Video CNN | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Video_CNN.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Video_CNN.ipynb) |
| Foundation Models | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Foundation_Models.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Foundation_Models.ipynb) |
| Segment Anything 3 | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Segment_Anything_3.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Segment_Anything_3.ipynb) |
| Vision-language model | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/VLLM.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/VLLM.ipynb) |
| World Models | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/World_Models.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/World_Models.ipynb) |
| PointNet | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/3D_Point_Cloud_Classification_with_PointNet.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/3D_Point_Cloud_Classification_with_PointNet.ipynb) |
| Stereo matching | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Stereo_Matching_with_a_Learned_Cost_Volume.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Stereo_Matching_with_a_Learned_Cost_Volume.ipynb) |
| Noise2Noise | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Noise2Noise_Denoising_Without_Clean_Images.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Noise2Noise_Denoising_Without_Clean_Images.ipynb) |
| OOD detection | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Out_of_Distribution_Detection_Softmax_vs_Energy.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Computer_Vision/Out_of_Distribution_Detection_Softmax_vs_Energy.ipynb) |

## Homeworks (solutions next to each one in the official repo)

| Homework | Open |
|---|---|
| ViT / Swin homework | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/ViT_Swin_SlidingWindow_Cells_Classification_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/ViT_Swin_SlidingWindow_Cells_Classification_Homework_Assignment.ipynb) |
| CLIP from scratch | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/CLIP_from_Scratch_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/CLIP_from_Scratch_Homework_Assignment.ipynb) |
| Image search with CLIP | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/Image_Search_with_CLIP.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/Image_Search_with_CLIP.ipynb) |
| Video classification | [view](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/Video_Classification_FineTuning_Homework_Assignment.ipynb) · [Colab](https://colab.research.google.com/github/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Labs/Homeworks/CV_Homeworks/Video_Classification_FineTuning_Homework_Assignment.ipynb) |

## Self-check

**1.** Why divide by √d_k in attention?
<details><summary>Answer</summary>

For large d_k the dot products grow large, which saturates the softmax and gives tiny gradients. Scaling keeps the variance about 1.
</details>

**2.** A 224×224 image with 16×16 patches: how many tokens does ViT see (with [CLS])?
<details><summary>Answer</summary>

(224/16)² = 196 patches + 1 = **197** tokens.
</details>

**3.** In SimCLR, what counts as a positive and a negative pair?
<details><summary>Answer</summary>

Positives are two augmentations of the same image. Negatives are every other image in the batch (hence large batches).
</details>

**4.** How does BYOL avoid collapse without negatives?
<details><summary>Answer</summary>

An asymmetric predictor on the online network, plus stop-gradient and an EMA (momentum) target network.
</details>

**5.** What does I-JEPA predict?
<details><summary>Answer</summary>

The latent *embeddings* of masked target blocks from a context block, not pixels, which pushes it towards semantic features.
</details>

Ask the tutor for more: `quiz me on summer week 3`.
