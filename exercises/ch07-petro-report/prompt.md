This is the function you hand your team lead. Everything you built in this
chapter (Vshale, effective porosity, Archie water saturation, the net-pay
cutoffs) collapses into **one** summary dict per well. Run it on **OD-007**
(OML 58) and the morning report writes itself.

Write `petrophysical_report(logs)` returning a dict with **exactly** these keys:

- `depth_range`   : `(top_ft, base_ft)` tuple: shallowest and deepest `DEPTH`.
- `gr_endpoints`  : `(gr_clean, gr_shale)` tuple: the 5th / 95th percentile of
  `GR` used as the linear-Vshale endpoints.
- `net_pay_ft`    : feet of net pay under the **base** cutoffs
  (`VSHALE < 0.40` **and** `PHIE > 0.08` **and** `SW < 0.60`),
  i.e. `count(passing) × STEP_FT`.
- `n2g`           : net-to-gross: `net_pay_ft / gross_ft`, where
  `gross_ft = (DEPTH.max() − DEPTH.min()) + STEP_FT` is the full logged
  interval.
- `pay_phie`      : mean `PHIE` over the net-pay samples.
- `pay_sw`        : mean `SW` over the net-pay samples.
- `pay_hpt`       : hydrocarbon pore thickness of the pay:
  `net_pay_ft × pay_phie × (1 − pay_sw)`.
- `quality`       : a flag from the pay-zone properties:
  - `"good"`     when `pay_phie > 0.15` **and** `pay_sw < 0.35`
  - `"poor"`     when `pay_phie < 0.08` **or** `pay_sw > 0.60`
  - `"moderate"` otherwise.

Run the full pipeline yourself (linear Vshale from the GR percentiles, density
porosity → `PHIA` → effective `PHIE`, Archie `SW` only where `PHIE > 0.01`).
Use the chapter base constants: `RHO_MATRIX=2.65`, `RHO_FLUID=1.0`, Archie
`a=0.81`, `m=2.0`, `n=2.0`, `Rw=0.04`.

On the canonical log this is a clean, oil-charged sand: low water saturation,
healthy porosity, so the report should come back `"good"`. Make the dict complete
and the thresholds sensible; this is the artifact a real evaluation hands off.
