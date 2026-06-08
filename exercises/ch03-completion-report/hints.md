# Hints

## Hint 1

Each zone is a dict. `net_pay_ft` and `total_perforations` are both a
`sum(...)` over a generator expression. Pull `bottom_ft - top_ft` out as
the thickness in each.

## Hint 2

`zone_flow_index` is the engineering core: a zone flows in proportion to
its permeability-thickness (`perm_md × thickness`) and inversely with its
skin. Divide by `(LN_RE_RW + skin)`, with `LN_RE_RW = 7.0`.

## Hint 3

For `flow_contribution`, first compute the total flow index across all
zones, then build a dict comprehension mapping each `z["formation"]` to
`100 * zone_flow_index(z) / total`. The values will sum to 100.
