# 01 — Algebra, Functions, and Reading Charts

> **Goal:** Understand how numbers relate to each other using equations and functions, and learn how to read and interpret common data charts.

---

## 1. Algebra Basics

Algebra uses **variables** (letters like $x, y, m, b$) to represent unknown or changing values.

### Linear Equations
The most common equation in data and machine learning is a straight line:

$$y = m x + b$$

- **$x$**: Input (independent variable / feature)
- **$y$**: Output (dependent variable / target)
- **$m$**: **Slope** — how much $y$ changes when $x$ increases by $1$
- **$b$**: **Intercept** — the value of $y$ when $x = 0$

**Example:** Suppose a delivery costs a \$5 base fee plus \$2 per km:
$$\text{cost} = 2 \cdot \text{distance} + 5$$
For $10\text{ km}$, $\text{cost} = 2(10) + 5 = 25$.

---

## 2. Functions

A **function** $f(x)$ takes an input $x$, applies a rule, and returns an output $y$.

- **Linear:** $f(x) = 2x + 1$ (constant rate of change)
- **Quadratic:** $f(x) = x^2$ (curved, U-shaped; common in loss functions like squared error)
- **Exponential:** $f(x) = 2^x$ (grows or decays rapidly)
- **Logarithmic:** $f(x) = \log(x)$ (grows slowly; useful for skewed data like prices or populations)

### In Python
```python
def linear_model(x, m=2, b=5):
    return m * x + b

print(linear_model(10))  # 25
```

---

## 3. Reading Charts

Charts turn numbers into visual patterns so you can spot trends, comparisons, and outliers quickly.

| Chart Type | Best Used For | What to Look For |
| :--- | :--- | :--- |
| **Line Chart** | Trends over time (e.g., daily sales) | Upward/downward trends, seasonality, sudden spikes/drops |
| **Bar Chart** | Comparing categories (e.g., revenue by product) | Tallest/shortest bars, large gaps between categories |
| **Histogram** | Distribution of one numeric column (e.g., ages) | Center, spread, skew (left/right tail), multiple peaks |
| **Scatter Plot** | Relationship between two numeric columns | Positive/negative correlation, clusters, outliers |
| **Box Plot** | Summary & outliers across groups | Median line, box (middle 50%), whiskers, outlier dots |

### Checklist When Reading Any Chart
1. **Read the title and axes** — What is on the x-axis and y-axis? What are the units?
2. **Check the scale** — Does the y-axis start at 0, or is it zoomed in (which can exaggerate small differences)?
3. **Look for the main pattern** — Is it going up, down, clustered, or flat?
4. **Spot anomalies** — Are there gaps, sudden jumps, or isolated points (outliers)?

---

## Quick Practice
1. Write a Python function for $f(x) = 3x - 4$ and print outputs for $x = 0, 1, 2, 3, 4$.
2. Look at any news or Kaggle chart and answer the 4 questions in the checklist above.
