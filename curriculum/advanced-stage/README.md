# Advanced stage (Stage 3): Computer Vision with PyTorch

This is the newest run of the KAUST Academy AI Specialization **Stage 3 / Advanced AI** (Feb 2026):
three teaching days and a coding exam on day 4. Everything below uses the 2026 materials. See
[`../whats-new.md`](../whats-new.md) for what changed since 2025.

**How to study a day:** read the guide → skim the slides → run the labs in Colab → do the exercise on your own → take the quiz → ask the tutor about whatever you missed.

## Day 1: Intro to CV, CNNs, autoencoders

Guide: [`day1-cv-foundations.md`](day1-cv-foundations.md) · Slides: [computer_vision_day_1.pdf](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI/blob/main/Slides/computer_vision_day_1.pdf) · Quiz: [`day1.md`](../../quizzes/advanced-stage/day1.md)

| Notebook | Open |
|---|---|
| [Lab: PyTorch basics (tensors, reshaping, devices, layers)](../../labs/advanced-stage/day1/Day1_1_Pytorch_Basics.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day1/Day1_1_Pytorch_Basics.ipynb) |
| [Lab: CNN and AlexNet on CIFAR-10](../../labs/advanced-stage/day1/Day1_2_Image_Classification_CNN_And_AlexNet_CIFAR10.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day1/Day1_2_Image_Classification_CNN_And_AlexNet_CIFAR10.ipynb) |
| [Lab: Autoencoder on MNIST](../../labs/advanced-stage/day1/Day1_3_Image_Generation_AE_MNIST.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day1/Day1_3_Image_Generation_AE_MNIST.ipynb) |
| [Exercise: CNN from scratch on Fashion-MNIST](../../labs/advanced-stage/day1/Day1_Exercise.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day1/Day1_Exercise.ipynb) |

## Day 2: Datasets, augmentation, transfer learning

Guide: [`day2-data-transfer-learning.md`](day2-data-transfer-learning.md) · Slides: [computer_vision_day_2.pdf](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI/blob/main/Slides/computer_vision_day_2.pdf) · Quiz: [`day2.md`](../../quizzes/advanced-stage/day2.md)

| Notebook | Open |
|---|---|
| [Lab: custom Dataset class and augmentations](../../labs/advanced-stage/day2/Day2_1_Dataset_Augmentations_Basics.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day2/Day2_1_Dataset_Augmentations_Basics.ipynb) |
| [Exercise: different dataset structures](../../labs/advanced-stage/day2/Day2_1_Exercise.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day2/Day2_1_Exercise.ipynb) |
| [Solution](../../labs/advanced-stage/day2/Day2_1_Exercise_Solution.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day2/Day2_1_Exercise_Solution.ipynb) |
| [Lab: fine-tuning EfficientNet-B0 (cats vs dogs)](../../labs/advanced-stage/day2/Day2_2_Finetuning_CatsAndDogs.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day2/Day2_2_Finetuning_CatsAndDogs.ipynb) |
| [Exercise: transfer learning with VGG-16 on CIFAR-10](../../labs/advanced-stage/day2/Day2_2_Exercise.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day2/Day2_2_Exercise.ipynb) |
| [Solution](../../labs/advanced-stage/day2/Day2_2_Exercise_Solution.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day2/Day2_2_Exercise_Solution.ipynb) |
| [Extra (2025): smoking classifier with ResNet-18](../../labs/advanced-stage/day2/Day2_3_Extra_Exercise_Smoking_Classifier.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day2/Day2_3_Extra_Exercise_Smoking_Classifier.ipynb) |
| [Lab: image search (EfficientNetV2 + PCA + cosine similarity)](../../labs/advanced-stage/day2/Day2_4_Image_Search_EfficientNetV2.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day2/Day2_4_Image_Search_EfficientNetV2.ipynb) |
| [Reference: Dataset class patterns](../../labs/advanced-stage/day2/Dataset_Class_Summary.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day2/Dataset_Class_Summary.ipynb) |

## Day 3: Segmentation and object detection

Guide: [`day3-segmentation-detection.md`](day3-segmentation-detection.md) · Slides: [computer_vision_day_3_1.pdf](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI/blob/main/Slides/computer_vision_day_3_1.pdf), [computer_vision_day_3_2.pdf](https://github.com/KAUST-Academy/KAUST_Academy_2026_Advanced_AI/blob/main/Slides/computer_vision_day_3_2.pdf) · Quiz: [`day3.md`](../../quizzes/advanced-stage/day3.md)

| Notebook | Open |
|---|---|
| [Lab: U-Net from scratch (Oxford Pets)](../../labs/advanced-stage/day3/Day3_1_1_Image_Segmentation_Custom_UNet.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day3/Day3_1_1_Image_Segmentation_Custom_UNet.ipynb) |
| [Lab: pretrained-encoder U-Net (flood areas)](../../labs/advanced-stage/day3/Day3_1_2_Image_Segmentation_SMP_UNet.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day3/Day3_1_2_Image_Segmentation_SMP_UNet.ipynb) |
| [Exercise: brain-MRI tumour segmentation](../../labs/advanced-stage/day3/Day3_1_Exercise.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day3/Day3_1_Exercise.ipynb) |
| [Solution](../../labs/advanced-stage/day3/Day3_1_Exercise_Solved.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day3/Day3_1_Exercise_Solved.ipynb) |
| [Lab: Faster R-CNN on Pascal VOC](../../labs/advanced-stage/day3/Day3_2_1_Object_Detection_FasterRCNN.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day3/Day3_2_1_Object_Detection_FasterRCNN.ipynb) |
| [Lab: YOLOv8 wind-turbine detection](../../labs/advanced-stage/day3/Day3_2_2_Object_Detection_Yolo.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/day3/Day3_2_2_Object_Detection_Yolo.ipynb) |

## Day 4: Final assessment (exam)

The 2026 exam day linked an answer form and four Colab notebooks (see the [day 4 page](https://kaust-academy.github.io/KAUST_Academy_2026_Advanced_AI/day4.html)).
The 2025 exam shows the format: coding questions in the same style as the labs (build a `Dataset` → fine-tune or extract features → train/validate → plot).
The 2025 exam with solutions is below. Attempt each question **without** opening the solution first. Copy the notebook, delete the solution cells, and time yourself.

| Question | Open |
|---|---|
| [Q1: fine-tune EfficientNetV2-M for bone-fracture X-rays (12 classes), K-fold bonus](../../labs/advanced-stage/past-exams-2025/Q1_2025_Solution.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/past-exams-2025/Q1_2025_Solution.ipynb) |
| [Q2: Arabic handwritten-character image search (EfficientNet-B3, top-5 cosine)](../../labs/advanced-stage/past-exams-2025/Q2_2025_Solution.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/past-exams-2025/Q2_2025_Solution.ipynb) |
| [Q3: multi-class animal-part segmentation (SMP U-Net, ResNet-18 encoder)](../../labs/advanced-stage/past-exams-2025/Q3_2025_Solution.ipynb) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SaeedSAofficial/KAUST-Academy-AI-Tutor/blob/main/labs/advanced-stage/past-exams-2025/Q3_2025_Solution.ipynb) |

**Exam checklist:** custom `Dataset` (folder / CSV / mask pairs) · `DataLoader` · swap the pretrained head (EfficientNet `classifier[1]`, ResNet `fc`, VGG `classifier[6]`) · `BCEWithLogitsLoss` vs `CrossEntropyLoss` · train/val loops with `model.train()`/`model.eval()` · loss and accuracy plots · feature extraction + cosine top-k · `smp.Unet(encoder_name=..., classes=...)` · masks resized with NEAREST · K-fold with `sklearn.model_selection.KFold`.

Ask the tutor: `give me a mock exam for Stage 3`. It will write three fresh questions in this style and grade your answers.
