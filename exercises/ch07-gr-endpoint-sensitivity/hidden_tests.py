import numpy as np
import pandas as pd

# Recompute vshale_linear independently on a fresh array (no hardcoded answer).
_rng = np.random.default_rng(101)
_gr = _rng.uniform(10.0, 160.0, 200)
_clean, _shale = 35.0, 108.0
_ref = np.clip((_gr - _clean) / (_shale - _clean), 0.0, 1.0)
expect_true(np.allclose(vshale_linear(_gr, _clean, _shale), _ref, atol=1e-9),
            name="vshale_linear recomputed on fresh random GR")
# Output must be bounded regardless of input.
_out = vshale_linear(_gr, _clean, _shale)
expect_true(float(np.min(_out)) >= 0.0 and float(np.max(_out)) <= 1.0,
            name="Vsh stays within [0, 1]")

# gr_endpoints must return the actual quantiles (definitional recompute).
_gc, _gs = gr_endpoints(logs["GR"])
expect(_gc, float(logs["GR"].quantile(0.05)), tol={"abs": 1e-6},
       name="gr_clean == 0.05 quantile of GR")
expect(_gs, float(logs["GR"].quantile(0.95)), tol={"abs": 1e-6},
       name="gr_shale == 0.95 quantile of GR")
expect_true(_gc < _gs, name="clean endpoint below shale endpoint")
# Custom lo/hi must be honoured.
_gc10, _gs90 = gr_endpoints(logs["GR"], lo=0.10, hi=0.90)
expect(_gc10, float(logs["GR"].quantile(0.10)), tol={"abs": 1e-6},
       name="gr_endpoints honours lo=0.10")
expect(_gs90, float(logs["GR"].quantile(0.90)), tol={"abs": 1e-6},
       name="gr_endpoints honours hi=0.90")

# net_sand_ft recomputed independently from the user's own Vsh.
_vsh_ref = np.clip((logs["GR"] - _gc) / (_gs - _gc), 0.0, 1.0)
_expected_ft = int((_vsh_ref < 0.40).sum()) * STEP_FT
expect(net_sand_ft(logs, _gc, _gs), _expected_ft, tol={"abs": 1e-9},
       name="net_sand_ft = count(Vsh < cutoff) * STEP_FT (percentile)")

# Anchor: net sand is physically bounded - some sand, but less than gross.
_gross_ft = len(logs) * STEP_FT
_net_pct = net_sand_ft(logs, _gc, _gs)
expect_true(0.0 < _net_pct < _gross_ft,
            name="0 < net sand < gross interval",
            hint="The shale zones must fail the cutoff, so net < gross")

# Endpoint sensitivity, recomputed: the tighter 30/65 pair yields its own
# footage, and it must be strictly less than the percentile result.
_vsh_man = np.clip((logs["GR"] - 30.0) / (65.0 - 30.0), 0.0, 1.0)
_man_ft = int((_vsh_man < 0.40).sum()) * STEP_FT
expect(net_sand_ft(logs, 30.0, 65.0), _man_ft, tol={"abs": 1e-9},
       name="net_sand_ft for the 30/65 endpoints recomputed")
expect_true(_man_ft < _net_pct,
            name="tighter endpoints give less net sand (sensitivity holds)")
# The swing is material - not a rounding wobble.
expect_true((_net_pct - _man_ft) > 50.0,
            name="endpoint choice swings net sand by tens of feet")

# A stricter cutoff can only keep or shrink net sand, never grow it.
_strict = net_sand_ft(logs, _gc, _gs, vsh_cutoff=0.20)
expect_true(_strict <= _net_pct,
            name="tighter Vsh cutoff yields <= net sand")
