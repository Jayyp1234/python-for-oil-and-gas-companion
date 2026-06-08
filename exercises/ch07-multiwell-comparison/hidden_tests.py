import numpy as np
import pandas as pd

table = compare_wells(WELLS)

# --- Gross interval is the full logged thickness for every well. ---
expect_true((table["gross_ft"] == 850.0).all(),
            name="gross_ft = len(logs) * STEP_FT = 850 ft for each well")

# --- Independent definitional recompute on a FRESH well (new seed + pay). ---
# A hardcoded table cannot satisfy this - evaluate_well must really run.
fresh = make_log(99, 7280.0, 7520.0)  # 240 ft pay sand, unused seed


def _ref_eval(logs):
    gr, rt, rhob, nphi = logs["GR"], logs["RT"], logs["RHOB"], logs["NPHI"]
    igr = (gr - gr.quantile(0.05)) / (gr.quantile(0.95) - gr.quantile(0.05))
    vsh = igr.clip(0, 1)
    phid = ((2.65 - rhob) / (2.65 - 1.0)).clip(0, 0.45)
    phie = (((phid + nphi) / 2) * (1 - vsh)).clip(0, 0.40)
    sw = pd.Series(np.ones(len(logs)), index=logs.index)
    m = phie > 0.01
    sw[m] = (((0.81 * 0.04) / (phie[m] ** 2.0 * rt[m])) ** (1 / 2.0)).clip(0, 1)
    pay = (vsh < 0.40) & (phie > 0.08) & (sw < 0.60)
    npft = float(int(pay.sum()) * 0.5)
    gross = float(len(logs) * 0.5)
    return {
        "gross_ft": gross,
        "net_pay_ft": npft,
        "n2g": npft / gross,
        "phie_pay": float(phie[pay].mean()) if pay.any() else 0.0,
        "sw_pay": float(sw[pay].mean()) if pay.any() else 0.0,
    }


_ref = _ref_eval(fresh)
_got = evaluate_well(fresh)
expect(float(_got["net_pay_ft"]), _ref["net_pay_ft"], tol={"abs": 1e-9},
       name="evaluate_well net_pay_ft matches the pipeline (fresh well)")
expect(float(_got["n2g"]), _ref["n2g"], tol={"abs": 1e-9},
       name="evaluate_well n2g matches the pipeline (fresh well)")
expect(float(_got["phie_pay"]), _ref["phie_pay"], tol={"abs": 1e-6},
       name="evaluate_well phie_pay matches the pipeline (fresh well)")
expect(float(_got["sw_pay"]), _ref["sw_pay"], tol={"abs": 1e-6},
       name="evaluate_well sw_pay matches the pipeline (fresh well)")

# --- n2g is consistent for every row, not just the top one. ---
for _, _r in table.iterrows():
    expect(float(_r["n2g"]), float(_r["net_pay_ft"]) / float(_r["gross_ft"]),
           tol={"abs": 1e-9}, name=f"n2g consistent for {_r['well']}")

# --- Physical anchor: the pay-sand interval is the ONLY net pay. ---
# A wet sand (low Rt) over the SAME geometry yields zero net pay (Sw cutoff).
_wet = make_log(99, 7280.0, 7520.0).copy()
_wet["RT"] = 1.0  # brine-sand resistivity -> Sw fails the cutoff everywhere
expect(float(evaluate_well(_wet)["net_pay_ft"]), 0.0, tol={"abs": 1e-9},
       name="no net pay when the sand is wet (Rt has no oil contrast)")

# --- Ranking is genuinely driven by pay-sand thickness, not by luck. ---
_thin = evaluate_well(make_log(5, 7400.0, 7460.0))   # 60 ft pay sand
_thick = evaluate_well(make_log(5, 7300.0, 7600.0))  # 300 ft pay sand
expect_true(_thick["net_pay_ft"] > _thin["net_pay_ft"],
            name="thicker pay sand yields more net pay (same seed)")

# --- Pay-zone porosity/saturation are physically sane for an oil sand. ---
_top = table.iloc[0]
expect_true(0.08 < float(_top["phie_pay"]) < 0.40,
            name="top well pay porosity in a believable sand range")
expect_true(0.0 <= float(_top["sw_pay"]) < 0.60,
            name="top well pay Sw below the 0.60 cutoff (it is pay, after all)")
