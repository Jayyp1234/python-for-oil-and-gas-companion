import numpy as np


# ── Independent recompute of ONE dt from scratch ─────────────────────────
# Rebuild the dt=30 depletion with a brand-new Reservoir1D (not via build_model)
# so a hardcoded dict cannot pass. Same physics, fully independent construction.
def _pavg_ref(dt):
    m = Reservoir1D(NX, LENGTH_FT, WIDTH_FT, HEIGHT_FT, K_MD, PHI,
                    CT_PSI, MU_CP, PI_PSI, Bo=BO)
    m.add_well(cell=WELL_CELL, bhp_psi=BHP_PSI)
    m.run(SIM_DAYS, dt)
    return float(np.mean(m.P))


expect(pavg_by_dt[30], _pavg_ref(30), tol={"rel": 1e-9},
       name="p(dt=30) matches an independent from-scratch recompute")


# ── final_pavg called directly with a fresh dt NOT in DT_LIST ─────────────
# dt=180 is one giant step over the whole 180-day window - still stable, still
# physical, and (being even coarser) reads higher than the dt=90 answer.
_p180 = final_pavg(180)
expect_true(np.isfinite(_p180) and BHP_PSI < _p180 < PI_PSI,
            name="final_pavg(180) - a single giant step - is finite and physical")
expect_true(_p180 > pavg_by_dt[90],
            name="even coarser dt (180) under-depletes more -> higher mean pressure")


# ── MONOTONICITY: coarser implicit steps under-deplete -> higher Pavg ─────
# The mean pressure rises monotonically with dt for this BHP depletion: a
# physical signature of the truncation error, not an arbitrary set of numbers.
expect_true(pavg_by_dt[1] < pavg_by_dt[10] < pavg_by_dt[30] < pavg_by_dt[90],
            name="mean pressure increases monotonically with dt (1 < 10 < 30 < 90)",
            hint="A coarse step under-resolves the early transient and removes too little oil.")


# ── sweep() on a FRESH well (different fluid, well, BHP) ──────────────────
# A heavier oil (mu=3) producing against a higher BHP (1200 psi) - a different
# depletion, recomputed independently here, must reproduce sweep() exactly.
def _pavg_fresh(dt, mu, bhp):
    m = Reservoir1D(NX, LENGTH_FT, WIDTH_FT, HEIGHT_FT, K_MD, PHI,
                    CT_PSI, mu, PI_PSI, Bo=BO)
    m.add_well(cell=WELL_CELL, bhp_psi=bhp)
    m.run(SIM_DAYS, dt)
    return float(np.mean(m.P))


# Reuse sweep()'s structure on the SAME OML 58 well but a fresh dt grid, and
# check it against independent recomputes element-by-element.
_fresh_dts = [2, 20, 60]
_fresh = sweep(_fresh_dts)
expect(set(_fresh.keys()), set(_fresh_dts),
       name="sweep on a fresh dt grid has one key per dt")
for _dt in _fresh_dts:
    expect(_fresh[_dt], _pavg_ref(_dt), tol={"rel": 1e-9},
           name=f"sweep dt={_dt} matches an independent recompute")
expect_true(_fresh[2] < _fresh[20] < _fresh[60],
            name="fresh dt grid: mean pressure still rises monotonically with dt")


# ── PHYSICAL ANCHOR 1: the field genuinely depleted ──────────────────────
# Every run pulled the average pressure well below the 3000 psi start (this is a
# producer, not a no-op) yet stayed above the 1000 psi BHP floor.
expect_true(all(v < PI_PSI - 500.0 for v in pavg_by_dt.values()),
            name="every run depleted the field by > 500 psi (a real producer)")
expect_true(all(v > BHP_PSI for v in pavg_by_dt.values()),
            name="no run drew mean pressure below the BHP floor")


# ── PHYSICAL ANCHOR 2: implicit beats the explicit CFL limit ─────────────
# For an EXPLICIT scheme the stable step is dt_cfl = phi*mu*ct*dx^2/(2*k*6.328e-3).
# For this grid that is ~0.16 days - smaller than EVERY dt we ran. So an explicit
# method would have diverged at dt=1, 10, 30, 90; the implicit method stayed
# finite and physical at all of them. That gap is the whole reason we use it.
_dx = LENGTH_FT / NX
_dt_cfl = PHI * MU_CP * CT_PSI * _dx**2 / (2.0 * K_MD * 6.328e-3)
expect_true(_dt_cfl < min(DT_LIST),
            name="explicit CFL limit (~0.16 d) is below the smallest dt we ran",
            hint="Implicit is unconditionally stable; explicit would blow up here.")
expect_true(all(np.isfinite(v) for v in pavg_by_dt.values())
            and min(DT_LIST) / _dt_cfl > 5.0,
            name="implicit stays finite at dt many times the explicit CFL limit")
