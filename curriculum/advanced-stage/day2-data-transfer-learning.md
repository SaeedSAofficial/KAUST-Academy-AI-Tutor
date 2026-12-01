# Day 2: Datasets, Augmentations, Transfer Learning and Image Search

**Slides:** [2026 Day 2](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI/blob/main/Slides/computer_vision_day_2.pdf) · deeper: [CV 02 Practical DL](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/02_Practical_Deep_Learning.pdf), [CV 03 architectures](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/03_CNN_Architectures.pdf), [CV 24 recognition & retrieval](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/24_Image_Classification_and_Recognition.pdf)
**Summary sheet:** [Day 2 summary](../../summaries/advanced-stage/Day2_Computer_Vision_Summary.pdf)
**Quiz:** [`quizzes/advanced-stage/day2.md`](../../quizzes/advanced-stage/day2.md)

## Learning outcomes

1. Write a custom `Dataset` for any folder or CSV layout, and wrap it in a `DataLoader`.
2. Choose augmentations sensibly, and apply them to the training set only.
3. Fine-tune a pretrained network (EfficientNet, ResNet, VGG) by replacing its head.
4. Explain dropout, batch normalisation and ensembling.
5. Build an image-search engine: pretrained features → PCA → cosine similarity.

## 1. Dataset and DataLoader

| | `Dataset` | `DataLoader` |
|---|---|---|
| Job | Stores samples and returns **one** `(image, label)` | Batches, shuffles, and loads in parallel |
| Must implement | `__len__`, `__getitem__` | nothing; configure `batch_size`, `shuffle`, `num_workers`, `collate_fn` |

```python
class FolderDataset(Dataset):
    def __init__(self, paths, labels, transform=None):
        self.paths, self.labels, self.transform = paths, labels, transform
    def __len__(self):
        return len(self.paths)
    def __getitem__(self, i):
        img = Image.open(self.paths[i]).convert("RGB")   # .convert avoids RGBA/grayscale surprises
        if self.transform: img = self.transform(img)
        return img, self.labels[i]
```

Dataset layouts you must handle (see `Day2_1_Exercise` and [`Dataset_Class_Summary`](../../labs/advanced-stage/day2/Dataset_Class_Summary.ipynb)):

- **Pre-split folders** `train/ val/ test/` with one sub-folder per class: `ImageFolder` works directly.
- **Unsplit folder**: collect paths with `glob`, then split with `train_test_split(..., stratify=labels)`.
- **CSV labels**: read with `pandas`, map class names to indices.
- **Segmentation**: paired image/mask paths. Transform **both** with the same geometry.

Images in a raw folder have different sizes, so `transforms.Resize` is required before batching.

## 2. Augmentation

- Purpose: make the model invariant to nuisance changes and reduce overfitting.
- Typical: `RandomHorizontalFlip`, `RandomRotation`, `RandomResizedCrop`, `ColorJitter`.
- **Train transforms ≠ validation/test transforms.** Augment only the training set. Val/test get just `Resize` + `ToTensor` + `Normalize`.
- Pick augmentations by **error analysis**: augment for the variations the model fails on, and never use ones that change the label (for example, vertical flips on digits like 6 and 9).

## 3. Transfer learning and fine-tuning

- Start from weights trained on **ImageNet**, which already detect edges, textures and parts.
- **Normalise with ImageNet statistics** `mean=[0.485,0.456,0.406]`, `std=[0.229,0.224,0.225]`, because the pretrained filters expect inputs on that scale (explained in the Cats & Dogs lab).
- Replace the head to match your number of classes:

```python
model = torchvision.models.efficientnet_b0(weights="DEFAULT")
model.classifier[1] = nn.Linear(model.classifier[1].in_features, 1)   # binary → BCEWithLogitsLoss
# ResNet:  model.fc = nn.Linear(model.fc.in_features, n_classes)
# VGG-16:  model.classifier[6] = nn.Linear(4096, n_classes)
```

- **Feature extraction vs fine-tuning:** freeze the backbone (`p.requires_grad = False`) when you have little data
  that is similar to ImageNet. Unfreeze everything (with a small learning rate) when you have more data or a different domain.
- Binary task: 1 output + `BCEWithLogitsLoss` (labels as float, shape `[B,1]`). Multi-class: `C` outputs + `CrossEntropyLoss`.
- 2026 Cats & Dogs uses `AdamW` (Adam with decoupled weight decay).

Labs: [`Day2_2_Finetuning_CatsAndDogs`](../../labs/advanced-stage/day2/Day2_2_Finetuning_CatsAndDogs.ipynb),
exercise [`Day2_2_Exercise`](../../labs/advanced-stage/day2/Day2_2_Exercise.ipynb) (VGG-16 on CIFAR-10),
extra [`Day2_3_Extra_Exercise_Smoking_Classifier`](../../labs/advanced-stage/day2/Day2_3_Extra_Exercise_Smoking_Classifier.ipynb) (ResNet-18).

## 4. Regularisation and training tricks

- **Dropout(p)**: randomly zeroes activations during training. At eval time the layer is turned off.
- **Batch Normalisation**: normalises each channel over the batch, then applies learnable scale and shift `γ, β`.
  It allows higher learning rates and stabilises training. It behaves differently in `train()` and `eval()` mode.
- **Ensembling**: *hard voting* (majority class) or *soft voting* (average the probabilities, then argmax).
- **Reproducibility** (in CV 02): seed `random`, `numpy` and `torch`; seed DataLoader workers; pin library versions; save checkpoints.

## 5. Classic architectures you are expected to recognise (CV 03)

LeNet-5 → AlexNet (ReLU, dropout, GPUs) → VGG (stacks of 3×3 convs) → Inception (parallel branches) →
**ResNet** (skip connections fix degradation in very deep nets) → **EfficientNet** (compound scaling of
depth, width and resolution, B0→B7) → **MobileNet** (depthwise-separable convs, much cheaper).

## 6. Image search (retrieval)

Pipeline in [`Day2_4_Image_Search_EfficientNetV2`](../../labs/advanced-stage/day2/Day2_4_Image_Search_EfficientNetV2.ipynb):

1. Skip the classifier: the lab calls `efficientnet.features(x)` and then `torch.flatten(..., 1)`, so you get a
   feature vector instead of class scores. Setting `model.classifier = nn.Identity()` is an equivalent trick.
2. Extract features for every database image (`model.eval()`, `torch.no_grad()`).
3. **PCA** to reduce dimensions (faster, less noisy).
4. **Cosine similarity** `cos(a,b) = a·b / (‖a‖‖b‖)` between the query and all database images, then take the top-k with
   `argsort`. The lab uses `similarities.argsort()[-6:-1][::-1]`, which skips the query itself (it is its own best match).

The 2025 exam Q2 is exactly this with EfficientNet-B3 on Arabic handwritten characters, so practise it.

## Common mistakes

- Augmenting the validation set, or normalising train and val differently.
- Forgetting to change the head's output size, so a 1000-class output is fed to a 2-class loss.
- `BCEWithLogitsLoss` with integer labels or shape `[B]` instead of float `[B,1]`.
- Calling `.convert("RGB")` on masks, which destroys the label values. Masks stay as single-channel.
