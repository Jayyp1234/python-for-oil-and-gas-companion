# Hints

## Hint 1

The two correlations are already written for you. Beggs-Robinson is a chain:
first get the **dead-oil** (gas-free) viscosity from temperature and API with
`beggs_robinson_dead_oil(T_F, API)`, then feed that into
`beggs_robinson_live_oil(mu_od, Rs)` to fold in the dissolved gas. Loop over
the API list and call them in that order.

## Hint 2

For each API, build a small dict with three keys:

```python
mu_dead_cp = float(beggs_robinson_dead_oil(T_F, api))
mu_live_cp = float(beggs_robinson_live_oil(mu_dead_cp, Rs))
reduction_pct = (mu_dead_cp - mu_live_cp) / mu_dead_cp * 100.0
```

Store each of these under the API value as the key, e.g.
`out[api] = {"mu_dead_cp": ..., "mu_live_cp": ..., "reduction_pct": ...}`.

## Hint 3

Return the dict from `viscosity_by_api`, then call it once to make `profile`:

```python
profile = viscosity_by_api([20, 32, 45], T_F=180.0, Rs=500.0)
```

You should see live viscosity fall sharply as API rises, roughly 1.54 cp at
20° API down to about 0.41 cp at 45° API, with dissolved gas cutting each
dead-oil value by 60–85%. For the optional plot, pull
`mu_live_cp` for each API and `ax.plot(apis, mu_live, marker="o")`, then set
the x-label to "API gravity (°API)" and the y-label to
"Live oil viscosity (cp)".
