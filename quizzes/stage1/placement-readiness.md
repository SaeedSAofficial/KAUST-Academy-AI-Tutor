# Stage 1 placement-test readiness quiz

The topics mirror the official sample placement test: list copying with slicing, Hessians, writing CSVs, inheritance,
correlation, `zip`, z-score scaling, the characteristic equation and `groupby`. These are practice questions written
for this repo, not the real test.

**1.** What does this print?
```python
a = [1, 2, 3]
b = a[:]
c = a
a.append(4)
print(b, c)
```
<details><summary>Answer</summary>

`[1, 2, 3] [1, 2, 3, 4]`. `a[:]` made a new (shallow) copy, while `c` is just another name for the same list.
</details>

**2.** What does `list(zip([1, 2, 3], ["a", "b"]))` return?
<details><summary>Answer</summary>

`[(1, 'a'), (2, 'b')]`. `zip` stops at the shorter input.
</details>

**3.** Write the rows `["name","score"]` and `["Sara", 95]` to `out.csv` using the `csv` module.
<details><summary>Answer</summary>

```python
import csv
with open("out.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["name", "score"])
    w.writerow(["Sara", 95])
```
</details>

**4.** What does this print?
```python
class Animal:
    def __init__(self, name): self.name = name
    def speak(self): return "..."
class Dog(Animal):
    def speak(self): return self.name + " says woof"
print(Dog("Rex").speak())
```
<details><summary>Answer</summary>

`Rex says woof`. `Dog` inherits `__init__` from `Animal` and overrides `speak`.
</details>

**5.** Compute the Hessian of `f(x, y) = x²y + 3y²`.
<details><summary>Answer</summary>

`f_x = 2xy`, `f_y = x² + 6y`, so `f_xx = 2y`, `f_xy = f_yx = 2x`, `f_yy = 6`.
H = `[[2y, 2x], [2x, 6]]`.
</details>

**6.** Find the eigenvalues of `A = [[2, 1], [1, 2]]`.
<details><summary>Answer</summary>

`det(A − λI) = (2−λ)² − 1 = 0`, so `λ² − 4λ + 3 = 0`, giving `λ = 1` and `λ = 3`.
</details>

**7.** The correlation between two features is r = −0.9. What does that tell you, and what doesn't it tell you?
<details><summary>Answer</summary>

There is a strong negative *linear* relationship: when one goes up, the other tends to go down. It says nothing about causation, and nothing about non-linear relationships.
</details>

**8.** A feature has mean 50 and standard deviation 10. What is the z-score of 65? Why fit the scaler on training data only?
<details><summary>Answer</summary>

`(65 − 50)/10 = 1.5`. Fitting on all the data leaks test-set statistics into training (data leakage), which makes the evaluation optimistic.
</details>

**9.** With a pandas DataFrame `df` (columns `city`, `price`), get the average price per city, sorted from highest to lowest.
<details><summary>Answer</summary>

`df.groupby("city")["price"].mean().sort_values(ascending=False)`
</details>

**10.** Gradient descent on `J(w) = (w − 3)²`, starting at `w = 0` with η = 0.25. What is w after one step?
<details><summary>Answer</summary>

`J'(w) = 2(w − 3) = −6` at w = 0, so `w ← 0 − 0.25·(−6) = 1.5`.
</details>

**11.** `A` is 3×2 and `B` is 2×4. What is the shape of `AB`? Is `BA` defined?
<details><summary>Answer</summary>

`AB` is 3×4. `BA` would be (2×4)(3×2), and the inner dimensions 4 ≠ 3, so it is undefined.
</details>

**12.** A test is 99% sensitive with a 5% false-positive rate, and the disease prevalence is 1%. What is P(disease | positive)?
<details><summary>Answer</summary>

`0.99·0.01 / (0.99·0.01 + 0.05·0.99) = 0.0099 / 0.0594 ≈ 0.167`, so about 17%.
</details>
