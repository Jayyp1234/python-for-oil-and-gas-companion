The linear gamma-ray index reads **too much shale** through the transition
zone: sands look dirtier than they are, and marginal pay gets cut. On the
Tertiary clastics of **OML 58** (wells OD-001/OD-003/OD-007) the
**Larionov (1969) Tertiary** correction is the field standard, because it
bends the index down in the mid-range where the linear method overshoots.

You have the OD-003 triple-combo log. Build both Vshale curves and prove the
Larionov curve is the gentler one.

Write three functions:

1. `igr(gr, gr_clean, gr_shale)`: the linear gamma-ray index
   `IGR = (gr - gr_clean) / (gr_shale - gr_clean)`, clipped to `0..1`.
   Works on a scalar or a numpy array.
2. `vshale_linear(igr_val)`: the linear model. Vshale **is** the (already
   clipped) index, so this is the identity: `return igr_val`.
3. `vshale_larionov(igr_val)`: the Larionov Tertiary correction
   `Vsh = 0.083 * (2 ** (3.7 * IGR) - 1)`, clipped to `0..1`. Must be
   vectorized (accept a numpy array and return an array).

Then, using clean/shale endpoints from the **5th / 95th percentiles** of
`logs["GR"]`:

- compute `igr_log = igr(logs["GR"].values, gr_clean_gapi, gr_shale_gapi)`,
- `vsh_linear_log = vshale_linear(igr_log)`,
- `vsh_larionov_log = vshale_larionov(igr_log)`.

The payoff: across the **whole log**, `vsh_larionov_log <= vsh_linear_log`
elementwise. Larionov keeps the sands cleaner, so the wet and pay sands of
OD-003 don't get over-shaled.
