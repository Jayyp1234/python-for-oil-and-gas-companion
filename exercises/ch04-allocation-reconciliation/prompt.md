Field production is measured two ways that never quite agree. The
**fiscal meter** at the facility gives the trusted monthly total. Per-well
rates are **allocated** estimates that sum to something a few percent off.
Reconciliation scales each well so the allocated rates add up to the fiscal
truth, without changing any well's *share* of the total.

The starter gives you `allocated` (columns: `well`, `month`, `oil_bopd`)
and `fiscal` (columns: `month`, `fiscal_oil_bopd`). Write two functions:

1. `allocation_factor(allocated, fiscal)`: for each month, the scale
   factor `fiscal_total / allocated_total`. Return a Series indexed by
   month. (`groupby("month")["oil_bopd"].sum()` gives the allocated totals.)
2. `reconcile(allocated, fiscal)`: return a copy of `allocated` with a new
   `reconciled_oil_bopd` column: each well's allocated rate multiplied by
   its month's factor. After reconciliation, each month's reconciled rates
   must sum to that month's fiscal total.

Because every well in a month is scaled by the *same* factor, the wells'
relative shares are preserved; you've corrected the total without
re-allocating between wells.
