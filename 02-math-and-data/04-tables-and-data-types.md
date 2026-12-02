# 04 — Tables, Columns, Missing Values, and Data Types

> **Goal:** Understand how tabular data is structured, how to spot data type issues, and how to handle missing values cleanly.

---

## 1. Tables and Columns

Most real-world structured data comes in **tables** (CSVs, Excel sheets, SQL tables, DataFrames):

- **Rows (Records / Samples):** Each row represents one entity or observation (e.g., one customer, one order).
- **Columns (Fields / Features):** Each column represents one attribute of that entity (e.g., `age`, `city`, `price`).

| id | name | age | city | signup_date | spent |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Asha | 29 | Mumbai | 2025-01-10 | 120.50 |
| 2 | Ravi | *NaN* | Delhi | 2025-01-12 | 85.00 |
| 3 | Sara | 34 | *None* | 2025-01-15 | "N/A" |

---

## 2. Common Data Types

Using the right data type prevents bugs and makes calculations possible:

| Type | Examples | Notes |
| :--- | :--- | :--- |
| **Integer (`int`)** | `1, 29, -5` | Whole numbers; good for counts and IDs |
| **Float (`float`)** | `120.50, 3.14` | Decimal numbers; also used when missing values (`NaN`) appear in numeric columns |
| **String (`str` / `object`)** | `"Mumbai", "N/A"` | Text; watch out for numbers stored as strings (e.g., `"120.50"`) |
| **Boolean (`bool`)** | `True, False` | Binary flags (e.g., `is_active`) |
| **Datetime (`datetime64`)** | `2025-01-10` | Dates/times; enables sorting, filtering by month/year, and date math |
| **Category (`category`)** | `"low", "medium", "high"` | Fixed set of repeating labels; saves memory |

> **Common Trap:** One bad string like `"N/A"` or `"$120"` in a numeric column forces the entire column to be read as text (`object`), breaking `mean()` or `sum()`.

---

## 3. Missing Values

Missing data is usually represented as `NaN` (Not a Number), `None`, or `null` — or disguised as `""`, `"N/A"`, `"?"`, or `-1`.

### How to Handle Missing Values
1. **Inspect first:** Count how many values are missing per column and check *why* they might be missing.
2. **Drop:** Remove rows (`dropna()`) or columns if only a few rows are affected or a column is mostly empty.
3. **Fill (Impute):**
   - Numeric columns: fill with **median** (safer with outliers) or **mean**, or `0` if missing means "none".
   - Categorical/text columns: fill with the **mode** (most frequent value) or `"Unknown"`.
4. **Flag:** Sometimes *being missing* is useful information itself — add a boolean column like `age_missing = True/False`.

---

## 4. In Python (with pandas)

```python
import pandas as pd

df = pd.DataFrame({
    "name": ["Asha", "Ravi", "Sara"],
    "age": [29, None, 34],
    "spent": ["120.50", "85.00", "N/A"],
})

# Inspect types and missing values
print(df.dtypes)
print(df.isna().sum())

# Convert 'spent' to numeric (bad values like "N/A" become NaN)
df["spent"] = pd.to_numeric(df["spent"], errors="coerce")

# Fill missing values
df["age"] = df["age"].fillna(df["age"].median())
df["spent"] = df["spent"].fillna(0)
print(df)
```

---

## Quick Practice
1. Load any small CSV and inspect `df.info()` and `df.isna().sum()`.
2. Find one column with a wrong type or missing values and fix it.
