# 02 — Vectors and Matrices as Collections of Values

> **Goal:** Understand vectors and matrices as structured lists/tables of numbers, and learn the basic operations used in data and AI.

---

## 1. What Is a Vector?

A **vector** is an ordered list of numbers (1D). In data and ML, a vector often represents **one data point** (a row of features) or **one feature** (a column of values).

$$\mathbf{v} = [3, 5, 2]$$

- **Length / Dimension:** Number of elements in the vector (here, 3).
- **Geometric view:** A point or arrow in space.

### Common Vector Operations
Given $\mathbf{a} = [1, 2, 3]$ and $\mathbf{b} = [4, 5, 6]$:

- **Element-wise addition:** $\mathbf{a} + \mathbf{b} = [1+4, 2+5, 3+6] = [5, 7, 9]$
- **Scalar multiplication:** $2 \cdot \mathbf{a} = [2, 4, 6]$
- **Dot product:** Multiply matching elements and sum them up:
  $$\mathbf{a} \cdot \mathbf{b} = (1 \times 4) + (2 \times 5) + (3 \times 6) = 4 + 10 + 18 = 32$$
  > **Why it matters:** The dot product measures similarity/alignment and is the core operation in linear regression and neural networks (weighted sums).

---

## 2. What Is a Matrix?

A **matrix** is a 2D grid of numbers arranged in **rows and columns**. In tabular data, rows are usually samples (records) and columns are features.

$$M = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}$$

- **Shape:** `(rows, columns)` — here $M$ has shape `(2, 3)` (2 rows, 3 columns).

### Common Matrix Operations
- **Transpose ($M^T$):** Flip rows and columns. A `(2, 3)` matrix becomes `(3, 2)`:
  $$M^T = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}$$
- **Element-wise addition / scaling:** Same as vectors, works when shapes match.
- **Matrix multiplication ($A \times B$):** Combines rows of $A$ with columns of $B$ using dot products.
  - **Shape rule:** `(m, n) @ (n, p) -> (m, p)`. The inner dimensions (`n`) must match!

---

## 3. In Python (with NumPy)

```python
import numpy as np

# Vectors (1D arrays)
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("a + b:", a + b)           # [5 7 9]
print("2 * a:", 2 * a)           # [2 4 6]
print("dot:", np.dot(a, b))      # 32

# Matrix (2D array)
M = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print("Shape:", M.shape)         # (2, 3)
print("Transpose:\n", M.T)       # shape (3, 2)
print("M @ b:", M @ b)           # [32 77]
```

---

## Quick Practice
1. Represent 3 houses using a `(3, 2)` matrix where columns are `[size_sqft, bedrooms]`.
2. Multiply that matrix by a weight vector `[150, 10000]` to estimate prices using `M @ weights`.
