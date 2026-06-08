import numpy as np

# ── Shape: three runs, each a dict with all five keys ────────────────────
expect_true(callable(analyze_bit_run), name="analyze_bit_run is a function")
expect_true(callable(best_bit), name="best_bit is a function")
expect(len(run_results), 3, name="run_results has one dict per bit run (3)")

_keys = {"footage", "hours", "avg_rop", "avg_mse", "cost_per_foot"}
for i, r in enumerate(run_results):
    expect_true(_keys.issubset(set(r.keys())),
                name=f"run {i} dict has all 5 keys",
                hint="Keys: footage, hours, avg_rop, avg_mse, cost_per_foot.")

# ── Magnitude anchors (soft top bit vs hard base bit) ───────────────────
# The soft top formation drills fastest, the hard base slowest.
expect(run_results[0]["avg_rop"], 113.166, tol={"rel": 1e-2},
       name="Bit 1 (0-3500 ft) avg ROP ~ 113 ft/hr (soft, fastest)",
       hint="Mean of ROP over rows with 0 <= Depth < 3500.")
expect(run_results[2]["avg_rop"], 27.303, tol={"rel": 1e-2},
       name="Bit 3 (7200-9800 ft) avg ROP ~ 27 ft/hr (hard, slowest)",
       hint="Mean of ROP over rows with 7200 <= Depth < 9800.")

# ── Physical decline: ROP falls as the formation hardens with depth ─────
expect_true(run_results[0]["avg_rop"] > run_results[1]["avg_rop"] > run_results[2]["avg_rop"],
            name="avg ROP declines soft -> medium -> hard formation",
            hint="Deeper bit runs drill slower as rock strength rises.")

# ── MSE climbs with depth/hardness (more energy to destroy harder rock) ─
expect_true(run_results[0]["avg_mse"] < run_results[2]["avg_mse"],
            name="avg MSE rises from the soft top bit to the hard base bit",
            hint="Harder, slower drilling needs more specific energy.")

# ── best_bit picks the real argmin of cost per foot ─────────────────────
_cpf = [r["cost_per_foot"] for r in run_results]
expect_true(best_idx in (0, 1, 2), name="best_idx is a valid run index")
expect(best_idx, int(np.argmin(_cpf)),
       name="best_idx equals the run with the lowest cost per foot",
       hint="Compare cost_per_foot across the three runs and take argmin.")
expect(best_idx, 0,
       name="the soft top bit wins on $/ft (cheap invoice + fast ROP)")
