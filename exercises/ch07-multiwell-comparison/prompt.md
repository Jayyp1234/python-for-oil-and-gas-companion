A field-study screening run on **OML 58**: three wells, **OD-001**, **OD-003**,
**OD-007**, each with the same triple-combo curves (GR, RT, RHOB, NPHI) but a
different oil-pay sand thickness. You wrote the petrophysical pipeline once for a
single well; now you run it on every well and rank them.

`make_log(seed, pay_top, pay_base)` is given; it returns a depth-indexed
`logs` DataFrame for one well, with a clean oil-pay sand between `pay_top` and
`pay_base` ft and shale / wet sand elsewhere. The three wells are already built
for you in `WELLS`.

Write two functions:

1. `evaluate_well(logs) -> dict`: run the full single-well pipeline with the
   **base** parameters and cutoffs, returning:
   - `gross_ft`: logged interval thickness = `len(logs) * STEP_FT`
   - `net_pay_ft`: feet passing **all three** cutoffs
     (`Vsh < 0.40` **and** `PHIE > 0.08` **and** `Sw < 0.60`), counted at `STEP_FT`
   - `n2g`: net-to-gross = `net_pay_ft / gross_ft`
   - `phie_pay`: mean effective porosity over the net-pay feet (0.0 if no pay)
   - `sw_pay`: mean water saturation over the net-pay feet (0.0 if no pay)

2. `compare_wells(wells) -> DataFrame`: one row per well (a `well` column plus
   the five metrics above), **sorted by `net_pay_ft` descending**, index reset.

The pipeline (base params): linear Vshale from the GR P5/P95 endpoints, density
porosity (`rho_ma=2.65`, `rho_fl=1.0`), `PHIA = (PHID+NPHI)/2`,
`PHIE = PHIA*(1-Vsh)`, then Archie `Sw` with `a=0.81, m=2, n=2, Rw=0.04`
(only where `PHIE > 0.01`; elsewhere `Sw = 1`).

The thickest pay sand should rank first. Which well would you recommend first
for completion?
