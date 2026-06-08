# Hints

## Hint 1

The hard work is already done for you by the embedded `corey_relperm` and
`fractional_flow`. You only feed them the right viscosities. Water viscosity is
fixed at `MU_W_CP = 0.5`; the oil viscosity for a given mobility ratio is
`mu_o_cp = M * MU_W_CP`. Evaluate `fractional_flow` on the shared `SW` grid;
never build your own grid.

## Hint 2

`fw_curves` is a one-line dict comprehension over `M_list`:
```python
return {M: fractional_flow(SW, SWI, SOR, M * MU_W_CP, MU_W_CP) for M in M_list}
```
Each value is a full length-`NPTS` array, not a single number.

## Hint 3

The Welge front is the saturation whose **secant slope from the connate-water
point** is steepest. The first grid point has `Sw == Swi`, which would divide by
zero. Guard it and ignore that point before taking the arg-max:
```python
slope = fw / (Sw - Swi + 1e-12)
valid = Sw > Swi + 1e-9
idx = int(np.argmax(np.where(valid, slope, -np.inf)))
return float(Sw[idx])
```
Then wire up `front_by_M = {M: welge_front(SW, fw_curves([M])[M], SWI) for M in M_LIST}`.

## Hint 4

For the plot, loop one `ax.plot(SW, curves[M], label=f"M = {M}")` per `M`, then
set an x-label, a y-label, a title, and call `ax.legend()`. Return the `Figure`
from `plt.subplots`, not the axes. Sanity check the trend: as `M` goes 2 -> 50
the front saturation `Sw_f` falls (~0.682 -> ~0.559 -> ~0.440), so an
unfavourable mobility ratio sweeps less oil before water breakthrough.
