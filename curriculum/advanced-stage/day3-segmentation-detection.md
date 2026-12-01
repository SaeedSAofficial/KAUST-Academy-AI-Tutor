# Day 3: Image Segmentation and Object Detection

**Slides:** [2026 Day 3.1 segmentation](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI/blob/main/Slides/computer_vision_day_3_1.pdf), [2026 Day 3.2 detection](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI/blob/main/Slides/computer_vision_day_3_2.pdf) · deeper: [CV 05](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/05_Image_Segmentation.pdf), [CV 04](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/04_Object_Detection.pdf)
**Summary sheets:** [Day 3.1](../../summaries/advanced-stage/Day3_1_Computer_Vision_Summary.pdf), [Day 3.2](../../summaries/advanced-stage/Day3_2_Computer_Vision_Summary.pdf)
**Quiz:** [`quizzes/advanced-stage/day3.md`](../../quizzes/advanced-stage/day3.md)

## Part 1: Segmentation

### Task family

| Task | Output | Handles |
|---|---|---|
| Semantic segmentation | a class for **every pixel** | things + stuff, but no separate instances |
| Instance segmentation | a mask per **object instance** | things only (e.g. Mask R-CNN) |
| Panoptic segmentation | every pixel gets a class, plus an instance id for things | both |

*Things* are countable objects (car, person). *Stuff* is amorphous regions (sky, road, grass).

### From classification to dense prediction

1. Sliding a window and classifying each patch works, but it is extremely slow.
2. A fully convolutional net at full resolution keeps all the detail, but it is too expensive.
3. **Downsample, then upsample** (encoder–decoder) is the practical answer.

Upsampling options: nearest/bed-of-nails *unpooling*, *max-unpooling* (remembers the max positions), and the
learnable **transposed convolution**.

**Transposed-conv output size** (new in the 2026 slides; same as PyTorch `ConvTranspose2d`):

```
H_out = (H_in − 1)·S − 2P + D·(K − 1) + output_padding + 1
```

Example: `K=2, S=2, P=0, D=1` doubles the size: `(16−1)·2 + 1 + 1 = 32`.

### U-Net

Downsampling loses spatial detail. U-Net adds **skip connections** that copy encoder feature maps to the
decoder at the same resolution:

- **concatenation** (U-Net style, `torch.cat([up, skip], dim=1)`, which doubles the channels), or
- **addition** (ResNet style, where the shapes must match).

The labs:

- [`Day3_1_1_Image_Segmentation_Custom_UNet`](../../labs/advanced-stage/day3/Day3_1_1_Image_Segmentation_Custom_UNet.ipynb):
  U-Net from scratch on Oxford-IIIT Pets, with four `ConvTranspose2d(k=2, s=2)` up-steps and `torch.cat` skips.
  `out_channels=3` because the trimap has 3 classes (pet, background, border), stored as 1–3. The lab's
  `SubtractOne` target transform shifts them to 0–2, because `CrossEntropyLoss` needs class ids that start at 0.
  Loss: `CrossEntropyLoss` on logits `[B,3,H,W]` against a target `[B,H,W]` (`masks.squeeze(1).long()`).
  Prediction: `argmax(dim=1)`.
- [`Day3_1_2_Image_Segmentation_SMP_UNet`](../../labs/advanced-stage/day3/Day3_1_2_Image_Segmentation_SMP_UNet.ipynb):
  flood-area segmentation with `segmentation_models_pytorch`:

```python
import segmentation_models_pytorch as smp
model = smp.Unet(encoder_name="efficientnet-b0", encoder_weights="imagenet", in_channels=3, classes=1)
```

The 2026 fix to know: resize masks with `InterpolationMode.NEAREST` and remap them to {0,1}.
Bilinear resizing invents in-between values on mask edges, which are not valid labels.

Exercise: [`Day3_1_Exercise`](../../labs/advanced-stage/day3/Day3_1_Exercise.ipynb), brain-MRI tumour segmentation (LGG) with an SMP U-Net.

### Metrics

Pixel accuracy is misleading when the classes are imbalanced. Prefer **IoU / Jaccard** `|A∩B| / |A∪B|` and
**Dice** `2|A∩B| / (|A|+|B|)` per class, averaged into mIoU.

## Part 2: Object detection

### Problem

Output a **variable number** of objects, each with a **class label** and a **box** `(x, y, w, h)` or
`(x_min, y_min, x_max, y_max)`. It usually needs higher resolution than classification does.

### IoU and NMS

- **IoU** = area of overlap / area of union. A prediction is a true positive if IoU ≥ threshold (often 0.5).
- **Non-Max Suppression**: sort boxes by score, keep the best one, drop the others of the same class with IoU > threshold, and repeat.
- **mAP@0.5** = mean over classes of the area under the precision–recall curve at IoU 0.5.
  **mAP@0.5:0.95** averages over IoU thresholds 0.50, 0.55, …, 0.95 (the COCO metric). The Faster R-CNN lab uses `torchmetrics.detection.MeanAveragePrecision`.

### Two-stage: the R-CNN family

| Model | Idea | Bottleneck it fixed |
|---|---|---|
| R-CNN | ~2000 Selective Search proposals → warp → CNN per region → SVM + box regression | — (very slow) |
| Fast R-CNN | run the CNN **once** on the image, **RoI Pool** the features for each proposal | repeated CNN passes |
| Faster R-CNN | a **Region Proposal Network** with anchors predicts the proposals from the shared features | Selective Search on the CPU |
| Mask R-CNN | Faster R-CNN + a mask head (**RoI Align**) | instance segmentation |

Scale is handled with an image pyramid (slow) or a **Feature Pyramid Network** (FPN, multi-scale features).

Lab [`Day3_2_1_Object_Detection_FasterRCNN`](../../labs/advanced-stage/day3/Day3_2_1_Object_Detection_FasterRCNN.ipynb):
`fasterrcnn_mobilenet_v3_large_fpn` on Pascal VOC 2007. Key points:

- A **custom `collate_fn`** (`lambda b: tuple(zip(*b))`) is needed because images have different numbers of boxes,
  so they can't be stacked into one tensor.
- Targets are a list of dicts `{"boxes": FloatTensor[N,4], "labels": Int64Tensor[N]}`.
- The head is replaced with `FastRCNNPredictor(in_features, num_classes)`.
- In `train()` mode the model returns a **dict of losses** (the lab sums them). In `eval()` mode it returns a list of
  `{"boxes", "labels", "scores"}`. The lab keeps predictions with score ≥ 0.8 for plotting.
- **Note, beyond the lab:** torchvision detection models reserve **label 0 for background**, so `num_classes`
  should be "real classes + 1". The lab maps `aeroplane → 0` and sets `num_classes = 20`, so aeroplanes
  are effectively treated as background. If you reuse this code, shift the labels to 1–20 and use `num_classes = 21`.

### One-stage: YOLO

YOLO splits the image into an `S×S` grid and predicts the boxes, objectness and class scores for each cell in **one pass**.
It is very fast but historically weaker on small or crowded objects. The family runs v1 → v8 (anchor-free, Ultralytics)
→ v9–v12 in the newer decks.

Lab [`Day3_2_2_Object_Detection_Yolo`](../../labs/advanced-stage/day3/Day3_2_2_Object_Detection_Yolo.ipynb): wind-turbine detection.

- The dataset folder has `images/` and `labels/` with `train/val/test` splits, plus a `data.yaml` (paths, `nc`, `names`).
- A label line is `class x_center y_center width height`, all **normalised to [0,1]**.
- `model = YOLO("yolov8s.pt"); model.train(data="data.yaml", epochs=..., imgsz=...)`, then (2026 fix) `model = YOLO(model.trainer.best)` before `model.val()`.

## Common mistakes

- Segmentation masks resized with bilinear interpolation, or saved as RGB.
- Using `CrossEntropyLoss` with a target of shape `[B,1,H,W]`. It must be `[B,H,W]` and `long`.
- Faster R-CNN: `num_classes` without the background, or boxes with `x_max ≤ x_min` (which gives NaN losses).
- YOLO: labels in pixel coordinates instead of normalised ones, or class ids that don't match `names` in `data.yaml`.
