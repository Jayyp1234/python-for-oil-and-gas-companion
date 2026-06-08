On OD-003 (OML 58) the volume of shale you compute (and therefore your net
sand) hinges on two numbers you pick by eye: the **clean** (sand) and
**shale** gamma-ray endpoints. Move them a few API units and the sand count
swings. This exercise makes that sensitivity explicit.

You are given the canonical OD-003 log (`logs`). Write three functions:

1. `vshale_linear(gr, gr_clean, gr_shale)`: linear gamma-ray index, clipped
   to `[0, 1]`. Works on a single value, a numpy array, or a Series:

   ```
   IGR = (GR - gr_clean) / (gr_shale - gr_clean)
   Vsh = clip(IGR, 0, 1)
   ```

2. `gr_endpoints(gr, lo=0.05, hi=0.95)`: pick endpoints from the data by
   quantile: return `(gr_clean, gr_shale)` as the `lo` and `hi` quantiles of
   `gr`. This is the "let the histogram choose" approach.

3. `net_sand_ft(logs, gr_clean, gr_shale, vsh_cutoff=0.40, step_ft=STEP_FT)`:
   compute `Vsh` from `logs["GR"]` with the given endpoints and return the
   footage where `Vsh < vsh_cutoff`, i.e. `count(passing) * step_ft`.

Then compare: the percentile endpoints versus a tighter hand-picked pair
(`30` clean / `65` shale). The lower shale endpoint lifts `Vsh` everywhere, so
more feet fail the cutoff and the net sand shrinks. That gap is the risk
hiding behind a pick-by-eye endpoint.
