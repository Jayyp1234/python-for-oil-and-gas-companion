# Hints

## Hint 1

`ooip_for_params` is just the chapter's Havlena-Odeh solve with the four inputs
substituted in. Call `calculate_mbe_terms(...)` passing `boi`, `swi`, `cw`, `cf`
in their slots (everything else stays at the canonical values), then fit through
the origin. The one trap: the `t = 0` row has `Eo + Efw = 0`, so slice it off
with `[1:]` before calling `ooip_through_origin(Eo + Efw, F)`. At the base
inputs you should get back `~= 50,000,000` STB.

## Hint 2

For `sensitivity`, loop over `("cf", "cw", "swi", "boi")`. For each name, copy
`base_params` twice, set just that one key to `0.8 * base` (low) and `1.2 * base`
(high), leaving the other three untouched, and call `ooip_for_params(...)` on
each copy. Store `(n_low, n_high, abs(n_high - n_low))`. Because all four
parameters only enter through `Efw = Boi*(cw*Swi + cf)*dP/(1 - Swi)` (and `boi`
also through `Eo`), raising any of them grows the denominator and *lowers* OOIP
(so `n_high < n_low` for `cf`, `cw`, `swi`).

## Hint 3

Sort the parameters by their swing, largest first:
`order = sorted(tornado, key=lambda k: tornado[k][2], reverse=True)`. To put the
widest bar at the top of a `barh` chart, iterate `reversed(order)` (so index 0 =
bottom = smallest) and draw each bar from `min(low, high)` with
`width=abs(high-low)`: `ax.barh(i, width=hi-lo, left=min(lo,hi))`. Set the
y-ticks to the parameter names and drop an `ax.axvline(base_ooip)` reference.
On this dataset `cf` is the widest bar; that is where extra core data pays off.
