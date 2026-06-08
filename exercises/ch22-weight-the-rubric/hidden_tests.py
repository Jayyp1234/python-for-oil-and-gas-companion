# ── (a) RESPONDS to the rubric passed in -- recompute under both ────────
def _score(project, rubric):
    return sum(rubric[k] for k in rubric if project.get(k))

expect(default_result["score"], _score(PROJECT, DEFAULT), tol={"abs": 0},
       name="default score matches an independent recompute")
expect(vendor_result["score"], _score(PROJECT, VENDOR), tol={"abs": 0},
       name="vendor score matches an independent recompute")

# ── (b) The hireable verdict genuinely flips on this project ────────────
expect_true(default_result["hireable"] != vendor_result["hireable"],
            name="the same project's hireable verdict differs between the two rubrics")

# ── (c) Fresh projects score correctly under a fresh rubric ─────────────
_alt = {"real_data": 40, "states_decision": 40, "reproducible": 5, "has_readme": 5, "has_tests": 10}
for _bits in [(1, 1, 0, 0, 0), (1, 0, 1, 1, 1), (0, 0, 0, 0, 0)]:
    _p = {k: bool(b) for k, b in zip(DEFAULT, _bits)}
    _r = score_project(_p, _alt)
    _exp = sum(_alt[k] for k, b in zip(_alt, _bits) if b)
    expect(_r["score"], _exp, tol={"abs": 0},
           name=f"score under a custom rubric matches recompute for {_bits}")
    expect_true(_r["hireable"] == (_exp >= 80),
                name=f"hireable matches score>=80 under the custom rubric for {_bits}")

# ── (d) A project meeting everything is hireable under ANY rubric summing to >=80 ──
_full = {k: True for k in DEFAULT}
expect_true(score_project(_full, VENDOR)["score"] == 100 and score_project(_full, VENDOR)["hireable"],
            name="a complete project scores 100 under the vendor rubric too")
