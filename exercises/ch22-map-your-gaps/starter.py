
# ── Reference roles from the chapter (do not edit) ───────────────────────
ROLES = {
    "Reservoir/Production Engineer who codes": [2, 3, 4, 5, 7, 8, 9, 10, 12, 13],
    "Petroleum Data Analyst":                  [2, 3, 4, 5, 6, 9, 15, 20],
    "Petroleum Data Scientist / ML Engineer":  [2, 3, 4, 5, 16, 17, 18, 19, 21],
}
MY_CHAPTERS = [2, 3, 4, 5, 9, 13]
# ── end do-not-edit ───────────────────────────────────────────


def readiness(completed, required):
    """Percent of a role's required chapters covered, and the gaps that remain."""
    # TODO: done = set(completed)
    # TODO: have = [c for c in required if c in done]
    # TODO: return {"pct": round(100 * len(have) / len(required), 1),
    # TODO:         "gaps": [c for c in required if c not in done]}
    return {"pct": 0.0, "gaps": []}


# TODO: DRILLING = [2, 3, 4, 5, 9, 13, 14]; drilling = readiness(MY_CHAPTERS, DRILLING)
DRILLING = []
drilling = {}
print(drilling)
