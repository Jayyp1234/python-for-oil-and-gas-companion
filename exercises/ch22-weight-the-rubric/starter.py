
# ── The default reviewer rubric and the project under review (do not edit) ──
DEFAULT = {
    "real_data": 25, "states_decision": 25, "reproducible": 20, "has_readme": 15, "has_tests": 15,
}
PROJECT = {"real_data": True, "states_decision": True, "reproducible": True,
           "has_readme": True, "has_tests": False}
# ── end do-not-edit ───────────────────────────────────────────


def score_project(project, rubric):
    """Sum the weights of the criteria met; hireable at >= 80."""
    # TODO: score = sum(rubric[k] for k in rubric if project.get(k))
    # TODO: return {"score": score, "hireable": score >= 80}
    return {"score": 0, "hireable": False}


# TODO: define VENDOR -- tests 30, reproducible 30, states_decision 15, has_readme 15, real_data 10
VENDOR = {}

default_result = score_project(PROJECT, DEFAULT)
vendor_result = score_project(PROJECT, VENDOR)
print(default_result, vendor_result)
