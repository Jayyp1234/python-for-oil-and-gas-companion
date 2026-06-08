import numpy as np


# ── (a) INDEPENDENT RECOMPUTE at FRESH b values the visible test never used ──
# Rebuild EUR a second way (inline) at b the ladder does not contain. A trap dict
# hardcoded to the visible b's cannot answer for these, and eur() must integrate.
def _reur(qi, Di, b, cap):
    t = np.arange(0, HORIZON)
    q = modified_hyperbolic(t, qi, Di, b, DMIN) if cap else hyperbolic(t, qi, Di, b)
    q = q[q >= ECON]
    return float(np.sum(q * DAYS))


for _b in (0.5, 0.75, 0.95):
    expect(eur(TRAP_QI, TRAP_DI, _b, cap=True), _reur(TRAP_QI, TRAP_DI, _b, True), tol={"abs": 1.0},
           name=f"capped EUR at fresh b={_b} matches an independent recompute")
    expect(eur(TRAP_QI, TRAP_DI, _b, cap=False), _reur(TRAP_QI, TRAP_DI, _b, False), tol={"abs": 1.0},
           name=f"uncapped EUR at fresh b={_b} matches an independent recompute")

# ── (b) The over-booking deepens with b on a FRESH ladder ───────────────
_fresh_infl = []
for _b in (0.4, 0.7, 0.95):
    c = _reur(TRAP_QI, TRAP_DI, _b, True)
    u = _reur(TRAP_QI, TRAP_DI, _b, False)
    _fresh_infl.append((u / c - 1) * 100)
expect_true(all(b > a for a, b in zip(_fresh_infl, _fresh_infl[1:])),
            name="fresh ladder: inflation rises monotonically with b")
expect_true(_fresh_infl[-1] > 100,
            name="fresh ladder: at b=0.95 the uncapped EUR more than doubles the capped",
            hint="A near-1 b is the over-booking edge regardless of the exact value.")

# ── (c) trap's reported values equal an independent recompute ────────────
for _b in (0.3, 0.6, 0.9, 0.99):
    expect(trap[_b]["capped"], _reur(TRAP_QI, TRAP_DI, _b, True), tol={"abs": 1.0},
           name=f"trap[{_b}].capped matches a from-scratch recompute")
    expect(trap[_b]["uncapped"], _reur(TRAP_QI, TRAP_DI, _b, False), tol={"abs": 1.0},
           name=f"trap[{_b}].uncapped matches a from-scratch recompute")

# ── (d) The cap genuinely bounds the tail: capped EUR barely grows with b ──
# Capped EUR across the ladder stays in a narrow band; uncapped fans out wildly.
_capped = [trap[b]["capped"] for b in (0.3, 0.6, 0.9, 0.99)]
_uncapped = [trap[b]["uncapped"] for b in (0.3, 0.6, 0.9, 0.99)]
expect_true((max(_capped) / min(_capped)) < 1.3,
            name="capped EUR stays bounded across the b ladder (< 1.3x spread)")
expect_true((max(_uncapped) / min(_uncapped)) > 2.5,
            name="uncapped EUR fans out > 2.5x across the same ladder -- the trap")

# ── (e) field_inflation must RESPOND to the fits passed in ───────────────
# The real field's inflation is exactly 0.0 (cap never bites), so a literal 0.0
# would pass any check of that one value. Defeat it: on a FRESH fits set with a
# long-life high-b well the inflation is large, and a 0.0 literal cannot match.
def _field_infl(fits):
    cap = sum(_reur(*fits[w], True) for w in fits)
    unc = sum(_reur(*fits[w], False) for w in fits)
    return (unc / cap - 1) * 100


_FRESH_FITS = {"trap": (1500.0, 0.008, 0.9), "steep": (2200.0, 0.045, 0.12)}
_expected = _field_infl(_FRESH_FITS)
expect_true(_expected > 50,
            name="sanity: the fresh fits (with a b=0.9 well) genuinely over-books (recompute)")
expect(field_inflation(_FRESH_FITS), _expected, tol={"rel": 1e-6},
       name="field_inflation matches an independent recompute on a fresh fits set",
       hint="field_inflation must sum the wells passed in -- a literal 0.0 cannot match a high-b field.")
expect_true(field_inflation(_FRESH_FITS) > 20,
            name="field_inflation on the high-b fresh fits is large and nonzero (a 0.0 literal fails)")

# ── (f) The real field really is safe (independent recompute, ~0%) ──────
expect(field_inflation_pct, _field_infl(FITS), tol={"abs": 0.2},
       name="real-field inflation matches an independent recompute (~0%)")
