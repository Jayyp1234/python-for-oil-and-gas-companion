import numpy as np
import pandas as pd


# ── Independent definitional recompute of each sensitivity case ──────────
# Rebuild PHIE from scratch (do NOT call the user's build_phie) so a
# hardcoded sens dict cannot pass.
def _phie_ref(df):
    gr_clean = df["GR"].quantile(0.05)
    gr_shale = df["GR"].quantile(0.95)
    igr = (df["GR"] - gr_clean) / (gr_shale - gr_clean)
    vsh = igr.clip(0.0, 1.0)
    phid = ((2.65 - df["RHOB"]) / (2.65 - 1.0)).clip(0.0, 0.45)
    phia = (phid + df["NPHI"]) / 2.0
    return (phia * (1.0 - vsh)).clip(0.0, 0.40)


def _pay_mean_ref(df, a, m, n, Rw):
    phie = _phie_ref(df)
    mask = (df["DEPTH"] >= 7400.0) & (df["DEPTH"] < 7600.0)
    p = phie[mask].to_numpy()
    rt = df["RT"][mask].to_numpy()
    sw = ((a * Rw) / (p ** m * rt)) ** (1.0 / n)
    sw = np.where(p > 0.01, sw, 1.0)
    sw = np.clip(sw, 0.0, 1.0)
    return float(np.mean(sw))


_base_ref = _pay_mean_ref(logs, 0.81, 2.0, 2.0, 0.04)
_hm_ref = _pay_mean_ref(logs, 0.81, 2.3, 2.0, 0.04)
_hrw_ref = _pay_mean_ref(logs, 0.81, 2.0, 2.0, 0.08)

expect(sens["base"], _base_ref, tol={"abs": 1e-6},
       name="base-case mean Sw matches independent recompute")
expect(sens["high_m"], _hm_ref, tol={"abs": 1e-6},
       name="high-m mean Sw matches independent recompute")
expect(sens["high_rw"], _hrw_ref, tol={"abs": 1e-6},
       name="high-Rw mean Sw matches independent recompute")

# The author's function must agree with the recompute when called fresh.
expect(pay_zone_mean_sw(logs, 0.81, 2.0, 2.0, 0.04), _base_ref,
       tol={"abs": 1e-6}, name="pay_zone_mean_sw reproduces base case")


# ── archie_sw closed-form check on a clean fresh input ───────────────────
# phie=0.25, rt=20, a=1, m=2, n=2, Rw=0.05 ->
#   Sw = ((1*0.05)/(0.25**2 * 20))**0.5 = sqrt(0.05/1.25) = sqrt(0.04) = 0.2
_sw_known = archie_sw(np.array([0.25]), np.array([20.0]),
                      a=1.0, m=2.0, n=2.0, Rw=0.05)
expect(float(_sw_known[0]), 0.2, tol={"abs": 1e-6},
       name="archie_sw matches closed-form value")

# Vectorization: lower RT (more conductive) -> higher Sw, element-wise.
_sw_vec = archie_sw(np.array([0.20, 0.20]), np.array([40.0, 4.0]),
                    a=0.81, m=2.0, n=2.0, Rw=0.04)
expect_true(_sw_vec[1] > _sw_vec[0],
            name="lower RT yields higher Sw (vectorized)")

# Clipping caps Sw at 1.0 even when the formula overshoots (very low RT).
_sw_cap = archie_sw(np.array([0.10]), np.array([0.05]),
                    a=0.81, m=2.0, n=2.0, Rw=0.10)
expect(float(_sw_cap[0]), 1.0, tol={"abs": 1e-9},
       name="Sw clipped to 1.0 when formula overshoots")


# ── Physical relationships, anchored ─────────────────────────────────────
# Both perturbations raise Sw; Rw moves it MORE than m for this dataset.
expect_true(sens["high_m"] > sens["base"] and sens["high_rw"] > sens["base"],
            name="both m and Rw increases raise pay-zone Sw")

_d_m = abs(_hm_ref - _base_ref)
_d_rw = abs(_hrw_ref - _base_ref)
_expected_winner = "high_rw" if _d_rw > _d_m else "high_m"
expect(moves_sw_most, _expected_winner,
       name="moves_sw_most identifies the larger shift",
       hint="Compare |high_m - base| vs |high_rw - base|.")

# On the canonical log that winner is the Rw case.
expect(moves_sw_most, "high_rw",
       name="raising Rw shifts Sw most on this log")
