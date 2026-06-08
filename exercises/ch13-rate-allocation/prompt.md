## Exercise 13.1: Basic Rate Allocation
Three wells with maximum rates of 1,000, 800, and 1,500 STB/day share a pipeline with 2,500 STB/day capacity. Each well has operating costs of $10, $14, and $8 per barrel respectively. Formulate and solve the allocation to maximize oil production, then separately to maximize profit.

---

Three wells on **OML 58** feed one shared export pipeline. Each well has a
maximum oil rate and a per-barrel operating cost, and the pipeline can only move
`2500` STB/d total. You will solve the same allocation **two different ways** with
`scipy.optimize.linprog`: once to maximize *barrels*, once to maximize *dollars*.
And see why they disagree.

The three-well system constants are embedded for you (**do not edit them**):

```python
MAX_OIL = np.array([1000.0, 800.0, 1500.0])   # STB/d per well
OP_COST = np.array([10.0, 14.0, 8.0])          # $/STB operating cost per well
PIPELINE_BPD = 2500.0                           # shared pipeline capacity, STB/d
OIL_PRICE = 75.0                                # $/bbl (house value, same as 13.9)
```

Every barrel is bounded by `0 <= rate_i <= MAX_OIL[i]`, and the whole field is
bounded by `sum(rates) <= PIPELINE_BPD`. Both functions build that same linear
program; only the objective changes.

Your tasks:

1. Write `allocate_max_oil(max_oil, pipeline)`:
   - Maximize **total oil** subject to `sum(rates) <= pipeline` and the per-well
     bounds. Because `linprog` *minimizes*, use `c = -np.ones(n)`.
   - Build `A_ub = [[1, 1, ..., 1]]`, `b_ub = [pipeline]`,
     `bounds = [(0, m) for m in max_oil]`, and call
     `linprog(..., method='highs')`.
   - Return the tuple `(rates, total_oil)` where `rates = result.x` and
     `total_oil = float(result.x.sum())`.

2. Write `allocate_max_profit(max_oil, op_cost, price, pipeline)`:
   - The per-barrel **margin** is `margin = price - op_cost`. Maximize
     `sum(margin_i * rate_i)`, so `c = -margin`. Use the *same* `A_ub`, `b_ub`,
     and `bounds` as task 1.
   - Return the tuple `(rates, total_profit)` where `rates = result.x` and
     `total_profit = float(np.sum(margin * rates))`.

3. After defining both, assign the module-level output variables the tests read:

```python
rates_oil, total_oil = allocate_max_oil(MAX_OIL, PIPELINE_BPD)
rates_profit, total_profit = allocate_max_profit(MAX_OIL, OP_COST, OIL_PRICE, PIPELINE_BPD)
```

> **Think about it:** the max-*oil* solution just fills the pipeline to `2500`
> STB/d. *Any* split that sums to 2500 is equally good, so the barrels are fixed
> but the per-well rates are not unique. The max-*profit* solution is different:
> with margins `price - cost = [65, 61, 67]`, the cheapest-margin well (well 2,
> the `$14` one) is the first to drop to zero, and the pipeline fills with the two
> high-margin wells. Why does optimizing dollars instead of barrels change *which*
> wells you choke back?
