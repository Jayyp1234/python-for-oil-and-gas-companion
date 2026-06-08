# Hints

## Hint 1

Vogel's IPR ties one measured `(Pwf, q)` pair to the absolute open flow
potential `qo_max`. Start from the dimensionless form and isolate `qo_max`:

```
q_test / qo_max = 1 - 0.2*(pwf_test/Pe) - 0.8*(pwf_test/Pe)**2
qo_max          = q_test / (1 - 0.2*(pwf_test/Pe) - 0.8*(pwf_test/Pe)**2)
```

Define `ratio = pwf_test / Pe` first to keep it readable, then divide.

## Hint 2

Once `qo_max_from_test` works, the rest is plumbing. Call it on the embedded
test point, then sweep the drawdown with the verified `vogel_ipr`:

```python
qo_max = qo_max_from_test(PE, Q_TEST, PWF_TEST)
PWF_CURVE = np.linspace(0, PE, 200)
q_curve = vogel_ipr(PE, qo_max, PWF_CURVE)
q_at_zero = float(vogel_ipr(PE, qo_max, [0.0])[0])
q_at_half = float(vogel_ipr(PE, qo_max, [PE / 2])[0])
```

Pass `[0.0]` and `[PE/2]` as one-element lists and grab element `[0]`.
`vogel_ipr` always returns an array.

## Hint 3

Sanity-check the numbers. `qo_max` should come out about **1,921.6 STB/day**.
`q_at_zero` must equal `qo_max` exactly (at `Pwf = 0` the ratio is 0, so Vogel
returns `qo_max*(1 - 0 - 0)`). `q_at_half` should be about **1,345 STB/day**,
note this is *more* than half of `qo_max` (which would be 961), because at
`ratio = 0.5` Vogel gives `qo_max*(1 - 0.1 - 0.2) = 0.7*qo_max`. That extra
bulge is the two-phase concavity. If you plug your `qo_max` back into
`vogel_ipr` at `PWF_TEST` you should recover `Q_TEST = 1200` exactly; that
round-trip is the quickest check that your back-solve is correct.
