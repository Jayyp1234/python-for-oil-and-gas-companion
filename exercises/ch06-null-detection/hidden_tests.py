summary = count_nulls_by_curve(LAS_TEXT)

# Clean curves report zero.
_by = {r["curve"]: r for _, r in summary.iterrows()}
expect(int(_by["GR"]["n_null"]), 0, name="GR has no nulls")
expect(int(_by["RHOB"]["n_null"]), 0, name="RHOB has no nulls")
expect(int(_by["NPHI"]["n_null"]), 4, name="NPHI has 4 nulls")
expect(int(_by["RT"]["n_null"]), 1, name="RT has 1 null")

# Sorted strictly descending by null_pct.
_pcts = list(summary["null_pct"])
expect_true(all(_pcts[i] >= _pcts[i + 1] for i in range(len(_pcts) - 1)),
            name="summary sorted by null_pct descending")

# A stricter threshold catches RT too; the boundary is exclusive (>).
expect(sorted(unreliable_curves(summary, threshold=5.0)), ["NPHI", "RT"],
       name="threshold=5 flags NPHI and RT")
expect(unreliable_curves(summary, threshold=40.0), [],
       name="threshold=40 flags nothing (exclusive >)")
