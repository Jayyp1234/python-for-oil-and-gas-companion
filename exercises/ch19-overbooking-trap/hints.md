# Hints

## Hint 1

`eur` is the chapter's `eur_from` with a switch for the cap. The only difference
between the two cases is which forecast you integrate:
```python
def eur(qi, Di, b, cap=True):
    t = np.arange(0, HORIZON)
    q = modified_hyperbolic(t, qi, Di, b, DMIN) if cap else hyperbolic(t, qi, Di, b)
    q = q[q >= ECON]
    return float(np.sum(q * DAYS))
```
`HORIZON` is deliberately long so the uncapped tail has room to play out.

## Hint 2

Part 1 is the honest confirmation: sum the real wells both ways:
```python
capped   = sum(eur(*FITS[w], cap=True)  for w in FITS)
uncapped = sum(eur(*FITS[w], cap=False) for w in FITS)
field_inflation_pct = (uncapped / capped - 1) * 100        # ~ 0.0
```
It comes back near zero because these wells decline steeply; they hit the
economic limit long before the terminal switch would ever fire.

## Hint 3

Part 2 builds the trap across `B_LADDER`:
```python
trap = {}
for b in B_LADDER:
    c = eur(TRAP_QI, TRAP_DI, b, cap=True)
    u = eur(TRAP_QI, TRAP_DI, b, cap=False)
    trap[b] = dict(capped=c, uncapped=u, inflation_pct=(u / c - 1) * 100)
```
Inflation climbs ~7% → ~49% → ~144% → ~191% as `b` goes 0.3 → 0.99. At `b ≈ 1`
the hyperbolic tail decays so slowly that the well "produces" above the economic
limit for centuries: barrels no auditor will let you book. A `b` pinned at its
upper fitting bound is the real warning sign: it usually means the hyperbolic
model is wrong for that well, not that the well will flow forever.
