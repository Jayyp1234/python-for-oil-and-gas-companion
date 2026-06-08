import numpy as np

# ── (a) INDEPENDENT RECOMPUTE on a FRESH outage position + well ─────────
# Inject the outage somewhere the visible test never used, on a different well,
# and recompute both reductions from scratch. A hardcoded pair cannot match.
_g = FIELD[FIELD.well == "OD-004"].sort_values("day")
_day = _g.day.values
_rate = _g.oil_bopd.values.copy()
_rate[123] = 0.0
_mm, _mx = reductions(_day, _rate, 80)

_buckets = np.array_split(np.arange(len(_day)), 80)
_exp_mean = float(min(_rate[b].mean() for b in _buckets))
_, _dr = downsample(_day, _rate, 80)
_exp_minmax = float(_dr.min())
expect(_mm, _exp_mean, tol={"abs": 1e-6},
       name="fresh outage: mean_resample_min matches an independent recompute")
expect(_mx, _exp_minmax, tol={"abs": 1e-6},
       name="fresh outage: minmax_min matches an independent recompute")
expect(_mx, 0.0, tol={"abs": 1e-9},
       name="fresh outage: min/max still keeps the zero")
expect_true(_mm > _mx,
            name="fresh outage: mean-resampling still hides what min/max keeps")

# ── (b) With NO outage, min/max min is POSITIVE (defeats a constant 0) ──
_clean = FIELD[FIELD.well == "OD-006"].sort_values("day")
_cd, _crate = _clean.day.values, _clean.oil_bopd.values.copy()
_crate[_crate == 0] = _crate[_crate > 0].min()        # remove any real outages
_cm, _cx = reductions(_cd, _crate, 100)
expect_true(_cx > 0,
            name="no outage: min/max minimum is positive -- the function reads real data, not a constant",
            hint="With no zeros in the series, the kept minimum cannot be 0.")
expect(_cx, float(downsample(_cd, _crate, 100)[1].min()), tol={"abs": 1e-6},
       name="no outage: minmax_min equals an independent downsample recompute")
