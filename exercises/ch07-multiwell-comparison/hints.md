# Hints

## Hint 1

You already have the single-well pipeline from earlier exercises: Vshale,
density porosity, PHIE, Archie Sw, net-pay cutoffs. `evaluate_well` is just
that pipeline wrapped to return a dict. `compare_wells` loops over the wells,
calls `evaluate_well` on each, and collects the rows into a DataFrame.

## Hint 2

Inside `evaluate_well`: build `vsh_frac` from the linear GR model
(`gr.quantile(0.05)` clean, `gr.quantile(0.95)` shale), `phid_frac` from
density (`rho_ma=2.65`, `rho_fl=1.0`), then `phie_frac = (phid+nphi)/2 * (1-vsh)`.
Compute Archie `Sw` only where `phie_frac > 0.01` (set the rest to 1). The
net-pay mask is `(vsh < 0.40) & (phie > 0.08) & (sw < 0.60)`; `net_pay_ft` is
`int(mask.sum()) * STEP_FT`. Average `phie`/`sw` only over the masked feet;
guard against an empty mask with `0.0`.

## Hint 3

```python
def compare_wells(wells):
    rows = []
    for name, logs in wells.items():
        row = {"well": name}
        row.update(evaluate_well(logs))
        rows.append(row)
    df = pd.DataFrame(rows, columns=["well", "gross_ft", "net_pay_ft",
                                     "n2g", "phie_pay", "sw_pay"])
    return df.sort_values("net_pay_ft", ascending=False).reset_index(drop=True)
```

`n2g` is simply `net_pay_ft / gross_ft`. Because OD-007 has the thickest pay
sand, it ends up on top after the descending sort.
