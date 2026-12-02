# 03 — Mean, Median, Range, Variance, and Basic Probability

> **Goal:** Summarize a dataset with key statistics and understand basic probability for reasoning about uncertainty.

---

## 1. Measures of Center (Typical Value)

Suppose our data is: `[10, 12, 15, 15, 18, 100]`

- **Mean (Average):** Sum of all values divided by the count.
  $$\text{Mean} = \frac{10 + 12 + 15 + 15 + 18 + 100}{6} = \frac{170}{6} \approx 28.33$$
  - *Sensitive to outliers* (the `100` pulls the mean up).
- **Median (Middle Value):** Sort the numbers and pick the middle one (or average the two middle ones if even count).
  $$\text{Sorted: } [10, 12, \mathbf{15}, \mathbf{15}, 18, 100] \implies \text{Median} = \frac{15 + 15}{2} = 15$$
  - *Robust to outliers* — better for skewed data like salaries or house prices.

---

## 2. Measures of Spread (Variability)

Knowing the center isn't enough; we also need to know how spread out the values are.

- **Range:** $\max - \min$.
  - For `[10, 12, 15, 15, 18, 100]`: $100 - 10 = 90$.
- **Variance ($\sigma^2$ or $s^2$):** The average of squared differences from the mean.
  - Tells us how far values typically sit from the mean (in squared units).
- **Standard Deviation ($\sigma$ or $s$):** Square root of the variance ($\sqrt{\text{variance}}$).
  - Same units as the original data, making it much easier to interpret.

---

## 3. Basic Probability

Probability measures how likely an event is, on a scale from **$0$ (impossible)** to **$1$ (certain)**.

$$P(\text{Event}) = \frac{\text{Number of favorable outcomes}}{\text{Total number of equally likely outcomes}}$$

### Key Rules
- **Complement:** $P(\text{not } A) = 1 - P(A)$
  - If there is a $0.3$ (30%) chance of rain, there is a $0.7$ (70%) chance of no rain.
- **Independent Events (AND):** $P(A \text{ and } B) = P(A) \times P(B)$
  - Flipping two heads in a row: $0.5 \times 0.5 = 0.25$.
- **Mutually Exclusive Events (OR):** $P(A \text{ or } B) = P(A) + P(B)$
  - Rolling a 1 or a 2 on a 6-sided die: $\frac{1}{6} + \frac{1}{6} = \frac{2}{6} = \frac{1}{3}$.
- **Conditional Probability ($P(A \mid B)$):** Probability of $A$ happening *given* that $B$ already happened.

---

## 4. In Python

```python
import numpy as np

data = np.array([10, 12, 15, 15, 18, 100])

print("Mean:", np.mean(data))             # 28.33...
print("Median:", np.median(data))         # 15.0
print("Range:", np.ptp(data))             # 90 (max - min)
print("Variance:", np.var(data))          # 1031.22...
print("Std Dev:", np.std(data))           # 32.11...
```

---

## Quick Practice
1. Remove the outlier `100` from `data` above and recompute mean, median, and standard deviation. Notice how much each changes.
2. If 20% of emails in a dataset are spam, and 50% of spam emails contain the word "free", what is the probability a random email is spam AND contains "free"?
