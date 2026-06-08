## Exercise 15.7: Compression Staging
For a compression ratio of 20:1, compare the total horsepower required for 1, 2, 3, and 4 stages. Plot HP vs. number of stages. Why does adding stages beyond a certain point yield diminishing returns?

---

A gathering-station compressor on OML 58 must lift wellhead gas across an
**overall ratio of 20:1**, far above the ~4:1 a single cylinder can handle
safely. The chapter's `compression_power()` auto-picks the stage count for you
(`n_stages = ceil(ln r / ln 4)`), which hides the very trade-off this exercise
is about. So here you force the stage count yourself and watch the horsepower,
and the discharge temperature, fall as you split the ratio across more stages.

The verified `compression_power()` and its GPSA adiabatic constant `0.0857` are
embedded for reference; **do not modify them or re-derive the physics.** Your
job is a *fixed-stage* twin of the same formula.

Write `staged_hp(r, n_stages, q_mmscfd, T_suction_F, Z_avg, k=1.28, eta=0.82)`
that returns a `dict`. Forcing `n_stages` (instead of auto-selecting it), mirror
the chapter HP formula exactly:

```python
r_per_stage  = r ** (1 / n_stages)
exponent     = (k - 1) / k
T_s          = T_suction_F + 459.67           # Rankine
hp_per       = (0.0857 / eta) * (k / (k - 1)) * T_s * Z_avg \
               * (r_per_stage ** exponent - 1) * n_stages
total_hp     = hp_per * q_mmscfd
T_discharge_F = T_s * r_per_stage ** exponent - 459.67
```

Return the dict with EXACTLY these keys:
`'hp_per_mmscfd'`, `'total_hp'`, `'r_per_stage'`, `'T_discharge_F'`.

Embedded constants (use them verbatim):
`R = 20.0` (overall ratio), `Q = 50.0` (MMscf/d),
`T_SUCTION_F = 80.0` (deg F), `Z_AVG = 0.95`.

Then build the comparison the tests read:

```python
hp_by_stage = [staged_hp(R, n, Q, T_SUCTION_F, Z_AVG)['hp_per_mmscfd']
               for n in [1, 2, 3, 4]]
hp1     = hp_by_stage[0]
hp4     = hp_by_stage[3]
tdisch1 = staged_hp(R, 1, Q, T_SUCTION_F, Z_AVG)['T_discharge_F']
```

> **Think about it:** at 20:1 a single stage runs near **580 deg F** at the
> discharge, hot enough to cook the lube oil and the valves. Splitting the
> ratio across stages drops both the horsepower and the per-stage discharge
> temperature, but the savings shrink fast: the 1→2 step buys far more than the
> 3→4 step. Why does each extra stage matter less than the last?
