# Hints

## Hint 1

The gamma-ray index is just a linear rescale of GR onto `0..1`:
`(gr - gr_clean) / (gr_shale - gr_clean)`. Anything below the clean line is
0% shale; anything above the shale line is 100%. `np.clip(..., 0, 1)` enforces
that. `vshale_linear` then needs no work: the clipped index *is* the linear
Vshale, so just return it.

## Hint 2

For Larionov, translate the formula straight across:
`0.083 * (2 ** (3.7 * IGR) - 1)`. Keep it vectorized by doing the arithmetic
on a numpy array (`np.asarray(igr_val, dtype=float)`) so `2 ** (...)` acts
elementwise, then `np.clip(vsh, 0, 1)`. Check the endpoints: IGR=0 gives 0,
IGR=1 gives about 0.996.

## Hint 3

Use percentile endpoints so noise doesn't set them:
`gr_clean_gapi = logs["GR"].quantile(0.05)` and
`gr_shale_gapi = logs["GR"].quantile(0.95)`. Build `igr_log` once, then feed
it to both models. Because `2**(3.7*x) - 1` curves *below* the line `x/0.083`
... equivalently below `x` after the 0.083 scaling, the Larionov array sits at
or under the linear array everywhere. That is exactly the "reads less shale"
result, so `np.all(vsh_larionov_log <= vsh_linear_log)` is True.
