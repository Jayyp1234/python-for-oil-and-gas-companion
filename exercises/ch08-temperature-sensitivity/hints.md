# Hints

## Hint 1

You only need one helper: `standing_bubble_point` is already given. Loop over
`temps_f` and call it once per temperature, collecting the answers into a dict
whose **keys are the temperatures** and whose values are the bubble points.

## Hint 2

A dict comprehension is the cleanest form:

```python
def pb_vs_temperature(temps_f, Rs, gamma_g, API):
    return {T: float(standing_bubble_point(Rs, gamma_g, T, API)) for T in temps_f}
```

Then call it once and store the result in `pb_by_temp`. Don't re-key by
`0, 1, 2, ...`; the grader expects the actual temperatures (100, 120, ...).

## Hint 3

The physics check is automatic if you compute Standing honestly: the
`10**(0.00091*T_F - ...)` factor grows as `T_F` grows, so `Pb` rises with every
step. Hotter oil holds less gas in solution, so a higher pressure is needed to
keep the same `Rs` dissolved; that's why `pb_by_temp[300] > pb_by_temp[100]`.
Build `pb_by_temp = pb_vs_temperature(temps_f, RS_SCF_STB, GAMMA_G, API)`.
