# Stage 2, Day 1: Machine Learning Foundations

**Slides:** [Stage_2_2026_Day1.pdf](../../slides/intro-stage/Stage_2_2026_Day1.pdf) · [Python cheat sheet](../../slides/intro-stage/Python_Cheat_Sheet.pdf) · deeper: [Intro 00](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Introduction_To_AI/00_Introduction_to_Artificial_Intelligence.pdf), [Intro 01](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Introduction_To_AI/01_Data_Science_Foundations.pdf), [Intro 05 preprocessing](https://github.com/KAUST-Academy/Artificial-Intelligence-Courses/blob/main/Lectures/Introduction_To_AI/05_Data_Preprocessing.pdf)
**Summary:** [Day 1 summary](../../summaries/intro-stage/Day_1_Machine_Learning_Foundations_Summary.pdf) · **Quiz:** [`day1.md`](../../quizzes/intro-stage/day1.md)

## 1. What ML is

- Traditional programming: **rules + data → answers**. Machine learning: **data + answers → rules**.
- Data types: **structured** (tables: rows = samples, columns = features; time series) vs **unstructured** (text, images, audio). Deep learning dominates unstructured data.
- Types of learning:
  - **Supervised**: learn `f(x) ≈ y`, either regression (continuous y) or classification (discrete y).
  - **Unsupervised**: clustering, dimensionality reduction.
  - **Reinforcement**: an agent acts in an environment and receives a state and a reward.

## 2. The three pillars of learning

1. **Model** `f_θ` (linear regression, tree, neural net…)
2. **Loss function** `J(θ)`, which measures the error (MSE for regression, cross-entropy for classification)
3. **Optimizer**: a closed-form solution when one exists, otherwise **gradient descent** `θ ← θ − η ∇J(θ)`, repeated until the loss stops improving.

## 3. Main challenges

Too little data, **non-representative data (sampling bias)**, poor-quality data (noise, missing values, outliers), irrelevant features,
**overfitting** (too complex: training is great, test is poor) and **underfitting** (too simple: both are poor).

## 4. Generalisation

- **Splits**: train / validation / test. `train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)`. Stratify keeps the class proportions the same in each split.
- **K-fold cross-validation**: `KFold(n_splits=5, shuffle=True, random_state=42)`; use `StratifiedKFold` for classification. Average the metric over the folds.
- **Metrics**:
  - Regression: MAE, MSE, RMSE, R².
  - Classification: accuracy, precision, recall, F1, and the confusion matrix. Accuracy is misleading on imbalanced data.
- **Fighting overfitting**: more data, simpler models, regularisation, early stopping, cross-validation.

## 5. Data preparation (labs)

| Step | Tools |
|---|---|
| EDA | `df.head/info/describe`, histograms, `value_counts`, correlations |
| Missing values | `dropna(subset=…)`; fill with the median or mode for numeric columns, or `'unknown'` for categories |
| Encoding | `OneHotEncoder` (nominal features, no order), `LabelEncoder` (targets or ordinal features) |
| Scaling | `StandardScaler` (z-score), `MinMaxScaler` (to [0,1]). **Fit on train, transform train and test** |
| Feature engineering | e.g. car age = current year − `year`; dropping leaky or ID columns |

The scikit-learn API pattern: `model = Estimator(params)` → `model.fit(X_train, y_train)` → `model.predict(X_test)`. Transformers use `fit` / `transform`.

## Labs

- [`Day1_Lab1_ScikitLearnBasics`](../../labs/intro-stage/day1/Day1_Lab1_ScikitLearnBasics.ipynb): student habits vs academic performance; encoders, scalers, splits, K-fold, confusion matrix.
- [`Day1_Lab2_EDA_DataPreprocessing`](../../labs/intro-stage/day1/Day1_Lab2_EDA_DataPreprocessing.ipynb): used-car price prediction (Craigslist); full cleaning pipeline → `RandomForestRegressor`, scored with MAE/RMSE and 5-fold CV.
- Exercise [`Day1_exercise`](../../labs/intro-stage/day1/Day1_exercise.ipynb): Pokémon legendary-vs-normal classifier (challenge: F1 > 97%).

## Common mistakes

Scaling before splitting (leakage) · label-encoding a nominal feature, which invents a false order · reporting accuracy on a 95/5 imbalanced dataset · forgetting `random_state`, which makes results irreproducible.
