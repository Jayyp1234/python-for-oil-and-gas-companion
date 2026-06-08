# Hints

## Hint 1

Start with the decline. Arps exponential decline is just
`qi * np.exp(-dm * month)`, computed element-wise across the well array. Because
`exp(0) = 1`, passing `month = 0` returns the initial rates `qi` unchanged; that
is your sanity check. This one line is `qmax_at_month`.

## Hint 2

`optimize_month` is the chapter's allocation LP with the maxes swapped for the
decline-adjusted maxes. First get `qmax = qmax_at_month(qi, dm, month)`, then
maximize total oil by minimizing `-sum(rates)`:

```python
c = -np.ones(len(qi))
A_ub = np.array([1.0/(1.0 - wc), gor/1e6, wc/(1.0 - wc)])  # liquid, gas, water
b_ub = np.array([max_liquid, max_gas, max_water])
bounds = [(0, m) for m in qmax]
result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')
rates = result.x
total_oil = float(rates.sum())
return rates, total_oil
```

The gas limit is in MMscf/d, which is why the gas coefficient is `gor / 1e6`.

## Hint 3

`schedule` just loops the re-optimization once per month and keeps the totals:

```python
totals = np.zeros(n_months)
for m in range(n_months):
    _, total_oil = optimize_month(qi, dm, gor, wc, m,
                                  max_liquid, max_gas, max_water)
    totals[m] = total_oil
return totals
```

Then call it once at module scope and unpack `total_month0` / `total_month11`.
Sanity check: `total_month0` is about `3341` STB/d, `total_month11` about `2497`
STB/d, and the schedule decreases every month. If two consecutive months are
equal you forgot to advance the decline month; if the total ever *rises* your
sign on the decline (or the objective) is flipped.
