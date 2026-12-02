# 06 — Practice: Small Sample Dataset Analysis

> **Goal:** Put everything from `01`–`05` together in one end-to-end mini-project.

From [README.md](file:///d:/AI%20Engineering/02-math-and-data/README.md):
> *Use a small sample dataset. Clean one issue, calculate a few summaries, create a chart, and write what the data cannot tell you.*

---

## Step-by-Step Checklist

### 1. Pick or Create a Small Sample Dataset
Use a small CSV (10–50 rows is plenty) — for example:
- Personal expenses (`date, category, amount, payment_method`)
- Student scores (`name, subject, score, study_hours`)
- Local weather or café sales (`date, item, price, quantity`)

### 2. Inspect & Clean One Issue
Load the CSV with `pandas` and check `df.info()`, `df.head()`, and `df.isna().sum()`. Fix at least one real issue, such as:
- A missing value (`NaN` / empty cell)
- A number stored as text (e.g., `"$12.50"` or `"N/A"`)
- A duplicate row or inconsistent category label (e.g., `"coffee"` vs `"Coffee"`)
- An unparsed date column (`pd.to_datetime(...)`)

### 3. Calculate a Few Summaries
Compute at least 3 meaningful numbers, such as:
- Mean and median of a numeric column (compare them — is the data skewed?)
- Standard deviation or range
- Group-by totals or averages (e.g., average score by subject, total spend by category)

### 4. Create a Chart
Save or display one clear chart using `matplotlib` (or `pandas.DataFrame.plot`):
- Bar chart for category comparisons
- Line chart for trends over time
- Histogram or scatter plot for numeric distributions/relationships

Make sure your chart has a **title**, **axis labels**, and readable ticks.

```python
import matplotlib.pyplot as plt

# Example:
summary.plot(kind="bar", title="Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_by_region.png")
```

### 5. Write What the Data Cannot Tell You
Every dataset has blind spots. Write 3–5 bullet points explaining **limitations**:
- **Missing context:** What happened outside the table (e.g., holidays, discounts, weather)?
- **Selection bias:** Who or what is *not* represented in this sample?
- **Correlation vs. causation:** What relationships might be coincidental or driven by a hidden factor?
- **Sample size / time window:** Is the dataset too small or too short to generalize?

---

## Done When
You have a reproducible script (or notebook), a cleaned summary, one labeled chart, and a short written reflection on the dataset's limitations.
