import numpy as np


# ── Independent recompute of ONE grid with a fresh simulator instance ─────
# Rebuild the nx=40 metric from scratch so a hardcoded dict cannot pass.
def _metric_ref(nx, length_ft=LENGTH_FT, days=DAYS, dt=DT_DAYS, bhp=BHP_PSI):
    r = Reservoir1D(nx, length_ft, WIDTH_FT, HEIGHT_FT, K_MD, PHI,
                    CT_PSI, MU_CP, PI_PSI, Bo=BO)
    r.add_well(0, bhp_psi=bhp)
    r.run(days, dt)
    return float(r.P.mean())


_ref_40 = _metric_ref(40)
expect(metric_by_nx[40], _ref_40, tol={"rel": 1e-6},
       name="nx=40 metric matches an independent recompute")


# ── metric_for_nx must run the actual simulator (call it on a FRESH nx) ────
# nx=160 is not in NX_LIST, so a hardcoded lookup table would miss it. It must
# also fall on the converged side: closer to nx=80 than nx=80 is to nx=40.
_m160 = metric_for_nx(160)
expect(_m160, _metric_ref(160), tol={"rel": 1e-6},
       name="metric_for_nx(160) reproduces an independent recompute")
expect_true(BHP_PSI < _m160 < metric_by_nx[80],
            name="finer grid (nx=160) gives a still-lower, still-bounded Pavg",
            hint="Refining further keeps nudging Pavg down toward the true value.")
expect_true(abs(_m160 - metric_by_nx[80]) < abs(metric_by_nx[80] - metric_by_nx[40]),
            name="convergence continues: |m160 - m80| < |m80 - m40|",
            hint="The change per refinement keeps shrinking.")


# ── refine() on a FRESH grid list returns matching, converging metrics ────
_fresh = refine([25, 50, 100])
expect(set(_fresh.keys()), {25, 50, 100},
       name="fresh-list refine has one key per nx")
expect_true(all(np.isfinite(v) and BHP_PSI < v < PI_PSI for v in _fresh.values()),
            name="fresh-list metrics are finite and physically bounded")
expect(_fresh[50], _metric_ref(50), tol={"rel": 1e-6},
       name="fresh-list nx=50 matches an independent recompute")
expect_true(abs(_fresh[100] - _fresh[50]) < abs(_fresh[50] - _fresh[25]),
            name="fresh list converges: |m100 - m50| < |m50 - m25|")


# ── Physical-relationship anchors ────────────────────────────────────────
# 1) Depletion: with no injection, the average pressure MUST fall below Pi for
#    every grid (mass is being voided out of the producer).
expect_true(all(v < PI_PSI for v in metric_by_nx.values()),
            name="every grid shows net depletion (Pavg < Pi = 4000 psi)",
            hint="A lone producer can only take fluid out, dropping Pavg.")

# 2) The producer-cell pressure is pulled toward its BHP, so for any grid the
#    cell-0 pressure must be at or below the field-average pressure.
def _well_cell_pressure(nx):
    r = Reservoir1D(nx, LENGTH_FT, WIDTH_FT, HEIGHT_FT, K_MD, PHI,
                    CT_PSI, MU_CP, PI_PSI, Bo=BO)
    r.add_well(0, bhp_psi=BHP_PSI)
    r.run(DAYS, DT_DAYS)
    return float(r.P[0]), float(r.P.mean())

_p0, _pavg = _well_cell_pressure(80)
expect_true(BHP_PSI <= _p0 <= _pavg,
            name="producer-cell pressure sits between BHP and the field average",
            hint="Drawdown makes cell 0 the lowest-pressure cell in the field.")

# 3) A longer depletion (twice the days) must void MORE fluid -> lower Pavg.
#    This confirms the metric responds to the physics, not a frozen number.
_long = _metric_ref(40, days=2 * DAYS)
expect_true(_long < metric_by_nx[40],
            name="running twice as long depletes further (lower Pavg)",
            hint="More producing time = more voidage = lower average pressure.")

# 4) The converged tail is genuinely small: the nx=80 -> nx=160 change is well
#    under 1 psi, i.e. << the 1500 psi total depletion span (Pi - BHP). The grid
#    has essentially stopped moving the answer.
expect_true(abs(_m160 - metric_by_nx[80]) < 0.01 * (PI_PSI - BHP_PSI),
            name="refinement change (nx80->nx160) is < 1% of the depletion span",
            hint="Once the grid is fine enough, doubling cells barely moves Pavg.")
