Plot 36 months of oil-rate history for **five wells** on a single chart so the
production engineer can compare them at a glance.

The starter provides a pandas DataFrame `df` with one row per (well, month).
Five wells: **OD-001, OD-003, OD-005, OD-007, OD-008**, each with its own
exponential decline.

Build the plot:

1. Use a single `ax` (no subplots).
2. **One line per well**: five lines total.
3. Each line gets a `label` so the legend identifies the wells.
4. Add x-label (`"Month"`), y-label (`"Oil rate (bopd)"`), title, legend,
   and a light grid.
