## Exercise 14.5: Optimal WOB and RPM
For a given depth interval (constant formation), vary WOB from 10 to 45 klbf and RPM from 60 to 180. Use the drilling data to find the WOB-RPM combination that historically produced the highest ROP in that interval. Present the results as a contour plot.

---

We'll work this on a single **constant-formation interval** of an OML-58 well, so
rock strength is fixed and ROP responds only to the controllable parameters
**WOB** (weight on bit) and **RPM** (rotary speed). A synthetic `interval`
DataFrame is built for you with `np.random.seed(11)` and 2,000 bottomhole records
where ROP rises with both WOB and RPM but rolls over at high values (there is a
real interior sweet spot) plus measurement noise. **Do not modify the generator
or re-derive the physics**; your job is to *mine* the data, not regenerate it.

The bin edges are fixed constants:

- `WOB_BINS = np.arange(10, 50, 5)`   → edges `10, 15, 20, 25, 30, 35, 40, 45`
- `RPM_BINS = np.arange(60, 200, 20)` → edges `60, 80, 100, 120, 140, 160, 180`

Your tasks:

1. Write `rop_grid(df, wob_bins=WOB_BINS, rpm_bins=RPM_BINS)`:
   - Bin each row's WOB with `pd.cut(df["WOB"], bins=wob_bins)` and its RPM with
     `pd.cut(df["RPM"], bins=rpm_bins)`.
   - Group by both bins and take the **mean ROP** in each cell.
   - Return a 2-D pandas table (a pivot / `unstack`) whose **rows are WOB bins**
     and **columns are RPM bins**, with mean ROP as the values.

2. Write `optimal_wob_rpm(df, wob_bins=WOB_BINS, rpm_bins=RPM_BINS)`:
   - Find the single cell with the **highest mean ROP**.
   - Return the tuple `(best_wob, best_rpm, best_rop)` where `best_wob` and
     `best_rpm` are the two pandas `Interval` objects of the winning cell and
     `best_rop` is that cell's mean ROP as a `float`.

3. Build the table and find the optimum on the provided `interval` data:
   - `grid = rop_grid(interval)`
   - `best_wob, best_rpm, best_rop = optimal_wob_rpm(interval)`

The output variables the tests read are exactly: `grid` (the table), `best_wob`
and `best_rpm` (the two pandas `Interval` objects), and `best_rop` (a `float`).

> **Think about it:** for *this* interval the highest mean ROP lands in the
> high-WOB / high-RPM corner, around **80.6 ft/hr** in cell WOB `(40, 45]`,
> RPM `(160, 180]`. But that corner is a property of *this* formation's data, not
> a universal answer; feed in a different interval and the sweet spot moves. Your
> function must read it off the grid every time, never assume the corner.
