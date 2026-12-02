# 05 — NumPy for Arrays and pandas for Tables

> **Goal:** Get comfortable with the two core Python libraries for numerical computing (`numpy`) and tabular data (`pandas`).

---

## 1. When to Use Which?

| Library | Core Object | Best For |
| :--- | :--- | :--- |
| **NumPy** (`np`) | `ndarray` (N-dimensional array) | Fast math on homogeneous numeric arrays, vectors, matrices, linear algebra |
| **pandas** (`pd`) | `DataFrame` (table) & `Series` (column) | Loading CSV/JSON/Excel, cleaning mixed-type columns, filtering, grouping, summarizing |

---

## 2. NumPy Essentials

NumPy arrays are fast because all elements share the same type and operations are **vectorized** (no slow Python `for` loops).

```python
import numpy as np

# Create arrays
arr = np.array([10, 20, 30, 40])
zeros = np.zeros((2, 3))
seq = np.arange(0, 10, 2)       # [0, 2, 4, 6, 8]

# Vectorized math
print(arr * 2)                  # [20 40 60 80]
print(arr + 5)                  # [15 25 35 45]

# Indexing & slicing
print(arr[1:3])                 # [20 30]
print(arr[arr > 20])            # [30 40] (boolean filtering)

# Aggregations
print(arr.mean(), arr.sum(), arr.min(), arr.max())
```

---

## 3. pandas Essentials

```python
import pandas as pd

# Create or load a DataFrame
# df = pd.read_csv("data.csv")
df = pd.DataFrame({
    "product": ["Pen", "Book", "Pen", "Bag"],
    "region": ["North", "North", "South", "South"],
    "sales": [10, 25, 15, 40],
    "qty": [2, 1, 3, 2],
})

# Inspect
print(df.head())                # First 5 rows
print(df.shape)                 # (rows, cols)
print(df.describe())            # Summary stats for numeric columns

# Select & filter
print(df["product"])            # Single column (Series)
print(df[df["sales"] > 15])     # Rows where sales > 15

# Create a new column
df["unit_price"] = df["sales"] / df["qty"]

# Group and aggregate
summary = df.groupby("region")["sales"].agg(["count", "sum", "mean"])
print(summary)
```

---

## 4. Common Pitfalls to Avoid
- **Chained indexing warning:** Prefer `df.loc[condition, "col"] = val` instead of `df[condition]["col"] = val`.
- **Silent type issues:** Always check `df.dtypes` after `pd.read_csv()`.
- **Forgetting `inplace` / reassignment:** Most pandas methods return a new DataFrame unless you assign it back (`df = df.dropna()`).

---

## Quick Practice
1. Create a 2D NumPy array of shape `(4, 3)` and compute the mean of each row (`axis=1`) and each column (`axis=0`).
2. In pandas, create a DataFrame with at least 5 rows, filter by a condition, add one calculated column, and run `groupby()`.
