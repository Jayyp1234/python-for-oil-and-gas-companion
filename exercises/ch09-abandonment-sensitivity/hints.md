# Hints

## Hint 1

This exercise is a thin wrapper around the embedded `eur_hyperbolic` function:
you do not derive any decline math yourself. For each abandonment rate in
`q_ab_list`, all you do is call
`eur_hyperbolic(qi_bopd, di_per_month, b_factor, q_abandon_bopd)` and remember
the answer. The qi/Di/b stay fixed; only `q_abandon` changes from call to call.
Because `qi` is bopd but `Di` is per month, that raw result is in bopd·months;
multiply it by `DAYS_PER_MONTH` (30.44) to get the EUR in barrels.

## Hint 2

Build a dict. Loop over `q_ab_list`, and for each `q_abandon_bopd` set
`table[q_abandon_bopd] = eur_hyperbolic(qi_bopd, di_per_month, b_factor,
q_abandon_bopd) * DAYS_PER_MONTH`. Use the abandonment rate itself as the key
(do not round or rename it) so `eur_table[20.0]` looks up the EUR for a 20 bopd
economic limit. Return the dict. Wrapping each EUR in `float(...)` keeps the
values plain Python floats.

## Hint 3

Finally call the function on the OD-014 fit and store the result:
`eur_table = eur_vs_abandonment(QI_BOPD, DI_PER_MONTH, B_FACTOR, Q_AB_LIST)`.
Sanity check: because `Q_AB_LIST` is in ascending order (5, 10, 20, 50, 100),
the EURs should come out in *descending* order. `eur_table[5.0]` is the
largest and `eur_table[100.0]` the smallest. If your table is not monotonically
decreasing, you have likely swapped an argument in the `eur_hyperbolic` call.
