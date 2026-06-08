A logging run never comes back clean. Tools wash out in bad hole, a curve
drops over a wash-out interval, and you get blocks of the LAS null value
(`-999.25`). Before you trust a curve for quantitative work (porosity, Sw,
net pay) you check **how much of it is actually null**. A rule of thumb is
that a curve more than ~20% null is unreliable for calculations.

The starter holds a LAS file for **OD-009** where the neutron (`NPHI`) and
resistivity (`RT`) curves have gaps. Write two functions:

1. `count_nulls_by_curve(las_text)`: read the file, build `las.df()`
   (so `-999.25` is already `NaN`), and return a **DataFrame** with one row
   per data curve and columns `curve`, `n_null`, `null_pct`, **sorted by
   `null_pct` descending** (worst curve first).
2. `unreliable_curves(summary, threshold=20.0)`: given that summary
   DataFrame, return the list of curve names whose `null_pct` is **strictly
   greater** than `threshold`.

This two-line check is what decides whether you can compute porosity over an
interval or have to flag it as no-data.
