# Hints

## Hint 1

The hard part is the inverse. Standing's correlation gives you `Pb` from
`Rs`; here you want `Rs` from a pressure. Start from the `Pb` equation and
peel it back algebraically: divide by 18.2, add 1.4, divide out the
`10**(0.00091*T_F - 0.0125*API)` term, then undo the `0.83` power by raising
to `1/0.83`, and finally multiply by `gamma_g`.

## Hint 2

The closed form is

```python
exponent = 0.00091 * T_F - 0.0125 * API
Rs = gamma_g * ((P / 18.2 + 1.4) / 10 ** exponent) ** (1.0 / 0.83)
```

Sanity check it: feeding the result back into `standing_bubble_point` must
return your original `P`. That round-trip is exactly what the grader checks.

## Hint 3

For the table, loop over the pressures and build a dict keyed by `P`:

```python
out = {}
for P in pressures:
    out[P] = {
        "rs_vb": float(vasquez_beggs_Rs(P, T_F, API, gamma_gs)),
        "rs_standing": float(rs_from_standing_pb(P, gamma_g, T_F, API)),
    }
return out
```

Then set `table = rs_table(PRESSURES)`. Both predictions should rise as
pressure rises.
