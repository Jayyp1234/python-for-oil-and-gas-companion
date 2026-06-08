Logs from different vendors and vintages arrive in different units: one
service company reports density in g/cc, another in kg/m³; an international
partner logs depth in metres while your database expects feet. Mixing them
silently corrupts every downstream calculation. So you standardise on one
system before anything else.

The starter gives a metric-units log `df` and a `units` dict mapping each
column to its **current** unit. Write
`standardize_log_units(df, units, target="oilfield")` that returns a copy
with every column converted to the target system's canonical unit:

| Quantity  | oilfield | metric |
|-----------|----------|--------|
| depth     | `ft`     | `m`    |
| density   | `g/cc`   | `kg/m3`|
| porosity  | `frac`   | `pct`  |
| temp      | `degF`   | `degC` |

Conversions: 1 ft = 0.3048 m · 1 g/cc = 1000 kg/m³ · fraction × 100 = pct ·
°C = (°F − 32) × 5/9. A column already in the target unit is left untouched.
The function must not mutate the caller's DataFrame.
