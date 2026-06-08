
# ── What a hiring reviewer skims for, and what each is worth (do not edit) ──
RUBRIC = {
    "real_data": 25,
    "states_decision": 25,
    "reproducible": 20,
    "has_readme": 15,
    "has_tests": 15,
}
MY_PROJECT = {"real_data": True, "states_decision": False, "reproducible": False,
              "has_readme": True, "has_tests": False}
# ── end do-not-edit ───────────────────────────────────────────


def score_project(project, rubric=RUBRIC):
    """Sum the weights of the criteria met; list what's missing; hireable at >= 80."""
    score = sum(w for k, w in rubric.items() if project.get(k))
    return {"score": score, "missing": [k for k in rubric if not project.get(k)],
            "hireable": score >= 80}


def biggest_gap(project, rubric=RUBRIC):
    """The missing criterion worth the most points -- the best next fix."""
    missing = [k for k in rubric if not project.get(k)]
    return max(missing, key=lambda k: rubric[k]) if missing else None


result = score_project(MY_PROJECT)
next_fix = biggest_gap(MY_PROJECT)
print("score:", result)
print("highest-value fix:", next_fix, "(+%d pts)" % (RUBRIC[next_fix] if next_fix else 0))
