# Hints

## Hint 1

A "balanced" pair means the injector pumps in exactly what the producer takes
out: `+q_stbd` at cell 0 and `-q_stbd` at cell `NX - 1`. Build one
`Reservoir1D` with the OML-58 constants, add both wells with `rate_stbd=`, and
`run(days, dt_days)`. You never touch BHP here; both wells are rate-controlled.

## Hint 2

After the run, the final pressures live in `sim.P` (a length-`NX` array). The
three things you return are:
```python
P_profile = sim.P
Pavg = float(np.mean(P_profile))           # mass balance pins this at ~4000 psi
gradient = float(P_profile[0] - P_profile[-1])  # injector minus producer
return Pavg, gradient, P_profile
```
Order matters: `(Pavg, gradient, P_profile)`.

## Hint 3

Then call it once and unpack:
```python
pavg_psi, gradient_psi, p_profile = run_pair(350.0)
```
Sanity check the numbers: `pavg_psi` should be `4000.0` to within rounding (a
balanced pair conserves average pressure), and `gradient_psi` should be about
`402` psi: a few hundred, positive, with the injector cell as the high end. If
the gradient comes back in the millions, you have re-introduced a transmissibility
or source-term bug; use the embedded `Reservoir1D` exactly as given.
