import numpy as np
import pandas as pd


def _ref_rate(df, well):
    d = df[df["well"] == well].sort_values("date")
    months = (d["date"] - d["date"].iloc[0]).dt.days / 30.4375
    return float(np.polyfit(months, d["sbhp_psi"], 1)[0])


# Rates match the reference for the other two wells.
expect(float(decline_rate_psi_per_month(survey, "OD-003")), _ref_rate(survey, "OD-003"),
       tol={"abs": 1e-6}, name="OD-003 decline rate matches reference")
expect(float(decline_rate_psi_per_month(survey, "OD-005")), _ref_rate(survey, "OD-005"),
       tol={"abs": 1e-6}, name="OD-005 decline rate matches reference")

# All three wells are depleting (negative slope).
for _well in ["OD-001", "OD-003", "OD-005"]:
    expect_true(decline_rate_psi_per_month(survey, _well) < 0,
                name=f"{_well} pressure is declining")

# OD-003 is steeper than OD-001, which is steeper than OD-005.
_r1 = decline_rate_psi_per_month(survey, "OD-001")
_r3 = decline_rate_psi_per_month(survey, "OD-003")
_r5 = decline_rate_psi_per_month(survey, "OD-005")
expect_true(_r3 < _r1 < _r5, name="depletion order: OD-003 < OD-001 < OD-005")

# months_to_abandonment matches the reference and is a sensible horizon.
def _ref_months(df, well, p=2000):
    d = df[df["well"] == well].sort_values("date")
    latest = d["sbhp_psi"].iloc[-1]
    return (p - latest) / _ref_rate(df, well)


expect(float(months_to_abandonment(survey, "OD-003")), _ref_months(survey, "OD-003"),
       tol={"abs": 1e-6}, name="OD-003 months-to-abandonment matches reference")
expect_true(months_to_abandonment(survey, "OD-003") > 0,
            name="abandonment is in the future (positive months)")
