import numpy as np


# ── Independent definitional recompute (do NOT call the user's helpers) ──
def _sg_ref(API):
    return 141.5 / (API + 131.5)


def _pb_ref(Rs, gamma_g, T_F, API):
    exponent = 0.00091 * T_F - 0.0125 * API
    return 18.2 * ((Rs / gamma_g) ** 0.83 * 10 ** exponent - 1.4)


def _bo_ref(Rs, gamma_g, gamma_o, T_F):
    F = Rs * np.sqrt(gamma_g / gamma_o) + 1.25 * T_F
    return 0.972 + 1.47e-4 * F ** 1.175


def _mu_ref(T_F, API, Rs):
    Y = 10 ** (3.0324 - 0.02023 * API)
    mu_od = 10 ** (Y * T_F ** (-1.163)) - 1
    A = 10.715 * (Rs + 100) ** (-0.515)
    B = 5.44 * (Rs + 150) ** (-0.338)
    return A * mu_od ** B


# The reported discovery values must match an independent recompute, so a
# hardcoded `report` dict cannot pass.
_go = _sg_ref(29.0)
_pb = _pb_ref(480.0, 0.82, 195.0, 29.0)
expect(report["gamma_o"], _go, tol={"abs": 1e-9},
       name="gamma_o matches independent recompute")
expect(report["pb_psia"], _pb, tol={"abs": 1e-6},
       name="pb_psia matches independent recompute")
expect(report["bo_at_pb"], _bo_ref(480.0, 0.82, _go, 195.0), tol={"abs": 1e-6},
       name="bo_at_pb matches independent recompute")
expect(report["mu_at_pb"], _mu_ref(195.0, 29.0, 480.0), tol={"abs": 1e-6},
       name="mu_at_pb matches independent recompute")
expect(report["undersaturation_psi"], 4800.0 - _pb, tol={"abs": 1e-6},
       name="undersaturation_psi = Pi - Pb")


# ── characterize must work on FRESH inputs, not just the discovery data ──
# A lighter, gassier crude with more dissolved gas at the same temperature.
_fresh = characterize(API=38.0, gamma_g=0.90, T_F=210.0, Pi=6000.0, Rs=900.0)
expect(_fresh["gamma_o"], _sg_ref(38.0), tol={"abs": 1e-9},
       name="characterize gamma_o correct on fresh input")
expect(_fresh["pb_psia"], _pb_ref(900.0, 0.90, 210.0, 38.0), tol={"abs": 1e-6},
       name="characterize pb_psia correct on fresh input")
expect(_fresh["mu_at_pb"], _mu_ref(210.0, 38.0, 900.0), tol={"abs": 1e-6},
       name="characterize mu_at_pb correct on fresh input")


# ── State logic flips correctly at the bubble point ──────────────────────
# Drop initial pressure BELOW this fluid's own Pb -> saturated.
_low_pi = characterize(API=29.0, gamma_g=0.82, T_F=195.0,
                       Pi=_pb - 500.0, Rs=480.0)
expect(_low_pi["state"], "saturated",
       name="Pi below Pb reads as saturated")
expect_true(_low_pi["undersaturation_psi"] < 0.0,
            name="saturated reservoir has negative cushion")


# ── Physically-meaningful relationships, anchored ────────────────────────
# Standing Pb RISES with solution GOR (more gas in solution).
_more_gas = characterize(29.0, 0.82, 195.0, 4800.0, 700.0)
expect_true(_more_gas["pb_psia"] > report["pb_psia"],
            name="higher Rs raises bubble point")

# Standing Pb RISES with temperature.
_hotter = characterize(29.0, 0.82, 230.0, 4800.0, 480.0)
expect_true(_hotter["pb_psia"] > report["pb_psia"],
            name="higher temperature raises bubble point")

# Standing Pb FALLS with API (lighter oil holds gas more easily).
_lighter = characterize(36.0, 0.82, 195.0, 4800.0, 480.0)
expect_true(_lighter["pb_psia"] < report["pb_psia"],
            name="higher API lowers bubble point")

# Higher API -> lower viscosity (lighter oil flows more easily).
expect_true(_lighter["mu_at_pb"] < report["mu_at_pb"],
            name="higher API yields lower live-oil viscosity")

# Dissolved gas CUTS viscosity: live-oil mu < dead-oil mu at the same T.
_mu_dead = beggs_robinson_dead_oil(195.0, 29.0)
expect_true(report["mu_at_pb"] < _mu_dead,
            name="dissolved gas lowers viscosity (live < dead)")
