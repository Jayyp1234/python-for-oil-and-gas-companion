## Exercise 19.2: Does the Stress Case Still Clear?
Re-run Project 2's economics across a sweep of oil prices and find the **break-even**, the lowest price at which the field NPV is still positive. If your asset team's hurdle is a positive NPV at \$50/bbl, does this development clear it? Then push further: NPV here is *linear* in oil price but not in the discount rate; re-run at a 15% discount and see how much the answer moves. Which assumption (price deck, opex, discount rate, terminal decline) would you most want to defend in the meeting, and why is it not the one with the widest swing?

---

The reserves meeting will not ask for barrels; it will ask whether the
development survives a low oil price. Project 2 already fit each well's decline;
here you turn those fits into the one number an asset manager reads first: the
**break-even oil price**, the price at which the field's NPV crosses zero.

The four wells are fit for you in the **do-not-edit** block (`FITS[well] =
(qi, Di, b)`), along with the decline machinery and the cost constants
(`ECON`, `DAYS`, `DMIN`, `OPEX_VAR`, `OPEX_FIX`). You write the economics.

Write **two functions** and **two module-level values**:

```python
def npv_of(qi, Di, b, price, disc=0.10):
    '''One well's discounted NPV in dollars at a given oil price.'''

def field_npv(price, disc=0.10):
    '''Field NPV in $MM = sum of the four wells at this price.'''
```

**Exact procedure** (mirror the chapter's `npv_from`):

1. In `npv_of`, build the forecast `q = modified_hyperbolic(t, qi, Di, b, DMIN)`
   over `t = np.arange(0, 360)`, keep months above the economic limit
   (`q = q[q >= ECON]`), form the monthly cash flow
   `cf = q * DAYS * (price - OPEX_VAR) - OPEX_FIX`, and discount it:
   `np.sum(cf / np.power(1 + disc, np.arange(len(q)) / 12.0))`.
2. `field_npv(price, disc=0.10)` sums `npv_of(*FITS[w], price, disc)` over the
   wells and divides by `1e6` (so it returns **$MM**).
3. `breakeven` = the **lowest whole-dollar** price in `range(10, 80)` for which
   `field_npv(price) > 0`.
4. `clears_50` = `bool(field_npv(50) > 0)`: does it clear a \$50/bbl hurdle?

Expose exactly these names: `field_npv` (the function), `breakeven`, `clears_50`.

> **Think about it:** the field NPV falls roughly \$6 MM for every \$1 the oil
> price drops, yet break-even sits near \$21/bbl. The development clears the
> \$55 stress case with room to spare. Which input would you least want to be
> wrong about in the meeting: the price deck, the fixed opex, or the terminal
> decline you assumed?
