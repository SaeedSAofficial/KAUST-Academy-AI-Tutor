# Cheat sheet: formulas and PyTorch patterns for the Advanced stage

## Shapes and sizes

| Thing | Formula |
|---|---|
| Conv / pool output | `O = floor((W − K + 2P) / S) + 1` |
| … with dilation `D` | replace `K` by `D·(K−1) + 1` |
| "Same" padding (`S=1`, odd `K`) | `P = (K − 1) / 2` |
| Transposed conv output | `O = (W − 1)·S − 2P + D·(K − 1) + output_padding + 1` |
| Conv2d params | `C_out · C_in · K_h · K_w + C_out` |
| Linear params | `in · out + out` |
| Depthwise-separable cost vs standard | `≈ 1/C_out + 1/K²` |

## Metrics

| Metric | Formula |
|---|---|
| IoU (boxes or masks) | `|A ∩ B| / |A ∪ B|` |
| Dice | `2|A ∩ B| / (|A| + |B|)` |
| Precision / recall | `TP/(TP+FP)` / `TP/(TP+FN)` |
| mAP@0.5:0.95 | mean AP over IoU ∈ {0.50, 0.55, …, 0.95} and over classes |
| Cosine similarity | `a·b / (‖a‖ ‖b‖)` |

## Loss ↔ output ↔ label

| Task | Last layer | Loss | Label dtype/shape |
|---|---|---|---|
| Binary classification | `Linear(…, 1)` (no sigmoid) | `BCEWithLogitsLoss` | `float`, `[B,1]` |
| Multi-class classification | `Linear(…, C)` (no softmax) | `CrossEntropyLoss` | `long`, `[B]` |
| Binary segmentation | `C=1` map | `BCEWithLogitsLoss` (± Dice) | `float`, `[B,1,H,W]` |
| Multi-class segmentation | `C` maps | `CrossEntropyLoss` | `long`, `[B,H,W]`, values `0…C−1` |
| Autoencoder | image-sized output (often sigmoid) | `MSELoss` | the input itself |

## Swapping pretrained heads (torchvision)

```python
from torchvision import models
m = models.resnet18(weights="DEFAULT");          m.fc = nn.Linear(m.fc.in_features, C)
m = models.efficientnet_b0(weights="DEFAULT");   m.classifier[1] = nn.Linear(m.classifier[1].in_features, C)
m = models.vgg16(weights="DEFAULT");             m.classifier[6] = nn.Linear(4096, C)
m = models.efficientnet_v2_m(weights="DEFAULT"); m.classifier[1] = nn.Linear(m.classifier[1].in_features, C)
for p in m.parameters(): p.requires_grad = False   # freeze, then re-create the head so it trains
```

## Train / validate loop (course style)

```python
def train_one_epoch(model, loader, criterion, optimizer):
    model.train(); total, correct, running = 0, 0, 0.0
    for x, y in loader:
        x, y = x.to(device), y.to(device)
        out = model(x); loss = criterion(out, y)
        optimizer.zero_grad(); loss.backward(); optimizer.step()
        running += loss.item() * x.size(0)
        correct += (out.argmax(1) == y).sum().item(); total += y.size(0)
    return running / total, 100 * correct / total

@torch.no_grad()
def validate(model, loader, criterion):
    model.eval(); ...   # same loop without zero_grad / backward / step
```

## Segmentation and detection one-liners

```python
import segmentation_models_pytorch as smp
seg = smp.Unet(encoder_name="resnet18", encoder_weights="imagenet", in_channels=3, classes=5)
mask_tf = transforms.Resize((256, 256), interpolation=transforms.InterpolationMode.NEAREST)

from torchvision.models.detection import fasterrcnn_mobilenet_v3_large_fpn
from torchvision.models.detection.faster_rcnn import FastRCNNPredictor
det = fasterrcnn_mobilenet_v3_large_fpn(weights="DEFAULT")
det.roi_heads.box_predictor = FastRCNNPredictor(det.roi_heads.box_predictor.cls_score.in_features, n_classes + 1)  # +1 background
loader = DataLoader(ds, batch_size=4, collate_fn=lambda b: tuple(zip(*b)))

from ultralytics import YOLO
y = YOLO("yolov8s.pt"); y.train(data="data.yaml", epochs=20, imgsz=640); y = YOLO(y.trainer.best); y.val()
```

## Image search

```python
feats = torch.flatten(backbone.features(x), 1)         # or backbone.classifier = nn.Identity()
z = PCA(n_components=k).fit_transform(all_feats)
sims = cosine_similarity(z, z_query.reshape(1, -1)).ravel()
top5 = sims.argsort()[::-1][:5]
```
