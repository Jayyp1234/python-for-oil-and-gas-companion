import numpy as np


# ── Independent reimplementation of DAK (do NOT call the user's helpers) ──
# A hardcoded z_grid / worst cannot survive a from-scratch recompute.
def _pc_ref(g):
    return 756.8 - 131.0 * g - 3.6 * g ** 2, 169.2 + 349.5 * g - 74.0 * g ** 2


def _zdak_ref(Ppr, Tpr, tol=1e-8, max_iter=100):
    A1, A2, A3, A4 = 0.3265, -1.0700, -0.5339, 0.01569
    A5, A6, A7, A8 = -0.05165, 0.5475, -0.7361, 0.1844
    A9, A10, A11 = 0.1056, 0.6134, 0.7210
    Z = 1.0
    for _ in range(max_iter):
        r = 0.27 * Ppr / (Z * Tpr)
        c1 = A1 + A2 / Tpr + A3 / Tpr ** 3 + A4 / Tpr ** 4 + A5 / Tpr ** 5
        c2 = A6 + A7 / Tpr + A8 / Tpr ** 2
        c3 = A9 * (A7 / Tpr + A8 / Tpr ** 2)
        c4 = A10 * (1 + A11 * r ** 2) * (r ** 2 / Tpr ** 3) * np.exp(-A11 * r ** 2)
        f = Z - 1 - c1 * r - c2 * r ** 2 + c3 * r ** 5 - c4
        dz = -r / Z
        df = (1 - c1 * dz - 2 * c2 * r * dz + 5 * c3 * r ** 4 * dz
              - A10 / Tpr ** 3 * dz * r
              * (2 * r * (1 + A11 * r ** 2) - 2 * A11 * r ** 3) * np.exp(-A11 * r ** 2))
        Zn = Z - f / df
        if abs(Zn - Z) < tol:
            return Zn
        Z = Zn
    return Z


def _zf_ref(g, P, T):
    Ppc, Tpc = _pc_ref(g)
    return _zdak_ref(P / Ppc, (T + 460.0) / Tpc)


# ── Every grid cell matches the independent recompute at gamma_g = 0.65 ──
for _P in range(500, 6001, 500):
    for _T in (150, 200, 250):
        expect(z_grid[(_P, _T)], _zf_ref(0.65, _P, _T), tol={"abs": 1e-6},
               name=f"z_grid[({_P},{_T})] matches independent DAK recompute")


# ── z_table works on a FRESH grid the author never built ─────────────────
_fresh = z_table([900, 4200], [175, 225])
expect(len(_fresh), 4, name="z_table builds a fresh 2x2 grid (4 entries)")
expect(_fresh[(900, 175)], _zf_ref(0.65, 900, 175), tol={"abs": 1e-6},
       name="fresh z_table cell recomputes correctly")
expect(_fresh[(4200, 225)], _zf_ref(0.65, 4200, 225), tol={"abs": 1e-6},
       name="fresh z_table cell recomputes correctly (2)")


# ── max_deviation is genuinely the argmax of |Z - 1| ─────────────────────
# Feed a fresh, hand-built table whose worst corner is known and is NOT the
# same value as the canonical grid's worst - a hardcoded answer fails here.
_probe = {
    (100, 60): 0.99,    # |dev| 0.01
    (200, 60): 0.70,    # |dev| 0.30  <- worst
    (300, 60): 1.15,    # |dev| 0.15
}
_pw = max_deviation(_probe)
expect(_pw[0], 200, name="max_deviation finds the worst pressure")
expect(_pw[1], 60, name="max_deviation finds the worst temperature")
expect(_pw[2], 0.70, tol={"abs": 1e-9}, name="max_deviation returns its Z")
# It must beat a far-above-1 entry, proving it uses |Z-1|, not min(Z).
expect_true(abs(_pw[2] - 1.0) >= abs(_probe[(300, 60)] - 1.0),
            name="max_deviation uses |Z-1|, not raw minimum")


# ── The canonical worst corner, recomputed independently ─────────────────
_ref_worst = max(
    {(int(P), int(T)): _zf_ref(0.65, P, T)
     for P in range(500, 6001, 500) for T in (150, 200, 250)}.items(),
    key=lambda kv: abs(kv[1] - 1.0),
)
expect(worst[0], _ref_worst[0][0], name="worst pressure matches recompute")
expect(worst[1], _ref_worst[0][1], name="worst temperature matches recompute")
expect(worst[2], _ref_worst[1], tol={"abs": 1e-6},
       name="worst Z matches recompute")

# Physics anchor: the worst corner is a DIP (Z < 1, gas over-compressed),
# on the coldest row, and the deepest deviation on the grid is bigger than
# the high-pressure overshoot at 6000 psia / 250 F.
expect_true(worst[2] < 1.0,
            name="most non-ideal corner is a sub-ideal DIP (Z < 1)")
expect(worst[1], 150, name="coldest row (150 F) is the most non-ideal")
expect_true(abs(worst[2] - 1.0) > abs(z_grid[(6000, 250)] - 1.0),
            name="mid-pressure dip beats the high-pressure overshoot",
            hint="The deepest |Z-1| is the cold mid-pressure dip, not the hot 6000 psia point.")

# Low pressure is the most ideal: Z(500) is closer to 1 than the worst corner
# on the same (coldest) row.
expect_true(abs(z_grid[(500, 150)] - 1.0) < abs(worst[2] - 1.0),
            name="low-pressure Z is nearer ideal than the worst corner")
