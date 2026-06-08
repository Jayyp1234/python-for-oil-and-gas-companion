import numpy as np


# ── (a) INDEPENDENT FROM-SCRATCH RECOMPUTE at FRESH prices ──────────────
# Rebuild the field NPV a second way (inline, never calling field_npv) at prices
# the visible test never used. A field_npv that ignores `price` cannot match.
def _recompute(price, disc=0.10):
    tot = 0.0
    for w, (qi, Di, b) in FITS.items():
        t = np.arange(0, 360)
        q = modified_hyperbolic(t, qi, Di, b, DMIN)
        q = q[q >= ECON]
        cf = q * DAYS * (price - OPEX_VAR) - OPEX_FIX
        tot += float(np.sum(cf / np.power(1 + disc, np.arange(len(q)) / 12.0)))
    return tot / 1e6


for _p in (38, 63, 88):
    expect(field_npv(_p), _recompute(_p), tol={"abs": 1e-4},
           name=f"field_npv(${_p}) matches an independent from-scratch recompute",
           hint="field_npv must actually evaluate the discounted cash flow at the given price.")

# ── (a2) NON-DEFAULT DISCOUNT RATE -- defeats a price-only line cheat ────
# field NPV is linear in price, so a hardcoded line in `price` reproduces every
# disc=0.10 test. But NPV is NOT linear in the discount rate, so evaluating at a
# different disc forces a real discounted-cash-flow forecast to exist.
for _disc in (0.05, 0.15):
    expect(field_npv(60, disc=_disc), _recompute(60, _disc), tol={"abs": 1e-4},
           name=f"field_npv($60, disc={_disc}) matches an independent recompute",
           hint="npv_of must discount real forecast cash flows -- a price-only formula cannot match a changed discount rate.")
expect_true(abs(field_npv(60, disc=0.15) - field_npv(60, disc=0.05)) > 10,
            name="changing the discount rate moves field NPV (the cash flow is genuinely discounted)",
            hint="A 5% vs 15% discount on the same barrels must differ by tens of $MM.")

# ── (b) LINEARITY invariant: NPV is linear in price, so equal price steps ─
# move NPV by an equal amount. A constant (or any price-blind) return fails this.
_d1 = field_npv(60) - field_npv(50)
_d2 = field_npv(70) - field_npv(60)
_d3 = field_npv(80) - field_npv(70)
expect_true(_d1 > 5 and abs(_d1 - _d2) < 0.5 and abs(_d2 - _d3) < 0.5,
            name="field NPV rises by a constant amount per $10 of oil price (linear in price)",
            hint="Revenue is linear in price; fixed opex and discounting do not bend it.")

# ── (c) STRICT MONOTONICITY across a fresh price ladder ─────────────────
_ladder = [field_npv(p) for p in (35, 45, 60, 80, 95)]
expect_true(all(b > a for a, b in zip(_ladder, _ladder[1:])),
            name="field NPV strictly increases along a fresh price ladder")

# ── (d) BREAK-EVEN reproduced by an independent search ──────────────────
_be = min(p for p in range(10, 80) if _recompute(p) > 0)
expect(breakeven, _be, tol={"abs": 0},
       name="break-even matches an independent break-even search",
       hint="The lowest whole-dollar price with positive field NPV is well defined.")
expect_true(_recompute(breakeven) > 0 >= _recompute(breakeven - 1),
            name="break-even is a true zero-crossing (NPV<=0 one dollar below, >0 at it)")

# ── (e) The $50 hurdle verdict is the honest one ────────────────────────
expect_true(clears_50 == bool(_recompute(50) > 0),
            name="clears_50 equals the independently recomputed $50 verdict")
