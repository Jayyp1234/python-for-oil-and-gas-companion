Cutoffs are where petrophysics meets the bank. On **OD-003 (OML 58)** the
full evaluation is already done for you: every sample in `logs` now carries
`VSHALE`, `PHIE`, and `SW`. What's left is the decision: which samples *count*
as pay, and what that decision is worth.

A sample is **net pay** when it clears all three cutoffs at once:

> `VSHALE < vsh_max` **and** `PHIE > phie_min` **and** `SW < sw_max`

Each qualifying sample is `step_ft` thick (here 0.5 ft), so net pay in feet is
just `count(passing) × step_ft`.

Write two functions:

1. `net_pay_ft(logs, vsh_max, phie_min, sw_max, step_ft=STEP_FT)`: return the
   net pay (feet) for one set of cutoffs.
2. `pay_value_usd(net_pay_ft, per_ft=2_000_000)`: at **$2 million per foot**
   of recoverable reserves, return the dollar value of that pay.

Then build a `summary` dict mapping each cutoff name to its net pay, running
all three sets:

| Set     | `vsh_max` | `phie_min` | `sw_max` |
|---------|-----------|------------|----------|
| Tight   | 0.30      | 0.12       | 0.50     |
| Base    | 0.40      | 0.08       | 0.60     |
| Relaxed | 0.50      | 0.05       | 0.70     |

```python
summary = {
    "Tight":   net_pay_ft(logs, 0.30, 0.12, 0.50),
    "Base":    net_pay_ft(logs, 0.40, 0.08, 0.60),
    "Relaxed": net_pay_ft(logs, 0.50, 0.05, 0.70),
}
```

Looser cutoffs can only *add* footage, never remove it, so the numbers must
climb Tight ≤ Base ≤ Relaxed. The gap between them, multiplied out, is the
reserves you're betting on a cutoff call.
