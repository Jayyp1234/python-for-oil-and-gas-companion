import numpy as np
import pandas as pd

report = petrophysical_report(logs)

# --- Definitional recompute on the canonical log (no hardcoding) -------------
gr_clean = float(logs["GR"].quantile(0.05))
gr_shale = float(logs["GR"].quantile(0.95))
expect(report["gr_endpoints"][0], gr_clean, tol={"abs": 1e-6},
       name="gr_clean recomputed from GR.quantile(0.05)")
expect(report["gr_endpoints"][1], gr_shale, tol={"abs": 1e-6},
       name="gr_shale recomputed from GR.quantile(0.95)")

_igr = ((logs["GR"] - gr_clean) / (gr_shale - gr_clean)).clip(0.0, 1.0)
_phid = ((2.65 - logs["RHOB"]) / (2.65 - 1.0)).clip(0.0, 0.45)
_phie = (((_phid + logs["NPHI"]) / 2.0) * (1.0 - _igr)).clip(0.0, 0.40)
_sw = np.where(_phie > 0.01,
               ((0.81 * 0.04) / (_phie ** 2.0 * logs["RT"])) ** 0.5, 1.0)
_sw = pd.Series(_sw, index=logs.index).clip(0.0, 1.0)
_pay = (_igr < 0.40) & (_phie > 0.08) & (_sw < 0.60)
_net = int(_pay.sum()) * 0.5
expect(report["net_pay_ft"], _net, tol={"abs": 1e-6},
       name="net_pay_ft = count(passing) * STEP_FT")
expect(report["pay_phie"], float(_phie[_pay].mean()), tol={"abs": 1e-6},
       name="pay_phie = mean PHIE over net-pay samples")
expect(report["pay_sw"], float(_sw[_pay].mean()), tol={"abs": 1e-6},
       name="pay_sw = mean SW over net-pay samples")

# n2g and hpt are internally consistent with the other reported fields.
_gross = (float(logs["DEPTH"].max()) - float(logs["DEPTH"].min())) + 0.5
expect(report["n2g"], report["net_pay_ft"] / _gross, tol={"abs": 1e-9},
       name="n2g = net_pay_ft / gross_ft")
expect(report["pay_hpt"],
       report["net_pay_ft"] * report["pay_phie"] * (1.0 - report["pay_sw"]),
       tol={"abs": 1e-6},
       name="pay_hpt = net_pay_ft * pay_phie * (1 - pay_sw)")

# n2g is a fraction in (0, 1); a healthy oil sand carries real HPT.
expect_true(0.0 < report["n2g"] < 1.0, name="n2g is a fraction in (0, 1)")
expect_true(report["pay_hpt"] > 10.0, name="oil pay HPT exceeds 10 ft")

# --- Fresh input: a wet, tight log must NOT come back 'good' ------------------
# All-shale-to-wet column: low resistivity everywhere -> high Sw, little pay.
_n = len(logs)
wet = pd.DataFrame({
    "DEPTH": np.arange(8000.0, 8000.0 + 0.5 * _n, 0.5)[:_n],
    "GR":    np.full(_n, 95.0),
    "RT":    np.full(_n, 2.0),
    "RHOB":  np.full(_n, 2.50),
    "NPHI":  np.full(_n, 0.20),
})
wet_report = petrophysical_report(wet)
expect_true(wet_report["quality"] != "good",
            name="wet/shaly log is not flagged 'good'",
            hint="A wet, shaly column has high Sw and/or high Vshale.")
expect(wet_report["depth_range"][0], 8000.0, tol={"abs": 1e-6},
       name="report reads depth range from the passed log")

# --- Fresh input: a textbook clean oil sand must come back 'good' ------------
clean = pd.DataFrame({
    "DEPTH": np.arange(9000.0, 9000.0 + 0.5 * _n, 0.5)[:_n],
    "GR":    np.concatenate([np.full(_n // 2, 110.0), np.full(_n - _n // 2, 25.0)]),
    "RT":    np.concatenate([np.full(_n // 2, 3.0),   np.full(_n - _n // 2, 50.0)]),
    "RHOB":  np.concatenate([np.full(_n // 2, 2.55),  np.full(_n - _n // 2, 2.20)]),
    "NPHI":  np.concatenate([np.full(_n // 2, 0.34),  np.full(_n - _n // 2, 0.18)]),
})
clean_report = petrophysical_report(clean)
expect(clean_report["quality"], "good",
       name="clean low-Sw oil sand flagged 'good'")
expect_true(clean_report["pay_phie"] > 0.15 and clean_report["pay_sw"] < 0.35,
            name="clean-sand pay properties trip the 'good' thresholds")
