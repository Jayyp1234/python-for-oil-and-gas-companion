Given a pandas DataFrame with a monthly oil rate, compute the
**month-over-month decline rate** as a new column called `"decline_pct"`:

$$
\text{decline\_pct}_i = \frac{\text{rate}_{i-1} - \text{rate}_i}{\text{rate}_{i-1}} \times 100
$$

Two requirements:

1. The first row has no previous month, so its `decline_pct` must be `NaN`.
2. Use `df.shift()` rather than a Python `for` loop. The whole column
   should fall out of one vectorised expression.

Data:

```
month:  1     2    3    4    5    6
rate:   1000  920  860  800  760  720
```
