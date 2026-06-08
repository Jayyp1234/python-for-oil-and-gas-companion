
# ── The default reviewer rubric and the project under review (do not edit) ──
DEFAULT = {
    "real_data": 25, "states_decision": 25, "reproducible": 20, "has_readme": 15, "has_tests": 15,
}
PROJECT = {"real_data": True, "states_decision": True, "reproducible": True,
           "has_readme": True, "has_tests": False}
# ── end do-not-edit ───────────────────────────────────────────


def score_project(project, rubric):
    """Sum the weights of the criteria met; hireable at >= 80."""
    score = sum(rubric[k] for k in rubric if project.get(k))
    return {"score": score, "hireable": score >= 80}


# A software vendor values tests and reproducibility over a real dataset.
VENDOR = {
    "real_data": 10, "states_decision": 15, "reproducible": 30, "has_readme": 15, "has_tests": 30,
}

default_result = score_project(PROJECT, DEFAULT)
vendor_result = score_project(PROJECT, VENDOR)
print("under DEFAULT:", default_result)
print("under VENDOR :", vendor_result)
