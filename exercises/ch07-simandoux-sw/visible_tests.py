import numpy as np

# --- Both functions exist and are vectorized --------------------------------
expect_true(callable(archie_sw) and callable(simandoux_sw),
            name="archie_sw and simandoux_sw are functions")

# --- Archie sanity: clean water sand, hand value ----------------------------
# phie=0.25, rt=2.0, a=0.81, m=2.0, Rw=0.04 -> sqrt(0.81*0.04/(0.0625*2.0)).
_phie = np.array([0.25])
_rt = np.array([2.0])
_sw_a = archie_sw(_phie, _rt, 0.81, 2.0, 0.04)
expect(float(_sw_a[0]), np.sqrt((0.81 * 0.04) / (0.25 ** 2 * 2.0)),
       tol={"abs": 1e-9}, name="Archie Sw matches sqrt((a*Rw)/(phie^m*rt))")

# --- Simandoux quadratic root on a small shaly input ------------------------
# Recompute the physical root independently here in the test.
_p = np.array([0.20, 0.25])
_r = np.array([15.0, 30.0])
_v = np.array([0.30, 0.15])
_sw_s = simandoux_sw(_p, _r, _v, 0.81, 2.0, 0.04, 2.0)
_Acoef = _p ** 2.0 / (0.81 * 0.04)
_Bcoef = _v / 2.0
_root = (-_Bcoef + np.sqrt(_Bcoef ** 2 + 4.0 * _Acoef / _r)) / (2.0 * _Acoef)
expect_true(np.allclose(_sw_s, np.clip(_root, 0.0, 1.0), atol=1e-9),
            name="Simandoux Sw matches the quadratic root recompute")

# --- KEY relationship: in shaly sand (Vsh>0) Simandoux <= Archie ------------
# Same phie/rt; the shale conductivity term only ever lowers Sw.
_sw_a2 = archie_sw(_p, _r, 0.81, 2.0, 0.04)
expect_true(bool(np.all(_sw_s <= _sw_a2 + 1e-12)),
            name="shaly sand: Simandoux Sw <= Archie Sw (shale term lowers Sw)")

# --- Pay-zone summary on the canonical OIL PAY sand -------------------------
res = pay_zone(logs, GR_CLEAN, GR_SHALE, A, M, RW, RSH)
expect_true(res["vsh_mean"] > 0.0, name="OIL PAY sand carries some shale (Vsh>0)")
expect_true(res["sw_uplift"] > 0.0,
            name="Archie reads higher Sw than Simandoux (positive uplift)")
expect(res["sw_uplift"], res["sw_archie_mean"] - res["sw_simandoux_mean"],
       tol={"abs": 1e-9}, name="sw_uplift = archie_mean - simandoux_mean")
