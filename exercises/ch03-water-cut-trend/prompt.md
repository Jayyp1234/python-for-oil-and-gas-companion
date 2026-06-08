A rising water cut is one of the most-watched signals on any field. Even
small monthly changes compound into early-life uneconomic operation.
Write a classifier that turns a list of monthly water-cut values into
one of three trend labels.

Write `classify_wc_trend(monthly_wc)` that takes a list of monthly water
cuts (fractions 0–1) and returns:

- `"Stable"`: the **mean month-over-month change** is `< 0.02` in
  absolute value
- `"Rising"`: the mean monthly change is **between 0.02 and 0.05**
  (inclusive of 0.02, exclusive of 0.05)
- `"Rapid"`: the mean monthly change is `> 0.05`

The "monthly change" between months `i` and `i+1` is
`monthly_wc[i+1] - monthly_wc[i]`.
