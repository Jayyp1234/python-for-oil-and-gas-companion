# ── The function and the vendor rubric exist ────────────────────────────
expect_true(callable(score_project), name="score_project is a function")
expect_true(sum(VENDOR.values()) == 100 and VENDOR["has_tests"] == 30 and VENDOR["reproducible"] == 30
            and VENDOR["states_decision"] == 15 and VENDOR["has_readme"] == 15 and VENDOR["real_data"] == 10,
            name="VENDOR uses the prescribed weights (tests/reproducible 30, decision/readme 15, real_data 10)")

# ── The SAME project, two verdicts -- the flip is the lesson ────────────
expect(default_result["score"], 85, tol={"abs": 0},
       name="under the default rubric the project scores 85",
       hint="25 + 25 + 20 + 15, missing has_tests (15).")
expect_true(default_result["hireable"] is True,
            name="85 >= 80 -> hireable to a generic reviewer")
expect(vendor_result["score"], 70, tol={"abs": 0},
       name="under the vendor rubric the same project scores 70",
       hint="10 + 15 + 30 + 15, missing has_tests (30).")
expect_true(vendor_result["hireable"] is False,
            name="70 < 80 -> NOT hireable to a tests-first vendor (the verdict flips)")
