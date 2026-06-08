import math
import numpy as np


# ── Fresh inputs: a ratio / rate / temperature / Z the visible tests never used ─
# A hardcoded set of the R=20, Z=0.95 anchors cannot pass these.
_fresh = staged_hp(15.0, 2, 30.0, 100.0, 0.92)
_fresh3 = staged_hp(15.0, 3, 30.0, 100.0, 0.92)
expect_true(set(_fresh.keys()) == {"hp_per_mmscfd", "total_hp", "r_per_stage", "T_discharge_F"},
            name="staged_hp returns exactly the four required keys")


# ── Independent recompute (does NOT call staged_hp) ─────────────────────
# Re-implement the GPSA adiabatic gas-HP formula from scratch with the
# chapter's 0.0857 constant and k=1.28, then compare to the student output.
def _ref(r, n_stages, q, Tf, Z, k=1.28, eta=0.82):
    rps = r ** (1.0 / n_stages)
    expo = (k - 1.0) / k
    Ts = Tf + 459.67
    hp_per = (0.0857 / eta) * (k / (k - 1.0)) * Ts * Z * (rps ** expo - 1.0) * n_stages
    Td = Ts * rps ** expo - 459.67
    return hp_per, hp_per * q, rps, Td

_rhp, _rtot, _rrps, _rtd = _ref(15.0, 2, 30.0, 100.0, 0.92)
expect(_fresh["hp_per_mmscfd"], _rhp, tol={"rel": 1e-4},
       name="hp_per_mmscfd matches an independent from-scratch GPSA recompute (fresh inputs)")
expect(_fresh["T_discharge_F"], _rtd, tol={"rel": 1e-4},
       name="T_discharge_F matches an independent from-scratch recompute (fresh inputs)")
expect(_fresh["r_per_stage"], _rrps, tol={"rel": 1e-4},
       name="r_per_stage matches r**(1/n_stages) (fresh inputs)")

_rhp3, _rtot3, _rrps3, _rtd3 = _ref(15.0, 3, 30.0, 100.0, 0.92)
expect(_fresh3["hp_per_mmscfd"], _rhp3, tol={"rel": 1e-4},
       name="3-stage hp_per_mmscfd matches independent recompute (fresh inputs)")
expect(_fresh3["T_discharge_F"], _rtd3, tol={"rel": 1e-4},
       name="3-stage T_discharge_F matches independent recompute (fresh inputs)")


# ── total_hp is exactly hp_per_mmscfd * q ────────────────────────────────
expect(_fresh["total_hp"], _fresh["hp_per_mmscfd"] * 30.0, tol={"rel": 1e-9},
       name="total_hp == hp_per_mmscfd * q exactly")


# ── Physical relationships across the 1->4 stage sweep at R=20 ───────────
_sweep = [staged_hp(R, n, Q, T_SUCTION_F, Z_AVG)["hp_per_mmscfd"] for n in [1, 2, 3, 4]]

# 1) HP strictly DECREASES as stages increase (staging lowers compression work).
expect_true(_sweep[0] > _sweep[1] > _sweep[2] > _sweep[3],
            name="HP/MMscf/d strictly decreases as n_stages goes 1 -> 2 -> 3 -> 4",
            hint="More stages means a smaller ratio per stage and less adiabatic work.")

# 2) DIMINISHING returns: the 1->2 drop dwarfs the 3->4 drop.
_drop12 = _sweep[0] - _sweep[1]
_drop34 = _sweep[2] - _sweep[3]
expect_true(_drop12 > 3.0 * _drop34,
            name="diminishing returns: HP drop 1->2 is more than 3x the drop 3->4",
            hint="Each added stage shaves off less than the one before -- the curve flattens.")

# 3) Per-stage discharge temperature DECREASES with more stages.
_td = [staged_hp(R, n, Q, T_SUCTION_F, Z_AVG)["T_discharge_F"] for n in [1, 2, 3]]
expect_true(_td[0] > _td[1] > _td[2],
            name="per-stage discharge temperature falls as stages increase (1 > 2 > 3)",
            hint="Splitting the ratio means each stage sees a smaller pressure jump and heats less.")

# 4) Limiting behaviour: 4 stages costs less than 1 stage, but both stay positive.
expect_true(0.0 < _sweep[3] < _sweep[0],
            name="HP at 4 stages is below 1 stage yet still positive (approaching isothermal floor)")

# 5) The reported r_per_stage really is r**(1/n) for a fresh n.
_chk = staged_hp(20.0, 4, 50.0, 80.0, 0.95)
expect(_chk["r_per_stage"], 20.0 ** (1.0 / 4.0), tol={"rel": 1e-9},
       name="r_per_stage equals r**(1/n_stages)")
