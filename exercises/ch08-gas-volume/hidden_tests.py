import numpy as np


# ── Independent recompute of the whole chain (don't trust the user's
#    z_factor / bg / analyze blindly - rebuild Z from the DAK iteration
#    so a hardcoded result dict cannot pass) ───────────────────────────────
def _ppc_tpc_ref(gamma_g):
    ppc = 756.8 - 131.0 * gamma_g - 3.6 * gamma_g ** 2
    tpc = 169.2 + 349.5 * gamma_g - 74.0 * gamma_g ** 2
    return ppc, tpc


def _z_ref(gamma_g, P, T_F):
    ppc, tpc = _ppc_tpc_ref(gamma_g)
    ppr, tpr = P / ppc, (T_F + 460.0) / tpc
    A1, A2, A3, A4 = 0.3265, -1.0700, -0.5339, 0.01569
    A5, A6, A7, A8 = -0.05165, 0.5475, -0.7361, 0.1844
    A9, A10, A11 = 0.1056, 0.6134, 0.7210
    Z = 1.0
    for _ in range(200):
        rho_r = 0.27 * ppr / (Z * tpr)
        c1 = A1 + A2 / tpr + A3 / tpr ** 3 + A4 / tpr ** 4 + A5 / tpr ** 5
        c2 = A6 + A7 / tpr + A8 / tpr ** 2
        c3 = A9 * (A7 / tpr + A8 / tpr ** 2)
        c4 = A10 * (1 + A11 * rho_r ** 2) * (rho_r ** 2 / tpr ** 3) * np.exp(-A11 * rho_r ** 2)
        f = Z - 1 - c1 * rho_r - c2 * rho_r ** 2 + c3 * rho_r ** 5 - c4
        d = -rho_r / Z
        df = (1 - c1 * d - 2 * c2 * rho_r * d + 5 * c3 * rho_r ** 4 * d
              - A10 / tpr ** 3 * d * rho_r
              * (2 * rho_r * (1 + A11 * rho_r ** 2) - 2 * A11 * rho_r ** 3) * np.exp(-A11 * rho_r ** 2))
        Z_new = Z - f / df
        if abs(Z_new - Z) < 1e-10:
            return Z_new
        Z = Z_new
    return Z


def _bg_ref(z, T_F, P):
    return 0.02829 * z * (T_F + 460.0) / P


# ── Anchor the initial pool (4500 psia) against the recompute ────────────
_z_i = _z_ref(0.72, 4500.0, 220.0)
_bg_i = _bg_ref(_z_i, 220.0, 4500.0)
_vol_i = 50e9 * _bg_i

expect(initial["z"], _z_i, tol={"abs": 1e-6},
       name="initial Z matches independent DAK recompute")
expect(initial["bg"], _bg_i, tol={"abs": 1e-9},
       name="initial Bg matches recompute (Bg = 0.02829*Z*680/4500)")
expect(initial["res_volume_rcf"], _vol_i, tol={"rel": 1e-9},
       name="initial reservoir volume = gas_scf * Bg")

# ── Anchor the depleted pool (2000 psia) against the recompute ───────────
_z_d = _z_ref(0.72, 2000.0, 220.0)
_bg_d = _bg_ref(_z_d, 220.0, 2000.0)
_vol_d = 50e9 * _bg_d

expect(depleted["z"], _z_d, tol={"abs": 1e-6},
       name="depleted Z matches independent DAK recompute")
expect(depleted["bg"], _bg_d, tol={"abs": 1e-9},
       name="depleted Bg matches recompute")
expect(depleted["res_volume_rcf"], _vol_d, tol={"rel": 1e-9},
       name="depleted reservoir volume = gas_scf * Bg")

# ── The functions must agree with the recompute when called FRESH ────────
# (fresh inputs, not the canonical pool, so a hardcoded analyze() fails).
_z_fresh = _z_ref(0.65, 3200.0, 180.0)
expect(bg_rcf_scf(_z_fresh, 180.0, 3200.0),
       _bg_ref(_z_fresh, 180.0, 3200.0), tol={"abs": 1e-9},
       name="bg_rcf_scf reproduces Bg on a fresh point")

_fresh = analyze(12.5e9, 0.65, 180.0, 3200.0)
expect(_fresh["z"], _z_fresh, tol={"abs": 1e-6},
       name="analyze reproduces Z on a fresh pool")
expect(_fresh["bg"], _bg_ref(_z_fresh, 180.0, 3200.0), tol={"abs": 1e-9},
       name="analyze reproduces Bg on a fresh pool")
expect(_fresh["res_volume_rcf"], 12.5e9 * _bg_ref(_z_fresh, 180.0, 3200.0),
       tol={"rel": 1e-9}, name="analyze reproduces reservoir volume fresh")

# reservoir_volume_rcf is exactly linear in gas_scf.
expect(reservoir_volume_rcf(2.0, 7.0), 14.0, tol={"abs": 1e-12},
       name="reservoir_volume_rcf is gas_scf * bg")

# ── Physical relationships, anchored ─────────────────────────────────────
# Real-gas compression: initial Z sits below the ideal-gas value of 1.
expect_true(initial["z"] < 1.0,
            name="initial Z < 1 (gas more compressible than ideal)")

# Drawdown expands the gas: lower P -> larger Bg -> bigger reservoir volume.
expect_true(depleted["bg"] > initial["bg"]
            and depleted["res_volume_rcf"] > initial["res_volume_rcf"],
            name="drawdown expands the gas (Bg and volume both rise)")

# The expansion ratio equals the independent Bg ratio (and exceeds 1).
expect(expansion_ratio, _bg_d / _bg_i, tol={"rel": 1e-9},
       name="expansion_ratio = Bg(2000)/Bg(4500)")
expect_true(expansion_ratio > 1.0,
            name="expansion_ratio > 1",
            hint="Lower pressure means each SCF occupies more reservoir space.")
