# Hints

## Hint 1

`staged_hp` is the chapter's `compression_power` HP formula with **one change**:
you supply `n_stages` instead of letting the code pick it. So drop the
`ceil(ln r / ln 4)` line entirely and use the `n_stages` argument directly. The
ratio each stage handles is the `n_stages`-th root of the overall ratio:
```python
r_per_stage = r ** (1 / n_stages)
```

## Hint 2

Build the rest exactly like the chapter, remembering to convert suction
temperature to Rankine first:
```python
exponent = (k - 1) / k
T_s      = T_suction_F + 459.67            # Rankine
hp_per   = (0.0857 / eta) * (k / (k - 1)) * T_s * Z_avg \
           * (r_per_stage ** exponent - 1) * n_stages
total_hp = hp_per * q_mmscfd
T_discharge_F = T_s * r_per_stage ** exponent - 459.67
```
The `0.0857` is the GPSA base-condition constant: keep it, do not "simplify".
Return a dict with keys `'hp_per_mmscfd'`, `'total_hp'`, `'r_per_stage'`,
`'T_discharge_F'`.

## Hint 3

Now sweep the stage count and read off the comparison:
```python
hp_by_stage = [staged_hp(R, n, Q, T_SUCTION_F, Z_AVG)['hp_per_mmscfd']
               for n in [1, 2, 3, 4]]
hp1     = hp_by_stage[0]   # ~ 227 HP/MMscf/d, single stage
hp4     = hp_by_stage[3]   # ~ 174 HP/MMscf/d, four stages
tdisch1 = staged_hp(R, 1, Q, T_SUCTION_F, Z_AVG)['T_discharge_F']  # ~ 580 deg F
```
If `hp_by_stage` does not decrease as you add stages, your `r_per_stage` is not
the `n_stages`-th root; check the `** (1 / n_stages)` exponent. The 1→2 step
should save much more than the 3→4 step: that flattening curve is the
diminishing-returns story the exercise is about.
