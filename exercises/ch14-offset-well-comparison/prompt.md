## Exercise 14.8: Offset Well Comparison
Given time-depth data for three offset wells and the current well, plot all four on the same chart. Calculate the composite best performance (taking the fastest time at each depth from any well). How much time could be saved if the current well matched the composite best?

---

We'll benchmark the **current** well on OML 58 against **three offset wells** that
drilled the same hole section. A time-depth curve plots cumulative depth against
elapsed days; the standard way to compare rigs is to put every well on a common
depth grid and read off who reached each depth fastest.

The **current** well is the chapter's Well A. It lost two days to a stuck-pipe
event at 6,500 ft and reached TD (9,200 ft) in **24 days**. The three offsets
drilled cleaner. The **composite best** curve takes, at each depth, the *fastest*
time any one well achieved there: a synthetic "best of fleet" benchmark. If the
current well had matched that composite all the way down, how many days would it
have saved?

All four wells share the same depth grid. The data are embedded for you as
constants (**do not modify them**):

- `CURRENT_DEPTHS = [0,500,1500,3000,4500,5500,6500,7500,8500,9200]` (ft)
- `CURRENT_DAYS   = [0,0.5,1.5,3,5.5,8,11,16,20,24]`
- `OFFSET_B_DAYS  = [0,0.5,1.5,3,5,7.5,10,13,16.5,20]`
- `OFFSET_C_DAYS  = [0,0.6,1.8,3.5,5.2,7,9.5,12,15,18.5]`
- `OFFSET_D_DAYS  = [0,0.55,1.6,3.2,5.3,7.8,10.5,13.5,17,21]`
- `DEPTH_GRID = np.arange(0, 9201, 200.0)`: the common comparison grid (47 nodes)

Each offset uses the same depths as `CURRENT_DEPTHS`. The wells list for the
composite includes **all four** wells (current + B + C + D).

Your tasks:

1. Write `interp_days(depths, days, query_depths=DEPTH_GRID)`, a thin
   `np.interp` wrapper that resamples one well's `(depths, days)` onto
   `query_depths` and returns the interpolated days array.

2. Write `composite_best(wells, query_depths=DEPTH_GRID)` where `wells` is a list
   of `(depths, days)` tuples. Interpolate every well onto `query_depths` and
   return the **element-wise minimum** days across all wells at each depth: the
   fastest time any well achieved at that depth. Return an `np.ndarray` the same
   length as `query_depths`.

3. Write `time_savings(current, wells, query_depths=DEPTH_GRID)` where `current`
   is the `(depths, days)` tuple for the current well. Return the float
   `current_total_days - composite_total_days`, i.e. the current well's final day
   minus the composite curve's final day: the days that could be saved if the
   current well had matched the composite best at TD.

4. Build the four-well list (current + B + C + D), then assign:
   - `composite_curve`: `composite_best(...)` over `DEPTH_GRID` (length 47).
   - `current_total`: the current well's final days (`float`).
   - `composite_total`: the composite curve's final value (`float`).
   - `savings_days`: `time_savings(...)` for the current well vs. all four.

> **Think about it:** the composite curve is a *lower envelope*. At every depth
> it can never be slower than any single well, so `composite_curve` should sit at
> or below the current well's own curve everywhere, and it can only increase with
> depth (you never un-drill footage). Why is the composite final day exactly the
> fastest offset's TD time whenever one well dominates the bottom hole section?
