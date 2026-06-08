# ── (a) RESPONDS to both arguments -- a hardcoded result cannot ─────────
# Fresh (completed, required) pairs the visible test never used; recompute by hand.
_cases = [
    ([2, 3, 4, 5, 7, 8, 9, 10, 12, 13], ROLES["Reservoir/Production Engineer who codes"]),
    ([2, 3, 4, 5], ROLES["Petroleum Data Scientist / ML Engineer"]),
    ([16, 17, 18, 19, 21, 2, 3, 4, 5], ROLES["Petroleum Data Scientist / ML Engineer"]),
    ([], [7, 8, 9]),
]
for _done, _req in _cases:
    _r = readiness(_done, _req)
    _have = sum(1 for c in _req if c in set(_done))
    expect(_r["pct"], round(100 * _have / len(_req), 1), tol={"abs": 0.05},
           name=f"readiness pct matches an independent recompute ({_have}/{len(_req)})")
    expect_true(_r["gaps"] == [c for c in _req if c not in set(_done)],
                name="gaps match the independently computed missing chapters (order preserved)")

# ── (b) Full coverage and empty coverage are the boundaries ─────────────
expect(readiness([2, 3, 4, 5, 7, 8, 9, 10, 12, 13], ROLES["Reservoir/Production Engineer who codes"])["pct"],
       100.0, tol={"abs": 0.05}, name="all required chapters completed -> 100% and no gaps")
expect_true(readiness([], [7, 8, 9])["gaps"] == [7, 8, 9],
            name="no chapters completed -> every required chapter is a gap")

# ── (c) Extra completed chapters beyond the role don't inflate the score ──
expect(readiness([2, 3, 4, 5, 99, 100], [2, 3, 4])["pct"], 100.0, tol={"abs": 0.05},
       name="chapters outside the role are ignored (pct is over REQUIRED, not completed)")
