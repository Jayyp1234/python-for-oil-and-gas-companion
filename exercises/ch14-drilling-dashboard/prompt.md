## Exercise 14.10: Drilling Performance Dashboard
Build a comprehensive drilling dashboard for a single well that displays: time-depth curve vs. plan and offset, ROP vs. depth with formation tops, MSE and efficiency vs. depth, stick-slip severity vs. depth, and a cost summary table. Format it as a one-page report.

---

This is the **capstone** for the drilling-analytics chapter. The exercise text
asks for a full one-page report with plots; here we build the **numeric engine**
behind that report: a single aggregator that reduces a whole drilling dataset
to the scalar KPIs a drilling supervisor reads at the top of the morning report.
(Plots are not gradable; the summary numbers are.)

The verified `compute_mse` and `detect_stick_slip` functions from the chapter are
embedded for you, along with the exact OML drilling-data generator
(`np.random.seed(42)`, 5000 rows) and these constants:

- `BIT_DIAMETER = 8.5` (inches)
- `TIME_INTERVAL_HR = 2 / 60` (2-minute samples, in hours)
- `SPREAD_RATE_PER_HR = 280000 / 24` (a $280k/day rig spread, in $/hr)
- `ccs_estimate(depth) = 5000 + 1.5 * depth` (confined compressive strength, psi)

**Do not modify the embedded functions, generator, or constants.** Use them as
given.

Your task is to write the aggregator:

```python
def build_dashboard(df, db=BIT_DIAMETER, interval_hr=TIME_INTERVAL_HR,
                    spread_rate=SPREAD_RATE_PER_HR):
    ...
```

It returns a single `dict` of scalar summary metrics with **exactly** these 7
keys (all plain Python floats):

| key                  | meaning                                                                |
|----------------------|------------------------------------------------------------------------|
| `total_footage`      | `Depth (ft)` max minus min (total interval drilled)                    |
| `total_hours`        | `len(df) * interval_hr` (hours on bottom)                              |
| `avg_rop`            | mean of `ROP (ft/hr)`                                                  |
| `avg_mse`            | mean MSE via `compute_mse` (pass `WOB (klbf) * 1000` as lbf)           |
| `avg_efficiency_pct` | mean of `clip(ccs_estimate(depth) / mse * 100, 0, 100)`               |
| `stick_slip_pct`     | `100 * detect_stick_slip(Torque, RPM).mean()`                         |
| `total_cost_usd`     | `spread_rate * total_hours`                                            |

Then run it on the embedded seed-42 `drilling_data` and expose these output
variables for the grader:

- `dashboard`: the full dict returned by `build_dashboard(drilling_data)`
- `total_footage`, `avg_rop`, `avg_mse`, `stick_slip_pct`, `total_cost_usd`:
  the individual floats pulled out of `dashboard`

> **Think about it:** `total_cost_usd` must equal `spread_rate * total_hours`
> exactly, and `total_hours` must equal `len(df) * interval_hr` exactly; these
> are definitions, not approximations. Why does `avg_efficiency_pct` have to sit
> inside `[0, 100]` no matter how rough the data is, and what does an `avg_mse`
> many times larger than the rock's `ccs_estimate` tell you about how the well
> was drilled?
