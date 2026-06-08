import numpy as np

# The two functions exist.
expect_true(callable(metric_for_nx), name="metric_for_nx is a function")
expect_true(callable(refine), name="refine is a function")

# refine returns one metric per nx in the list.
expect(set(metric_by_nx.keys()), set(NX_LIST),
       name="metric_by_nx has one key per nx in [20, 40, 80]")
expect_true(all(np.isfinite(v) for v in metric_by_nx.values()),
            name="every run completed with a finite average pressure (no blow-up)",
            hint="The implicit simulator is unconditionally stable; P should stay finite.")

# Every run depletes the SAME reservoir, so the average pressure sits between the
# producer BHP (2500 psi) and the initial pressure (4000 psi) for all grids.
expect_true(all(BHP_PSI < v < PI_PSI for v in metric_by_nx.values()),
            name="average pressure is between BHP (2500) and Pi (4000) for every grid",
            hint="Depletion drops Pavg below Pi but it stays above the producer BHP.")

# Reference metric (average reservoir pressure, psi) at each resolution.
expect(metric_by_nx[20], 2504.16388, tol={"rel": 0.01}, name="Pavg at nx=20 ~ 2504.2 psi")
expect(metric_by_nx[40], 2502.86475, tol={"rel": 0.01}, name="Pavg at nx=40 ~ 2502.9 psi")
expect(metric_by_nx[80], 2501.76652, tol={"rel": 0.01}, name="Pavg at nx=80 ~ 2501.8 psi")

# ── Convergence: successive differences shrink as the grid is refined ─────
# |m80 - m40| < |m40 - m20|. This is the heart of a grid-refinement study:
# doubling the cells changes the answer by a DIMINISHING amount.
_d_coarse = abs(metric_by_nx[40] - metric_by_nx[20])
_d_fine = abs(metric_by_nx[80] - metric_by_nx[40])
expect_true(_d_fine < _d_coarse,
            name="metric converges: |m80 - m40| < |m40 - m20|",
            hint="Each refinement should move the answer LESS than the previous one.")
