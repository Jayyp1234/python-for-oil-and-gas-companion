import numpy as np
import matplotlib.pyplot as plt

_np = np.asarray(np_array, float)
_r = np.asarray(f_over_et, float)

# ── Independent recompute of ONE F/Et value (the 3800 psi survey) ────────
# Rebuild F and Et by hand so a hardcoded array cannot pass.
_Bo1, _Rs1, _Bg1, _P1, _Np1 = 1.31314, 600.0, 0.00090, 3800.0, 192666.0
_Rp1 = (192666.0 * 600.0) / _Np1                       # Gp = Np*Rsi -> Rp = 600
_F1 = _Np1 * (_Bo1 + (_Rp1 - _Rs1) * _Bg1)             # Wp = 0
_Eo1 = (_Bo1 - Boi) + (Rsi - _Rs1) * _Bg1
_Efw1 = Boi * (cw * Swi + cf) * (Pi - _P1) / (1.0 - Swi)
_ref1 = _F1 / (_Eo1 + _Efw1)
expect(float(_r[0]), _ref1, tol={"rel": 1e-9},
       name="first F/Et matches an independent hand recompute")

# Mean equals the least-squares-free average of the recomputed ratios.
expect(float(np.mean(_r)), 50_000_000.0, tol={"rel": 0.01},
       name="mean F/Et anchors on the 50e6 STB OOIP")

# ── Every step reads back the SAME OOIP (true flatness, not just endpoints)
for i, val in enumerate(_r):
    expect(float(val), float(np.mean(_r)), tol={"rel": 0.01},
           name=f"F/Et[{i}] sits within 1% of the OOIP mean")

# Above the bubble point the gas term cancels, so F reduces to Np*Bo.
# Check the ratio that implies: F = (F/Et)*Et must equal Np*Bo at survey 2.
_Et1 = _Eo1 + _Efw1
expect(float(_r[0]) * _Et1, _Np1 * _Bo1, tol={"rel": 1e-9},
       name="above Pb, F collapses to Np*Bo (gas term cancels)")

# ── Fresh inputs with a REAL aquifer -> the plot must RISE, not stay flat ─
# Same fluid/rock expansion, but now water encroaches (Wp grows) and adds to
# F without adding to Et. A correct campbell() will return a CLIMBING ratio.
_Wp_aq = np.array([0.0, 40000.0, 95000.0, 165000.0, 250000.0, 350000.0])
_np2, _r2 = campbell(
    P_psi, Np_stb, Gp_scf, _Wp_aq, Bo, Bg, Rs, Bw,
    Boi, Bgi, Rsi, Swi, cw, cf, Pi,
)
expect(len(_r2), 5, name="aquifer case: campbell still drops t=0 -> 5 points")
expect_true(_r2[-1] > _r2[0] * 1.02,
            name="with water influx the Campbell ratio RISES across Np",
            hint="Extra Wp adds to F but not to Et, so F/Et climbs - the "
                 "signature of an unmodelled aquifer.")
# And the no-influx baseline is genuinely flatter than the aquifer case.
expect_true((np.max(_r) - np.min(_r)) / np.mean(_r)
            < (np.max(_r2) - np.min(_r2)) / np.mean(_r2),
            name="depletion case is flatter than the water-influx case")

# ── Independent recompute of the aquifer first point (defeats hardcoding) ─
_F1_aq = _Np1 * (_Bo1 + (_Rp1 - _Rs1) * _Bg1) + 40000.0 * Bw
_ref1_aq = _F1_aq / _Et1
expect(float(_r2[0]), _ref1_aq, tol={"rel": 1e-9},
       name="aquifer first F/Et matches hand recompute including Wp*Bw")

# ── The figure: a data series PLUS a horizontal reference line ───────────
expect_true(len(plt.get_fignums()) >= 1, name="a figure was created")
_ax = plt.gcf().get_axes()[0]
expect_true(len(_ax.lines) >= 2,
            name="figure has at least 2 lines (data series + reference line)",
            hint="Plot F/Et vs Np, then add ax.axhline(mean) as the reference.")
# One of the lines must be a flat horizontal (the mean reference).
_flat = [ln for ln in _ax.lines
         if len(set(np.round(ln.get_ydata(), 6))) == 1]
expect_true(len(_flat) >= 1,
            name="a horizontal reference line is present (constant y)",
            hint="ax.axhline(np.mean(f_over_et), ...) draws the flat reference.")
expect_true(len(_ax.get_xlabel()) > 0 and len(_ax.get_ylabel()) > 0,
            name="axes are labelled")
