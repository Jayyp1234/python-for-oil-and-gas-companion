Given a daily oil rate sampled monthly over 12 months:

```python
t_days  = [0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330, 360]
q_bopd  = [1000, 860, 740, 640, 560, 490, 430, 380, 335, 295, 260, 230, 200]
```

Using NumPy:

1. Compute `cum_stb`, cumulative production over 360 days using the
   **trapezoidal rule** (`np.trapz`).
2. Fit an **exponential decline** $q(t) = q_i \cdot e^{-D_i \cdot t}$
   by linear regression on $\ln(q)$ vs $t$. Store the decline
   constant in `Di_per_day` (units: 1/day).
3. Use that fit + an economic limit of **30 bopd** to compute **EUR**
   in stock-tank barrels:
   $$
   EUR = \frac{q_i - q_{econ}}{D_i}
   $$
   Store the answer in `eur_stb`.
