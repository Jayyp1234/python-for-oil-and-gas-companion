# ── The function exists and returns the readiness shape ─────────────────
expect_true(callable(readiness), name="readiness is a function")
expect_true({"pct", "gaps"} <= set(readiness([2, 3], [2, 3, 4])),
            name="readiness returns a pct and a gaps list")

# ── Verified readiness for the Drilling role given MY_CHAPTERS ──────────
# MY_CHAPTERS=[2,3,4,5,9,13] vs DRILLING=[2,3,4,5,9,13,14] -> 6/7 covered, gap is 14.
expect(drilling["pct"], 85.7, tol={"abs": 0.2},
       name="Drilling readiness is 6/7 = 85.7%",
       hint="pct = 100 * covered / len(required).")
expect_true(drilling["gaps"] == [14],
            name="the only Drilling gap is chapter 14 (drilling analytics)")

# ── A simple known case ─────────────────────────────────────────────────
expect(readiness([2, 3, 4, 16, 17], [2, 3, 4, 5, 16, 17, 18])["pct"], 71.4, tol={"abs": 0.2},
       name="5 of 7 required chapters = 71.4%")
expect_true(readiness([2, 3, 4, 16, 17], [2, 3, 4, 5, 16, 17, 18])["gaps"] == [5, 18],
            name="gaps are the required chapters not completed, in order")
