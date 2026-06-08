# Hints

## Hint 1

The shut-in row `(0, 3200)` is data, not a flow point. You cannot take
`log10(0)`, so the very first thing to do is drop every zero-rate sample:

```python
q = np.asarray(q_test, float)
Pwf = np.asarray(Pwf_test, float)
mask = q > 0
q, Pwf = q[mask], Pwf[mask]
dP2 = Pe**2 - Pwf**2
```

Both methods then work on the four real flow points only.

## Hint 2

The **backpressure** equation `q = C*(Pe^2 - Pwf^2)^n` is a straight line in
log-log space: `log10(q) = log10(C) + n*log10(dP2)`. `np.polyfit` returns
`[slope, intercept]`, so:

```python
coeffs = np.polyfit(np.log10(dP2), np.log10(q), 1)
n = coeffs[0]                       # slope
C = 10**coeffs[1]                   # 10 ** intercept
AOF_bp = C * (Pe**2 - 14.7**2)**n   # open flow at atmospheric Pwf
```

`n` should come out around 0.74, between 0.5 and 1.0, which flags turbulence.

## Hint 3

The **Forchheimer** equation `Pe^2 - Pwf^2 = A*q + B*q^2` becomes linear when you
divide by `q`: `dP2/q = A + B*q`. Fit that, then solve the quadratic at the
atmospheric flowing pressure (14.7 psia) for the open-flow rate:

```python
ratio = dP2 / q
coeffs_q = np.polyfit(q, ratio, 1)
B = coeffs_q[0]                     # slope (turbulent term)
A = coeffs_q[1]                     # intercept (laminar term)
AOF_forch = (-A + np.sqrt(A**2 + 4*B*(Pe**2 - 14.7**2))) / (2*B)
```

Return `dict(C=C, n=n, A=A, B=B, AOF_bp=AOF_bp, AOF_forch=AOF_forch)`. The
Forchheimer AOF (~8377 Mscf/d) is *lower* than the backpressure AOF (~8916);
the `B*q^2` term is the price of non-Darcy turbulence near the wellbore.
