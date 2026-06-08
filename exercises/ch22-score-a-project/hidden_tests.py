# ── (a) RESPONDS to the project -- recompute on fresh projects ──────────
import itertools
_keys = list(RUBRIC)
for _bits in [(1, 0, 1, 0, 1), (0, 0, 0, 0, 0), (1, 1, 1, 0, 1), (0, 1, 0, 1, 0)]:
    _p = {k: bool(b) for k, b in zip(_keys, _bits)}
    _exp_score = sum(RUBRIC[k] for k, b in zip(_keys, _bits) if b)
    _r = score_project(_p)
    expect(_r["score"], _exp_score, tol={"abs": 0},
           name=f"score matches an independent recompute for project {_bits}")
    expect_true(_r["hireable"] == (_exp_score >= 80),
                name=f"hireable verdict matches score>=80 for {_bits}")

# ── (b) biggest_gap is the argmax-weight MISSING criterion ──────────────
# A project missing only the two cheapest items -> biggest gap is the dearer of them.
_p = {"real_data": True, "states_decision": True, "reproducible": True, "has_readme": False, "has_tests": False}
expect_true(biggest_gap(_p) in ("has_readme", "has_tests") and RUBRIC[biggest_gap(_p)] == 15,
            name="biggest_gap picks a highest-weight missing item (15 here)")
# Fixing the biggest gap raises the score by exactly its weight.
_before = score_project(_p)["score"]
_g = biggest_gap(_p)
_fixed = dict(_p); _fixed[_g] = True
expect(score_project(_fixed)["score"] - _before, RUBRIC[_g], tol={"abs": 0},
       name="fixing the biggest gap raises the score by exactly that criterion's weight")

# ── (c) RESPONDS to a custom rubric (not the embedded one) ──────────────
_alt = {"real_data": 5, "states_decision": 50, "reproducible": 5, "has_readme": 5, "has_tests": 35}
_p2 = {"real_data": True, "states_decision": False, "reproducible": True, "has_readme": True, "has_tests": False}
expect(score_project(_p2, _alt)["score"], 15, tol={"abs": 0},
       name="score_project uses the rubric passed in (real_data 5 + reproducible 5 + readme 5)")
expect_true(biggest_gap(_p2, _alt) == "states_decision",
            name="biggest_gap under the custom rubric is states_decision (worth 50)")
