In a field study you process dozens of wells, so you write the cleanup once
and run it on every LAS. The starter holds a log for **OD-012** where the SP
curve is mostly dead (washed out) and a couple of other curves have short
gaps.

Write `las_to_analysis_ready(las_text)` returning `(df, summary)`:

1. Read the LAS and build `las.df()` (nulls already become `NaN`).
2. **Drop** any curve that is more than 50% null. It can't be trusted.
3. **Interpolate** short interior gaps of **≤ 3 consecutive** `NaN`
   (`df.interpolate(method="linear", limit=3, limit_area="inside")`).
4. Reset the depth index to a `DEPTH_FT` column and add `DEPTH_M`
   (`DEPTH_FT × 0.3048`).
5. Return the cleaned DataFrame and a `summary` dict with `n_curves_in`,
   `curves_dropped` (list), `n_interpolated` (how many NaN you filled), and
   `n_rows`.

The discipline matters: you drop what's unusable, you fill only gaps short
enough to trust, and you never overwrite the raw values silently.
