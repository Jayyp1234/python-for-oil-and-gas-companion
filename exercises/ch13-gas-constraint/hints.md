# Hints

## Hint 1

This is the same linear program as Exercise 13.1 with **one extra row** in the
inequality matrix. The decision variables are the three well rates. You maximize
total oil, which `linprog` does by minimizing the negative:

```python
c = -np.ones(n)        # n = number of wells
```

Keep the per-well bounds `0 <= rate_i <= max_oil_i` as `bounds`, and remember to
use `method="highs"`.

## Hint 2

The constraint matrix has two rows now: liquid and gas:

```python
A_ub = np.array([np.ones(n), gor / 1e6])   # row 0: liquid, row 1: gas
b_ub = np.array([pipeline, gas_max])
```

Row 0 sums the rates (liquid cap). Row 1 converts `rate_i * GOR_i` (scf/d) into
MMscf/d by dividing by `1e6`, then caps the total at `gas_max`. That `/1e6` is
the whole point: get the units wrong and the gas row will never bind.

## Hint 3

Read the answer off the result and return the pair, then build the two outputs:

```python
result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")
rates = result.x
total_oil = float(np.sum(rates))
return rates, total_oil
```

```python
rates_book, total_oil_book   = allocate_with_gas(MAX_OIL, GOR, PIPELINE_BPD, GAS_MAX_MMSCFD)
rates_tight, total_oil_tight = allocate_with_gas(MAX_OIL, GOR, PIPELINE_BPD, 0.8)
```

Sanity check: `total_oil_book` should be `2500.0` (the gas cap of 2.5 MMscf/d is
slack (the pipeline-filling mix only burns ~1.92 MMscf/d). `total_oil_tight`
should be `1833.33`: with only 0.8 MMscf/d of gas the optimizer keeps the
gas-lean well (GOR 400) at its 1500 STB/d max, tops up with just enough of the
GOR-600 well to hit 0.8 MMscf, and leaves the gassy GOR-1500 well shut in.
