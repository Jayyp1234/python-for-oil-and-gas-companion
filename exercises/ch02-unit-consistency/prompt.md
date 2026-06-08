One of the most common (and most dangerous) sources of error in
petroleum engineering is **mixed units**: feeding a value in metres into a
formula that expects feet, or kg/m³ into one that expects ppg. Real
incidents have been traced to a single line of code that quietly
multiplied wrong-unit numbers together.

Write `hydrostatic_psi(mud_weight, tvd, mw_unit, depth_unit)` that returns
the hydrostatic pressure in **psi**. It must accept:

- `mw_unit`: either `"ppg"` or `"kg/m3"`
- `depth_unit`: either `"ft"` or `"m"`

Use these conversions:

- 1 ppg = **119.826** kg/m³
- 1 ft  = **0.3048** m
- Hydrostatic in oilfield units: $P_{\text{psi}} = 0.052 \times MW_{\text{ppg}} \times TVD_{\text{ft}}$

Convert both inputs to oilfield units internally, then return psi.

**Reject unknown unit strings with `ValueError`**. It is much better to
crash on bad metadata than to compute a confidently wrong number.

> **Think about it:** verify that computing `(10.0, 10000, "ppg", "ft")`
> and the same well expressed in SI units (`(1198.26, 3048, "kg/m3", "m")`)
> produce the same psi within rounding tolerance. If they don't, your
> conversion has a bug.
