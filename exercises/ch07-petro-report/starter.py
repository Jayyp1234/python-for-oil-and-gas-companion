import numpy as np
import pandas as pd

np.random.seed(7)
depth = np.arange(7000.0, 7850.0, 0.5)
_cond = [depth < 7200, depth < 7400, depth < 7600, depth < 7700, depth >= 7700]
_gr   = np.select(_cond, [105.0, 40.0, 32.0, 110.0, 45.0])
_rt   = np.select(_cond, [4.0,   2.2,  35.0, 4.0,   2.5])
_rhob = np.select(_cond, [2.54,  2.31, 2.26, 2.55,  2.33])
_nphi = np.select(_cond, [0.33,  0.21, 0.17, 0.34,  0.22])
logs = pd.DataFrame({
    "DEPTH": depth,
    "GR":   _gr   + np.random.normal(0, 4.0,  len(depth)),
    "RT":   _rt   * np.exp(np.random.normal(0, 0.10, len(depth))),
    "RHOB": _rhob + np.random.normal(0, 0.02, len(depth)),
    "NPHI": np.clip(_nphi + np.random.normal(0, 0.015, len(depth)), 0.0, 1.0),
})
STEP_FT = 0.5

# Petrophysical constants (chapter base case).
RHO_MATRIX, RHO_FLUID = 2.65, 1.0
A, M, N, RW = 0.81, 2.0, 2.0, 0.04
VSH_CUT, PHIE_CUT, SW_CUT = 0.40, 0.08, 0.60


def petrophysical_report(logs):
    """Return the one-well summary dict (see prompt for the required keys)."""
    # TODO: linear Vshale from GR (endpoints = 5th / 95th percentile of GR)
    # TODO: density porosity -> PHIA -> effective PHIE (clip 0..0.40)
    # TODO: Archie SW only where PHIE > 0.01 (else 1.0), clip 0..1
    # TODO: net-pay mask = VSHALE < VSH_CUT & PHIE > PHIE_CUT & SW < SW_CUT
    # TODO: net_pay_ft, gross_ft, n2g, pay_phie/pay_sw/pay_hpt, quality flag
    return {}


report = petrophysical_report(logs)
print(report)
print(f"net pay = {report.get('net_pay_ft')} ft  quality = {report.get('quality')}")
