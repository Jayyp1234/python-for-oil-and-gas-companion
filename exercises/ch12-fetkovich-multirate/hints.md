# Hints

## Hint 1

The Fetkovich law `q = C*(Pe**2 - Pwf**2)**n` is nonlinear in `C` and `n`, but
taking `log10` of both sides linearizes it:

```
log10(q) = n * log10(Pe**2 - Pwf**2) + log10(C)
```

That is a straight line `y = n*x + log10(C)` where `x = log10(Pe**2 - Pwf**2)`
and `y = log10(q)`. So you do not need a nonlinear solver; a single linear fit
gives you everything.

## Hint 2

`np.polyfit(x, y, 1)` returns the coefficients **highest degree first**, so for
a degree-1 fit it returns `(slope, intercept)`:

```python
x = np.log10(Pe**2 - pwf**2)
y = np.log10(rates)
n, logC = np.polyfit(x, y, 1)   # n is the slope, logC is the intercept
C = 10**logC                    # undo the log on the intercept
return C, n
```

Return the tuple in the order `(C, n)`.

## Hint 3

After fitting, build the output variables the tests read:

```python
C, n = fit_fetkovich(PE, RATES, PWF)
C_fit = float(C)                                   # ~ 8.66e-5
n_fit = float(n)                                   # ~ 1.05
aof = float(fetkovich_ipr(PE, C, n, [0.0])[0])     # ~ 2838 STB/day
q_fitted = fetkovich_ipr(PE, C, n, PWF)            # predicted test rates
```

The **AOF** (Absolute Open Flow) is just the fitted IPR evaluated at `Pwf = 0`
the largest rate the well could ever deliver. Use the embedded
`fetkovich_ipr` exactly as given; do not re-derive the `(Pe**2 - Pwf**2)**n`
form yourself.
