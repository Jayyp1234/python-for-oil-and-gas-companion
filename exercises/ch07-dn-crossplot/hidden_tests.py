import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.collections import PathCollection

# Build a FRESH, independent log so a hardcoded crossplot can't pass.
np.random.seed(101)
_d = np.arange(8000.0, 8200.0, 0.5)
_c = [_d < 8050, _d < 8120, _d >= 8120]            # shale / oil sand / wet sand
_fresh = pd.DataFrame({
    "DEPTH": _d,
    "GR":   np.select(_c, [108.0, 30.0, 46.0]) + np.random.normal(0, 3.0, len(_d)),
    "RT":   np.select(_c, [4.0,   40.0, 2.4]),
    "RHOB": np.select(_c, [2.56,  2.27, 2.34]) + np.random.normal(0, 0.015, len(_d)),
    "NPHI": np.clip(np.select(_c, [0.34, 0.16, 0.23]) + np.random.normal(0, 0.012, len(_d)),
                    0.0, 1.0),
})

fig2 = make_crossplot(_fresh)

# --- PHID recomputed definitionally on the fresh frame ---
_phid_ref = np.clip((2.65 - _fresh["RHOB"].to_numpy()) / 1.65, 0.0, 0.45)
expect(_fresh["PHID"].to_numpy(), _phid_ref, tol={"abs": 1e-9},
       name="PHID correct on a fresh log")

# --- VSHALE recomputed definitionally (5th/95th percentile endpoints) ---
_gc = _fresh["GR"].quantile(0.05)
_gs = _fresh["GR"].quantile(0.95)
_vsh_ref = np.clip((_fresh["GR"].to_numpy() - _gc) / (_gs - _gc), 0.0, 1.0)
expect_true("VSHALE" in _fresh.columns, name="VSHALE column added")
expect(_fresh["VSHALE"].to_numpy(), _vsh_ref, tol={"abs": 1e-9},
       name="VSHALE = clip(linear IGR, 0, 1) with 5th/95th endpoints")
expect_true(float(_fresh["VSHALE"].min()) >= 0.0 and float(_fresh["VSHALE"].max()) <= 1.0,
            name="VSHALE clipped into [0, 1]")

# --- The scatter actually maps x=PHID, y=NPHI (not swapped) ---
_axes = [a for a in fig2.get_axes()
         if any(isinstance(c, PathCollection) for c in a.collections)]
ax = _axes[0]
sc = [c for c in ax.collections if isinstance(c, PathCollection)][0]
_xy = sc.get_offsets()
_x = np.asarray(_xy[:, 0])
_y = np.asarray(_xy[:, 1])
# Order-independent: the plotted x-set must equal PHID, y-set must equal NPHI.
expect(np.sort(_x), np.sort(_phid_ref), tol={"abs": 1e-9},
       name="scatter x-values are PHID")
expect(np.sort(_y), np.sort(np.sort(_fresh["NPHI"].to_numpy())), tol={"abs": 1e-9},
       name="scatter y-values are NPHI")

# --- 1:1 reference line: a diagonal where x == y at its endpoints ---
_diag = None
for ln in ax.lines:
    xd = np.asarray(ln.get_xdata(), dtype=float)
    yd = np.asarray(ln.get_ydata(), dtype=float)
    if len(xd) >= 2 and np.allclose(xd, yd, atol=1e-9) and (xd.max() - xd.min()) > 0.1:
        _diag = ln
        break
expect_true(_diag is not None, name="1:1 line present (y == x, spanning the porosity range)",
            hint="ax.plot([0, 0.45], [0, 0.45]).")

# --- Physical anchor: shale plots well above the 1:1 line; the gas-bearing
#     clean sand shows crossover (NPHI below PHID). ---
_sand = _fresh[(_fresh["DEPTH"] >= 8050) & (_fresh["DEPTH"] < 8120)]
_shale = _fresh[_fresh["DEPTH"] < 8050]
# Shale: high NPHI but density porosity suppressed -> NPHI well above PHID.
expect_true(float((_shale["NPHI"] - _shale["PHID"]).mean()) > 0.10,
            name="shale plots well above the 1:1 line (NPHI >> PHID)")
# Light-HC sand: density reads higher porosity than neutron -> crossover,
# so the sand cloud sits below the 1:1 line (NPHI < PHID on average).
expect_true(float((_sand["NPHI"] - _sand["PHID"]).mean()) < 0.0,
            name="gas-bearing sand shows density-neutron crossover (NPHI < PHID)")
