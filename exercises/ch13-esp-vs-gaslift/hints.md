# Hints

## Hint 1

NPV is just a sum of yearly cash flows, each pulled back to today's dollars.
Start `lift_npv` with `npv = -capex` (the up-front spend is a negative cash flow
at time zero), then loop `for y in range(1, years + 1)` and add each year's
contribution. There is no chapter helper to copy here; you are writing the DCF
from the formula in the prompt.

## Hint 2

Inside the loop, build up each year before discounting it:
```python
rate = rate0 * (1 - decline) ** (y - 1)   # start-of-year rate (year 1 = rate0)
annual_oil = rate * days_per_year
cash_flow = annual_oil * (price - opcost)
npv += cash_flow / (1 + disc) ** y         # discount year y by (1+disc)**y
```
Note `(y - 1)` in the decline exponent: year 1 produces at the full `rate0`,
year 2 at `rate0 * (1 - decline)`, and so on. Return `float(npv)`.

## Hint 3

`compare_lift` just calls `lift_npv` once per option, reading each dict's
`'capex'`, `'opcost'`, and `'rate0'`, and picks the winner:
```python
npv_esp = lift_npv(esp['capex'], esp['opcost'], esp['rate0'], price, decline, years, disc)
npv_gl  = lift_npv(gas_lift['capex'], gas_lift['opcost'], gas_lift['rate0'], price, decline, years, disc)
better  = 'ESP' if npv_esp > npv_gl else 'GAS_LIFT'
return npv_esp, npv_gl, better
```
Sanity check the base case: ESP should come out near `$162.5M`, gas lift near
`$127.4M`, and `better` should be `'ESP'`: it has both the higher rate and the
lower per-barrel operating cost.
