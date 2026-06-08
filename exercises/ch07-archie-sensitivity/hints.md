# Hints

## Hint 1

Build `PHIE` once on the whole log, then evaluate Archie three times with
different parameters. `archie_sw` should work on NumPy arrays, so convert the
masked columns with `.to_numpy()` before you index with `**` and division.

## Hint 2

Archie is `Sw = ((a*Rw)/(PHIE**m * RT))**(1/n)`. Compute it everywhere, then
overwrite the rows where `PHIE <= 0.01` with `1.0` (no porosity means nothing
can hold hydrocarbon) and finally `np.clip(sw, 0.0, 1.0)`. `np.where(phie >
0.01, sw, 1.0)` does the override in one line.

## Hint 3

For the pay zone, mask `(DEPTH >= 7400) & (DEPTH < 7600)` and take
`float(np.mean(sw))`. Build `sens` by calling `pay_zone_mean_sw` with each
parameter set, then `moves_sw_most = "high_rw" if abs(sens["high_rw"] -
sens["base"]) > abs(sens["high_m"] - sens["base"]) else "high_m"`. On this log
the Rw case wins.
