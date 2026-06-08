import lasio
import io
import numpy as np
import pandas as pd

result = evaluate_las(LAS_TEXT)

# ---- Independent definitional recompute on the SAME LAS -------------------
# A hardcoded dict can't survive this: we rebuild the pipeline from scratch.
_las = lasio.read(io.StringIO(LAS_TEXT))
_df = _las.df()

# The dead NPHI sample at 8015 ft must have become NaN, not been hard-replaced
# with -999.25 or some filled number.
expect(int(_df["NPHI"].isna().sum()), 1, name="exactly one NPHI null -> NaN")
expect_true(np.isnan(_df.loc[8015.0, "NPHI"]), name="8015 ft NPHI is NaN")
expect_true((_df.to_numpy() == -999.25).sum() == 0,
            name="no raw -999.25 left in the frame")

_gc = _df["GR"].quantile(0.05)
_gs = _df["GR"].quantile(0.95)
_igr = (_df["GR"] - _gc) / (_gs - _gc)
_vsh = _igr.clip(0.0, 1.0)
_phid = ((2.65 - _df["RHOB"]) / (2.65 - 1.0)).clip(0.0, 0.45)
_phie = ((_phid + _df["NPHI"]) / 2.0 * (1.0 - _vsh)).clip(0.0, 0.40)
_sw = (((0.81 * 0.04) / (_phie ** 2.0 * _df["RT"])) ** (1.0 / 2.0)).clip(0.0, 1.0)
_sw[_phie <= 0.01] = 1.0
_pay = (_vsh < 0.40) & (_phie > 0.08) & (_sw < 0.60)

expect(result["net_pay_ft"], int(_pay.sum()) * 5.0, tol={"abs": 1e-6},
       name="net_pay_ft matches independent recompute")
expect(result["phie_pay"], float(_phie[_pay].mean()), tol={"abs": 1e-6},
       name="phie_pay = mean PHIE over pay")
expect(result["sw_pay"], float(_sw[_pay].mean()), tol={"abs": 1e-6},
       name="sw_pay = mean SW over pay")

# The NaN row sits in the upper shale and must NOT be counted as pay.
expect_true(not bool(_pay.loc[8015.0]), name="NaN sample excluded from pay")

# Physical anchor: pay PHIE is a healthy reservoir porosity, pay is wet-free.
expect_true(result["phie_pay"] > 0.10, name="pay PHIE is reservoir-quality")
expect_true(result["net_pay_ft"] > 0.0, name="net pay is positive")

# ---- Fresh LAS: drill the oil sand deeper, fewer pay feet ------------------
# Trim 4 oil-pay rows (8135..8150) so the answer MUST change. A hardcoded
# 60-ft / fixed-mean answer fails here.
_keep = [ln for ln in LAS_TEXT.splitlines()
         if not any(ln.strip().startswith(d) for d in ("8135.", "8140.", "8145.", "8150."))]
_fresh_text = "\n".join(_keep) + "\n"
_fresh = evaluate_las(_fresh_text)
expect(_fresh["well"], "OD-007", name="fresh LAS still OD-007")
expect(_fresh["net_pay_ft"], 40.0, tol={"abs": 1e-6},
       name="fresh LAS net pay = 40 ft (8 oil samples)")
expect_true(_fresh["sw_pay"] < 0.60, name="fresh pay still Sw < 0.60")
