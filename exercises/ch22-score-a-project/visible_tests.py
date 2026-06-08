# ── Both functions exist ────────────────────────────────────────────────
expect_true(callable(score_project) and callable(biggest_gap),
            name="score_project and biggest_gap are functions")

# ── MY_PROJECT scores 40 and is not yet hireable ───────────────────────
expect(result["score"], 40, tol={"abs": 0},
       name="MY_PROJECT scores 40 (real_data 25 + has_readme 15)")
expect_true(result["hireable"] is False,
            name="40 < 80, so it is not yet hireable")
expect_true(set(result["missing"]) == {"states_decision", "reproducible", "has_tests"},
            name="the missing criteria are correctly listed")

# ── The biggest gap is the highest-weight missing item ──────────────────
expect_true(next_fix == "states_decision",
            name="the best next fix is states_decision (worth 25, the largest missing)",
            hint="biggest_gap = max(missing, key=lambda k: rubric[k]).")

# ── A complete project is hireable with no gap ─────────────────────────
_full = {k: True for k in RUBRIC}
expect_true(score_project(_full)["score"] == 100 and biggest_gap(_full) is None,
            name="a project meeting every criterion scores 100 with no biggest gap")
