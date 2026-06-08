# Hints

## Hint 1

`pwh_sweep` is just a loop over the grid. For each `pwh` in `pwh_values`, call
the embedded `find_operating_rate(Pe, Pb, J, pwh, depth, tubing_id)` and collect
the answers into a numpy array, one operating rate per wellhead pressure. Do
**not** re-solve the nodal problem yourself; the verified function already does
the IPR/TPR intersection (and returns `0.0` when there is no intersection).

```python
return np.array([
    find_operating_rate(Pe, Pb, J, pwh, depth, tubing_id)
    for pwh in pwh_values
])
```

## Hint 2

`flowing_limit` looks for the *first* (lowest) backpressure at which the well is
dead. A dead well shows up as a rate of `0.0` (that is the "no bracket" signal
`find_operating_rate` returns when `brentq` cannot find a sign change). Zip the
two arrays together, keep the `pwh` values whose rate is `<= 0.0`, and take the
minimum, or return `None` if none are dead:

```python
dead = [pwh for pwh, r in zip(pwh_values, rates) if r <= 0.0]
return min(dead) if dead else None
```

## Hint 3

Run the sweep once and pull out the named outputs:

```python
rates = pwh_sweep(PE, PB, J, DEPTH, TUBING_ID, PWH_VALUES)
kill_pwh = flowing_limit(rates, PWH_VALUES)
rate_at_50 = float(rates[0])
rate_at_250 = float(rates[4])
```

Sanity check: the rate stays around 4,200 STB/d (it even nudges *up* on the
low-backpressure loading limb) and then drops straight to `0`; this well dies
at `Pwh = 300` psi on this grid (alive at 250, dead at 300). The death is a
cliff, not a fade: once the tubing curve no longer reaches the inflow curve,
there is simply no operating point, and piling on more backpressure can never
bring it back.
