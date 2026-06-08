import numpy as np

# filter_active_drilling exists.
expect_true(callable(filter_active_drilling),
            name="filter_active_drilling is a function")

# ── Shape anchors: the hard-built log is 240 rows, 180 of them active ────
expect(n_total, 240,
       name="raw_log has 240 rows total")
expect(n_active, 180,
       name="exactly 180 rows are active drilling",
       hint="Keep rows where ROP > 0 AND WOB > 5 AND RPM > 30 (all strict).")

# ── The fraction is consistent with the two counts ──────────────────────
expect(active_pct, 100.0 * n_active / n_total, tol={"abs": 0.01},
       name="active_pct == 100 * n_active / n_total (75.0%)",
       hint="active_fraction returns a float percentage in [0, 100].")

# ── No non-drilling row survived the filter ─────────────────────────────
expect_true(
    active_df["ROP (ft/hr)"].min() > 0
    and active_df["WOB (klbf)"].min() > 5
    and active_df["RPM"].min() > 30,
    name="every surviving row clears all three thresholds",
    hint="Tripping (ROP=0), circulating (WOB<=5), connection (RPM<=30) must be gone.")

# ── The filter actually removed something (not a no-op, not everything) ──
expect_true(0 < active_pct < 100,
            name="filter removed some-but-not-all rows (0 < active_pct < 100)")
