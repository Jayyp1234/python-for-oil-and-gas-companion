## Exercise 10.6: Schilthuis Water Influx
Implement the Schilthuis water influx model for an aquifer with influx constant $k$ = 150 RB/psi/year. Using the pressure history from Exercise 10.2 and assuming annual time steps, calculate the cumulative water influx at each pressure step. Then re-estimate OOIP accounting for this influx.

---

The **OML 58** block from this chapter looked like a textbook depletion drive:
plot the underground withdrawal `F` against the expansion term `Eo + Efw` and the
points fall on a straight line through the origin whose slope is the OOIP;
about **50 million STB**, with an R² of essentially 1.0. Clean. Flat Campbell
plot. No drama.

But suppose the block is *not* fully closed. A modest aquifer is leaning on the
reservoir, pushing water in as pressure drops. That water influx `We` is energy
the reservoir did not have to spend from its own expansion, and if you leave it
out of the balance, **the aquifer's support masquerades as extra oil.** The
straight line through the origin tilts, and the slope you read off as "OOIP"
is too big. You book barrels that aren't there.

**Schilthuis** gave the simplest aquifer model: *steady-state* influx, where the
water enters at a rate proportional to the pressure drawdown `(Pi - P)`. Over
annual time steps (`dt = 1 yr`) the cumulative influx is

```
We(t) = k * Σ (Pi - P_i) * dt        # summed over all steps up to time t
```

with influx constant `k = 150 RB/psi/yr`. Pressure has fallen 200 psi each year
from the initial 4,000 psi, so the drawdown (and therefore the influx rate)
grows year over year.

Write two functions.

**1. `cumulative_we(P_psi, Pi, k, dt=1.0)`** -> a NumPy array of cumulative water
influx `We` (RB), one entry per pressure step. Each entry is `k` times the
running cumulative sum of `(Pi - P) * dt`. At the initial pressure the drawdown
is zero, so `We[0] = 0`, and because every later drawdown is positive, `We` is
**monotonically increasing**.

**2. `ooip_with_influx(F, Eo, Efw, We)`** -> the OOIP (STB) when influx is
accounted for. Subtract the influx from the withdrawal first, then regress the
*corrected* withdrawal `(F - We)` against `(Eo + Efw)` through the origin using
the provided `ooip_through_origin` helper. (Skip the `t = 0` row, where every
term is zero.) Return just the slope `N`.

The MBE terms (`F`, `Eo`, `Efw`) and the `ooip_through_origin` helper are given
to you, already computed from the canonical undersaturated dataset. Above the
bubble point the gas term cancels, so `F` reduces to `Np * Bo`, `Eo` is positive
and rises as pressure drops, and the no-influx OOIP comes out near 50 MMSTB.

Compute both numbers and store them:

- `we_rb` = `cumulative_we(P_psi, Pi, K_RB_PSI_YR)`
- `ooip_no_influx_stb` = `ooip_through_origin((Eo + Efw)[1:], F[1:])[0]`
- `ooip_with_influx_stb` = `ooip_with_influx(F, Eo, Efw, we_rb)`

You should find the no-influx OOIP near **50.0 MMSTB** and the influx-corrected
OOIP near **34.9 MMSTB**, roughly 30% lower. Subtracting a positive `We` lowers
the apparent withdrawal at every step, so the line through the origin is less
steep and the honest OOIP is **smaller**. The lesson: a reservoir with hidden
aquifer support will *over*-state its oil in place if you treat it as a closed
tank. The 15 million "extra" barrels were really the aquifer doing the work.
