# What changed since the February 2025 Advanced-stage materials

Checked on 1 December 2026 against the two official KAUST Academy sources:

| Source | What it is | Snapshot used |
|---|---|---|
| [`KAUST_Academy_2026_Advanced_AI`](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI) ([site](https://kaust-academy.github.io/KAUST_Academy_2026_Advanced_AI/)) | The newest run of **Stage 3, Advanced AI** (taught 2–7 Feb 2026) | commit `d908724`, 7 Feb 2026 |
| [`Artificial-Intelligence-Courses`](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses) | The master repo for all five KAUST Academy AI courses (79 decks, 306 notebooks) | v0.2.15, commit `f01cd23`, 17 Nov 2026 |

Re-check anytime: `./scripts/fetch_official.sh && python3 scripts/check_updates.py`.

## The 2026 Stage 3 schedule

| Day | Topic | Slides (2026) |
|---|---|---|
| 1 | Introduction to Computer Vision (CNNs, PyTorch, autoencoders) | [computer_vision_day_1.pdf](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI/blob/main/Slides/computer_vision_day_1.pdf) |
| 2 | Datasets, augmentations & transfer learning | [computer_vision_day_2.pdf](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI/blob/main/Slides/computer_vision_day_2.pdf) |
| 3 | Image segmentation & object detection | [day_3_1 (segmentation)](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI/blob/main/Slides/computer_vision_day_3_1.pdf), [day_3_2 (detection)](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI/blob/main/Slides/computer_vision_day_3_2.pdf) |
| 4 | Final assessment: a coding exam in Colab | — |

## Slides: 2025 → 2026

| Deck | 2025 | 2026 | Added in 2026 |
|---|---:|---:|---|
| Day 1 | 87 pp | 94 pp | Industry case studies: pipeline corrosion & defect analysis, equipment defect classification, oil-spill detection |
| Day 2 | 50 pp | 50 pp | Date only |
| Day 3.1 Segmentation | 37 pp | 41 pp | Mathematical definition of transposed convolution and the **output-size formula** (with dilation and output padding) |
| Day 3.2 Detection | 88 pp | 91 pp | Case study: drainage/pipeline internal defect detection |

The master repo has since grown each of these into a longer deck. Use them to go deeper:
[CV 01](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/01_Introduction_to_Computer_Vision_and_CNNs.pdf) (adds dilated conv and shape tracing),
[CV 02](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/02_Practical_Deep_Learning.pdf) (adds reproducibility, training workflow, metrics),
[CV 03](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/03_CNN_Architectures.pdf) (LeNet → EfficientNet → MobileNet),
[CV 04](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/04_Object_Detection.pdf) (NMS, YOLO v1–v12),
[CV 05](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Computer_Vision/05_Image_Segmentation.pdf) (instance and panoptic segmentation, pose, tracking).

## Labs: 2025 → 2026

All labs in [`labs/advanced-stage/`](../labs/advanced-stage) are the 2026 versions.

**New in 2026**

| Lab | What it is |
|---|---|
| `Day1_2_…CNN_And_AlexNet_CIFAR10` | The CIFAR-10 CNN lab now also trains an **AlexNet adapted to 32×32 inputs** and compares it with the small CNN |
| `Day1_Exercise` | Build a CNN from scratch on **Fashion-MNIST**, then evaluate it with a confusion matrix |
| `Day2_1_Exercise` (+ solution) | Working with different dataset structures: pre-split folders, unsplit folders, CSV labels, and image/mask pairs |
| `Day2_2_Exercise` (+ solution) | Transfer learning with a **pretrained VGG-16** on CIFAR-10 (frozen features, new head) |
| `Day3_1_Exercise` (+ solved) | **Brain-MRI tumour segmentation** (LGG dataset) with an SMP U-Net that uses a pretrained encoder |
| `Dataset_Class_Summary` | A one-notebook reference for writing `Dataset` classes |
| `past-exams-2026/Q1–Q4` (+ solutions) | The **2026** exam, from the master repo: EMNIST transfer learning, potato-disease CNN, SUIM underwater segmentation, colorization `Dataset` |
| `past-exams-2025/Q1–Q3` | The 2025 exam with solutions: EfficientNetV2-M bone-fracture classification (+ K-fold bonus), Arabic handwritten-character image search, multi-class animal-part segmentation |

**Fixes and changes to existing labs**

| Lab | Change |
|---|---|
| Day1_3 Autoencoder (MNIST) | Adds `Dropout2d`/`Dropout` regularisation (`dropout_rate=0.2`) |
| Day2_1, Day2_2, Day3_2_2 | Adds an optional first cell for Colab: `KAGGLEHUB_CACHE=/content/data` |
| Day2_2 Cats & Dogs | Optimizer changed from `Adam` to `AdamW` |
| Day3_1_2 SMP U-Net (floods) | Masks are now remapped to binary {0,1} and resized with **NEAREST** interpolation, so no fake label values appear at mask edges |
| Day3_2_1 Faster R-CNN | Downloads Pascal VOC 2007 from a working mirror, because torchvision's built-in download URL fails |
| Day3_2_2 YOLOv8 | Reloads the **best** checkpoint (`YOLO(model.trainer.best)`) before evaluating |

The 2025 `Day2_3_Exercise` (smoking classifier with ResNet-18) was dropped from the 2026 run. It is
kept here as `Day2_3_Extra_Exercise_Smoking_Classifier.ipynb`, using the copy from the master repo.

## About the sources you asked for

- **Mohamed Eltayeb** (Kaggle Competitions Master, KAUST AI researcher, KAUST Academy TA) is
  credited as contributor on most of these labs. He pins the KAUST Academy Summer 2025 repo on his
  [GitHub](https://github.com/mohammad2012191).
- **The KAUST Academy Telegram group** could not be read for this repo, so nothing here comes from it.
  If an announcement there contradicts this file, trust the announcement and open the two
  official repos above to confirm.
