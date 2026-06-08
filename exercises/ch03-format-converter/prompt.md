Reshaping data between formats is one of the most common jobs in petroleum
data engineering. You're given `records`, a flat list of monthly readings
(the rows you'd get from a CSV), **not** sorted by month. Convert it two
ways and prove the conversion is lossless.

Write three functions:

1. `group_by_well(records)`: return a dict mapping each `well` to a list
   of its records **sorted by `month`** (the JSON-by-well shape: one array
   of monthly records per well).
2. `well_summary(records)`: return a list with one dict per well holding:
   `well`, `avg_oil_bopd`, `avg_water_bwpd`, `cum_oil_bbl`,
   `cum_water_bbl`, and `latest_water_cut`. Convert a monthly rate to a
   volume with `DAYS_PER_MONTH = 30` (so cumulative oil = sum of rates ×
   30). `latest_water_cut` uses the **latest month's** oil and water.
3. `round_trip_ok(records)`: serialise the grouped structure with
   `json.dumps`, read it back with `json.loads`, and confirm the total oil
   survives the round trip (return `True`/`False`). If a conversion changes
   your totals, it isn't lossless; and silently lossy conversions are how
   production numbers drift.
