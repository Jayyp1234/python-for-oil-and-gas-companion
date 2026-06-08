import numpy as np


# ── Independent re-implementation of the boundary logic ──────────────────
# Rebuild the run from the embedded Reservoir1D directly (same class in the
# namespace) so a hardcoded `sealed`/`supported` tuple cannot pass. This is a
# clean-room recompute: own producer rate, own boundary well, own run.
def _run_ref(aquifer, q=-100.0, days=720.0, dt=10.0):
    sim = make_reservoir()
    sim.add_well(cell=0, rate_stbd=q)
    if aquifer:
        sim.add_well(cell=sim.nx - 1, bhp_psi=sim.Pi, rw_ft=0.30, skin=0.05)
    sim.run(days, dt)
    return float(sim.P.mean()), float(sim.P[-1])

_ref_sealed = _run_ref(False)
_ref_aq = _run_ref(True)
expect(sealed[0], _ref_sealed[0], tol={"rel": 0.01},
       name="sealed Pavg matches an independent recompute")
expect(sealed[1], _ref_sealed[1], tol={"rel": 0.01},
       name="sealed boundary-cell P matches an independent recompute")
expect(supported[0], _ref_aq[0], tol={"rel": 0.01},
       name="aquifer Pavg matches an independent recompute")
expect(supported[1], _ref_aq[1], tol={"rel": 0.01},
       name="aquifer boundary-cell P matches an independent recompute")


# ── Call run_bc directly on a FRESH window (different days / dt) ──────────
# A hardcoded 720-day/dt=10 answer cannot survive a different run window.
_fresh_sealed = run_bc(False, days=540.0, dt_days=15.0)
_fresh_aq = run_bc(True, days=540.0, dt_days=15.0)
_Pi = make_reservoir().Pi

# Fresh sealed/aquifer must match a clean-room recompute on the same window.
_ref_fs = _run_ref(False, days=540.0, dt=15.0)
_ref_fa = _run_ref(True, days=540.0, dt=15.0)
expect(_fresh_sealed[0], _ref_fs[0], tol={"rel": 0.01},
       name="fresh-window sealed Pavg matches recompute (run_bc honours days/dt)")
expect(_fresh_aq[1], _ref_fa[1], tol={"rel": 0.01},
       name="fresh-window aquifer boundary-cell P matches recompute")

# Shorter window -> less withdrawn -> less depleted -> sealed Pavg higher than
# the full 720-day sealed run. (Monotone: a sealed tank only goes down in time.)
expect_true(_fresh_sealed[0] > sealed[0],
            name="a shorter run depletes the sealed tank less (higher Pavg)",
            hint="With no boundary support, the longer you produce the lower Pavg goes.")


# ── Physical-relationship anchors ────────────────────────────────────────
# 1) The aquifer always supports: for the same window, aquifer Pavg > sealed.
expect_true(_fresh_aq[0] > _fresh_sealed[0],
            name="aquifer beats sealed on the fresh window too (support is general)")

# 2) The aquifer boundary cell sits at Pi to within 1%, while the sealed
#    boundary cell has fallen well below Pi (no clamp there).
expect_true(abs(_fresh_aq[1] - _Pi) / _Pi < 0.01,
            name="fresh aquifer boundary cell pinned to Pi within 1%")
expect_true(_fresh_sealed[1] < _Pi - 500.0,
            name="fresh sealed boundary cell drew down far below Pi (no clamp)")

# 3) The sealed boundary cell (far end) is the LEAST depleted interior cell
#    because the producer is at the heel (cell 0): P[-1] > P[0] when sealed.
_sim = make_reservoir()
_sim.add_well(cell=0, rate_stbd=-100.0)
_sim.run(720.0, 10.0)
expect_true(float(_sim.P[-1]) > float(_sim.P[0]),
            name="sealed: far end (cell -1) is less depleted than the producer cell 0",
            hint="Pressure drains toward the producer at the heel.")

# 4) Heavier withdrawal deepens the sealed depletion (lower Pavg). Compare a
#    stronger producer on the same sealed window.
_heavy = _run_ref(False, q=-150.0)
expect_true(_heavy[0] < _ref_sealed[0],
            name="a stronger producer (-150 STB/d) depletes the sealed tank more",
            hint="More voidage -> larger pressure drop in a closed tank.")

# 5) With NO producer at all and the aquifer on, nothing depletes: every cell
#    stays at Pi (a balanced/quiet model holds initial pressure).
_quiet = make_reservoir()
_quiet.add_well(cell=_quiet.nx - 1, bhp_psi=_quiet.Pi, rw_ft=0.30, skin=0.05)
_quiet.run(720.0, 10.0)
expect(float(_quiet.P.mean()), _Pi, tol={"rel": 1e-6},
       name="no producer + aquifer at Pi -> reservoir stays at Pi (no spurious drift)")
