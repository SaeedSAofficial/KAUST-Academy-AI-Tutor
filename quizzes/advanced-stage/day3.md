# Day 3 quiz: segmentation and detection

**1.** Box A = `(0,0,4,4)`, box B = `(2,2,6,6)` in `(x_min, y_min, x_max, y_max)`. What is their IoU?
<details><summary>Answer</summary>

Overlap `2×2 = 4`. Union `16 + 16 − 4 = 28`. IoU `= 4/28 ≈ 0.14`.
</details>

**2.** `ConvTranspose2d(k=4, s=2, p=1)` on a `16×16` input. What is the output size?
<details><summary>Answer</summary>

`(16−1)·2 − 2·1 + 1·(4−1) + 0 + 1 = 30 − 2 + 3 + 1 = 32`, so `32×32`.
</details>

**3.** Semantic vs instance segmentation: what does each one output for a photo of three cats?
<details><summary>Answer</summary>

Semantic: one "cat" label on every cat pixel, with no way to tell the cats apart. Instance: three separate masks (cat #1, #2, #3).
</details>

**4.** Why does U-Net need skip connections?
<details><summary>Answer</summary>

Downsampling throws away fine spatial detail. Skips pass high-resolution encoder features straight to the decoder, so boundaries come out sharp.
</details>

**5.** Logits are `[8, 3, 256, 256]`. What shape and dtype must the target for `CrossEntropyLoss` have?
<details><summary>Answer</summary>

`[8, 256, 256]`, dtype `torch.long`, with values in {0, 1, 2}. The labs do `masks.squeeze(1).long()`.
</details>

**6.** Why does the Oxford Pets lab subtract 1 from the masks?
<details><summary>Answer</summary>

The trimap is stored as 1–3, but `CrossEntropyLoss` expects class ids 0 to C−1.
</details>

**7.** Why resize masks with `InterpolationMode.NEAREST`?
<details><summary>Answer</summary>

Bilinear resizing blends neighbouring values and creates labels that don't exist (e.g. 0.5 or 1.5) at the edges. Nearest keeps every pixel a valid class.
</details>

**8.** What did Fast R-CNN fix in R-CNN, and what did Faster R-CNN fix in Fast R-CNN?
<details><summary>Answer</summary>

Fast R-CNN runs the CNN once per image and pools each proposal from the shared feature map (RoI Pool), instead of running one CNN per region. Faster R-CNN replaces the slow external Selective Search with a learned **Region Proposal Network** that uses anchors.
</details>

**9.** Describe NMS in three steps.
<details><summary>Answer</summary>

(1) Sort the boxes by confidence. (2) Keep the top box and remove the remaining boxes of the same class whose IoU with it exceeds a threshold. (3) Repeat with the next remaining box.
</details>

**10.** What does mAP@0.5:0.95 mean?
<details><summary>Answer</summary>

Mean average precision, averaged over IoU thresholds 0.50, 0.55, …, 0.95 (and over classes). It rewards tight localisation, not just a rough hit.
</details>

**11.** Write the YOLO label line for class 2, with a box centred at (320, 240), 64 px wide and 128 px tall, in a 640×480 image.
<details><summary>Answer</summary>

`2 0.5 0.5 0.1 0.2667`: class, then x_c, y_c, w, h, each normalised by the image width or height.
</details>

**12.** Why does the Faster R-CNN lab need a custom `collate_fn`?
<details><summary>Answer</summary>

Each image has a different number of boxes, so the default collate can't stack the targets into one tensor. The custom function returns tuples or lists of images and targets instead.
</details>

**13.** Why does the 2026 YOLO lab call `model = YOLO(model.trainer.best)` before `model.val()`?
<details><summary>Answer</summary>

After training, `model` holds the **last** epoch's weights. Reloading `best.pt` evaluates the checkpoint with the best validation fitness.
</details>
