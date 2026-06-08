## Exercise 14.3: Bit Run Analysis
A well uses three bits across its total depth. Bit 1 drills 0–3,500 ft, Bit 2 drills 3,500–7,200 ft, Bit 3 drills 7,200–9,800 ft. For each bit run, calculate: total footage drilled, total hours on bottom, average ROP, average MSE, and cost per foot. Which bit delivered the best performance?

---

You're the drilling engineer on an OML-58 development well that reached **9,800 ft**
on three bits. The morning report is a high-frequency log (a 2-minute sample
interval) with `Depth`, `ROP`, `WOB`, `RPM`, and `Torque` columns. A
self-contained `well` DataFrame is built for you with `np.random.seed(143)` so
everyone grades against the same data. The formation hardens with depth (a soft
top, a medium middle, a hard base), so ROP falls and MSE climbs as you go down.

The three bit runs from the book and their invoice costs are embedded:

```python
BIT_RUNS  = [(0, 3500), (3500, 7200), (7200, 9800)]   # depth windows, ft
BIT_COSTS = [22000.0, 28000.0, 35000.0]               # bit cost, USD
```

The economics constants are also embedded:

```python
BIT_DIAMETER        = 8.5            # in
TIME_INTERVAL_HR    = 2 / 60         # the 2-minute log sample interval, hr
SPREAD_RATE_PER_HR  = 280000 / 24    # $280k/day rig spread, USD/hr
```

The verified `compute_mse` function (book eq. for Mechanical Specific Energy) is
embedded for you (**do not re-derive it.**) Note its `wob_lbf` argument expects
**lbf**, while the `well.WOB` column is in **klbf**, so pass `WOB * 1000`.

Your tasks:

1. Write
   `analyze_bit_run(df, depth_lo, depth_hi, bit_cost, db=BIT_DIAMETER, interval_hr=TIME_INTERVAL_HR, spread_rate=SPREAD_RATE_PER_HR)`.
   Slice the rows whose `Depth` is in `[depth_lo, depth_hi)` and return a dict:
   - `'footage'`  = `df.Depth.max() - df.Depth.min()` over the window (ft)
   - `'hours'`    = `n_rows * interval_hr` (hours on bottom)
   - `'avg_rop'`  = mean `ROP` over the window (ft/hr)
   - `'avg_mse'`  = mean of `compute_mse(Torque, RPM, WOB*1000, ROP, db)` (psi)
   - `'cost_per_foot'` = `(bit_cost + spread_rate * hours) / footage` (USD/ft)

2. Write `best_bit(df, runs, costs, db=BIT_DIAMETER, interval_hr=TIME_INTERVAL_HR, spread_rate=SPREAD_RATE_PER_HR)`
   that returns the **integer index** (`0`, `1`, or `2`) of the run with the
   **lowest** `cost_per_foot`.

3. Build `run_results`, the list of the **three** dicts in `BIT_RUNS` order,
   and `best_idx = best_bit(well, BIT_RUNS, BIT_COSTS)`.

> **Think about it:** the soft top bit drills fast and cheap per foot, the hard
> base bit grinds slowly and burns rig time even though footage is short. Cost
> per foot is dominated by the spread rate (`$/hr`) divided by ROP. A slow bit
> is expensive even with a cheap invoice. Which bit really "won," and why is the
> most expensive bit *invoice* not the most expensive *per foot*?
