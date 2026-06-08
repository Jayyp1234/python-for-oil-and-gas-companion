import numpy as np
import pandas as pd

STEP_FT = 0.5

# Base petrophysical parameters / cutoffs (shared by every well).
RHO_MATRIX = 2.65
RHO_FLUID = 1.0
A, M, N, RW = 0.81, 2.0, 2.0, 0.04
VSH_CUT, PHIE_CUT, SW_CUT = 0.40, 0.08, 0.60


def make_log(seed, pay_top, pay_base):
    """Synthetic triple-combo log for one OML 58 well.

    Zones: 7000-7200 shale cap, 7200..pay_top wet sand,
    pay_top..pay_base OIL PAY sand, pay_base..(pay_base+100) shale,
    (pay_base+100)..7850 wet sand. STEP_FT = 0.5.
    """
    rng = np.random.RandomState(seed)
    depth = np.arange(7000.0, 7850.0, 0.5)
    cond = [
        depth < 7200,
        depth < pay_top,
        depth < pay_base,
        depth < pay_base + 100,
        depth >= pay_base + 100,
    ]
    gr = np.select(cond, [105.0, 40.0, 32.0, 110.0, 45.0])
    rt = np.select(cond, [4.0, 2.2, 35.0, 4.0, 2.5])
    rhob = np.select(cond, [2.54, 2.31, 2.26, 2.55, 2.33])
    nphi = np.select(cond, [0.33, 0.21, 0.17, 0.34, 0.22])
    return pd.DataFrame({
        "DEPTH": depth,
        "GR": gr + rng.normal(0, 4.0, len(depth)),
        "RT": rt * np.exp(rng.normal(0, 0.10, len(depth))),
        "RHOB": rhob + rng.normal(0, 0.02, len(depth)),
        "NPHI": np.clip(nphi + rng.normal(0, 0.015, len(depth)), 0.0, 1.0),
    })


# (well, seed, pay_top_ft, pay_base_ft) -> OD-007 has the thickest pay sand.
WELL_SPECS = [
    ("OD-001", 11, 7300.0, 7500.0),  # 200 ft pay sand
    ("OD-003", 22, 7350.0, 7470.0),  # 120 ft pay sand
    ("OD-007", 33, 7250.0, 7550.0),  # 300 ft pay sand
]
WELLS = {name: make_log(seed, top, base) for name, seed, top, base in WELL_SPECS}


def evaluate_well(logs):
    """Run the full single-well pipeline; return the metrics dict."""
    # TODO: Vshale (linear, GR P5/P95), density porosity, PHIA, PHIE,
    # TODO: Archie Sw (only where PHIE > 0.01, else 1), then apply the
    # TODO: three net-pay cutoffs and summarise.
    pass


def compare_wells(wells):
    """Return one row per well, sorted by net_pay_ft descending."""
    # TODO: call evaluate_well on each well, build a DataFrame, sort.
    pass


table = compare_wells(WELLS)
print(table)
print("Recommend first:", table["well"].iloc[0])
