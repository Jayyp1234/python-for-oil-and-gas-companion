import numpy as np
from matplotlib.lines import Line2D

# ── The functions exist ──────────────────────────────────────────────────
expect_true(callable(fw_curves), name="fw_curves is a function")
expect_true(callable(welge_front), name="welge_front is a function")

# ── fw_curves: one length-NPTS array per M ───────────────────────────────
_curves = fw_curves(M_LIST)
expect(set(_curves.keys()), set(M_LIST),
       name="fw_curves has one key per M in [2, 10, 50]")
expect_true(all(np.shape(_curves[M]) == (NPTS,) for M in M_LIST),
            name="each fw curve has NPTS points on the shared SW grid",
            hint="Evaluate fractional_flow on SW for every M.")

# fw runs from 0 (at connate water) to 1 (at residual oil) and rises monotonically.
_fw10 = np.asarray(_curves[10])
expect(float(_fw10[0]), 0.0, tol={"abs": 1e-9}, name="fw = 0 at Sw = Swi")
expect(float(_fw10[-1]), 1.0, tol={"abs": 1e-6}, name="fw = 1 at Sw = 1 - Sor")
expect_true(bool(np.all(np.diff(_fw10) >= -1e-12)),
            name="fw increases monotonically with Sw (M = 10)",
            hint="The fractional-flow curve is non-decreasing in Sw.")

# ── welge_front: front saturation per M (lands on grid nodes) ────────────
expect(welge_front(SW, _curves[2], SWI), 0.68240, tol={"abs": 0.01},
       name="Welge front Sw_f ~ 0.682 at M = 2")
expect(welge_front(SW, _curves[10], SWI), 0.55880, tol={"abs": 0.01},
       name="Welge front Sw_f ~ 0.559 at M = 10")
expect(welge_front(SW, _curves[50], SWI), 0.44000, tol={"abs": 0.01},
       name="Welge front Sw_f ~ 0.440 at M = 50")

# front_by_M wired up to the same numbers.
expect(set(front_by_M.keys()), set(M_LIST),
       name="front_by_M has one key per M")
expect_true(front_by_M[2] > front_by_M[10] > front_by_M[50],
            name="higher M gives a LOWER front saturation (worse sweep)",
            hint="An unfavourable mobility ratio breaks through at lower Sw.")

# ── The plot: one Line2D per M, labels, title, legend ────────────────────
expect_true(hasattr(fig, "get_axes"), name="plot_fw_curves returned a Figure",
            hint="Return the Figure object from plt.subplots.")
_ax = fig.get_axes()[0]
_data_lines = [ln for ln in _ax.lines if len(np.asarray(ln.get_xdata())) > 2]
expect_true(len(_data_lines) >= 3,
            name="three fw curves are drawn (one Line2D per M)",
            hint="Loop ax.plot(SW, curves[M]) over M_LIST.")
expect_true(len(_ax.get_xlabel()) > 0, name="x-axis label set (Sw)")
expect_true(len(_ax.get_ylabel()) > 0, name="y-axis label set (fw)")
expect_true(len(_ax.get_title()) > 0, name="title set")
expect_true(_ax.get_legend() is not None, name="legend present (one entry per M)")
