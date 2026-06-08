# Hints

## Hint 1

`npv_of` is the chapter's `npv_from` with the price exposed as an argument. Build
the forecast, keep the economic months, form the cash flow, and discount it:
```python
def npv_of(qi, Di, b, price, disc=0.10):
    t = np.arange(0, 360)
    q = modified_hyperbolic(t, qi, Di, b, DMIN)
    q = q[q >= ECON]
    cf = q * DAYS * (price - OPEX_VAR) - OPEX_FIX        # $/month
    return float(np.sum(cf / np.power(1 + disc, np.arange(len(q)) / 12.0)))
```

## Hint 2

The field is just the sum of the four fitted wells, in millions:
```python
def field_npv(price, disc=0.10):
    return sum(npv_of(*FITS[w], price, disc) for w in FITS) / 1e6
```
`FITS[w]` is the tuple `(qi, Di, b)`, so `*FITS[w]` unpacks straight into
`npv_of`.

## Hint 3

Break-even is the lowest whole-dollar price that keeps the field in the black,
and the hurdle is a one-line check:
```python
breakeven = min(p for p in range(10, 80) if field_npv(p) > 0)
clears_50 = bool(field_npv(50) > 0)
```
You should get `breakeven ≈ 21` and `clears_50 == True` (NPV ≈ \$185 MM at \$50).
Because NPV is *linear* in price (every \$1 drop costs about \$6 MM) the field
clears the \$55 stress case with wide margin. The number worth defending in the
meeting is not the price deck (you have margin) but the terminal decline, which
sets how many of the late barrels you are allowed to book.
