import numpy as np
import pandas as pd


# ── Verified Mechanical Specific Energy (Teale) - chapter 14 (do not edit) ─
def compute_mse(torque_ftlbs, rpm, wob_lbf, rop_fthr, bit_diameter_in):
    """
    Calculate Mechanical Specific Energy.

    Parameters
    ----------
    torque_ftlbs : array-like
        Torque (ft-lbs).
    rpm : array-like
        Rotary speed (rev/min).
    wob_lbf : array-like
        Weight on bit (lbf). Note: input in lbf, not klbf.
    rop_fthr : array-like
        Rate of penetration (ft/hr).
    bit_diameter_in : float
        Bit diameter (inches).

    Returns
    -------
    numpy.ndarray
        MSE values (psi).
    """
    torque = np.asarray(torque_ftlbs, dtype=float)
    r = np.asarray(rpm, dtype=float)
    w = np.asarray(wob_lbf, dtype=float)
    rop = np.asarray(rop_fthr, dtype=float)
    db = bit_diameter_in

    # Avoid division by zero
    rop_safe = np.where(rop > 0, rop, 1e-6)

    rotary_term = 480 * torque * r / (db**2 * rop_safe)
    wob_term = 4 * w / (np.pi * db**2)

    return rotary_term + wob_term


# ── Constants and confined-compressive-strength model (do not edit) ───────
BIT_DIAMETER = 8.5  # inches


def ccs_estimate(depth):
    """Estimated confined compressive strength (psi), rising with depth."""
    return 5000 + 1.5 * np.asarray(depth, dtype=float)


# ── Fixed, self-contained OML-58 drilling log (do not edit) ───────────────
np.random.seed(142)
_n = 300
well = pd.DataFrame({
    "Depth (ft)":      np.random.uniform(6000, 9000, _n),
    "Torque (ft-lbs)": np.random.uniform(2000, 12000, _n),
    "RPM":             np.random.uniform(90, 150, _n),
    "WOB (klbf)":      np.random.uniform(18, 40, _n),
    "ROP (ft/hr)":     np.random.uniform(15, 90, _n),
})


def mse_profile(torque, rpm, wob_klbf, rop, db=BIT_DIAMETER):
    """MSE (psi) from field logs, converting WOB from klbf to lbf first."""
    # TODO: convert wob_klbf -> lbf (multiply by 1000)
    # TODO: return compute_mse(torque, rpm, <wob in lbf>, rop, db)
    pass


def flag_inefficient(mse_arr, ccs_arr, factor=3.0):
    """Boolean mask: True where MSE exceeds factor x rock strength (CCS)."""
    # TODO: return np.asarray(mse_arr) > factor * np.asarray(ccs_arr)
    pass


# TODO: mse_arr = mse_profile(well["Torque (ft-lbs)"], well["RPM"],
#                             well["WOB (klbf)"], well["ROP (ft/hr)"])
# TODO: mse_mean = float(np.mean(mse_arr))
# TODO: ccs_arr = ccs_estimate(well["Depth (ft)"])
# TODO: inefficient_mask = flag_inefficient(mse_arr, ccs_arr)
# TODO: inefficient_pct = float(inefficient_mask.mean() * 100)
mse_arr = None
mse_mean = None
ccs_arr = None
inefficient_mask = None
inefficient_pct = None

print("mean MSE (psi):", mse_mean)
print("inefficient cells (%):", inefficient_pct)
