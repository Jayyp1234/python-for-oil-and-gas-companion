import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def _ref_rate(df, well):
    d = df[df["well"] == well].sort_values("date")
    months = (d["date"] - d["date"].iloc[0]).dt.days / 30.4375
    return float(np.polyfit(months, d["sbhp_psi"], 1)[0])


# The date column really is datetime.
expect_true(str(survey["date"].dtype).startswith("datetime"),
            name="survey date column is datetime")

# OD-001 decline rate matches the polyfit-on-months reference.
expect(float(decline_rate_psi_per_month(survey, "OD-001")), _ref_rate(survey, "OD-001"),
       tol={"abs": 1e-6}, name="OD-001 decline rate (psi/month)",
       hint="months = (date - first_date).dt.days / 30.4375; slope = np.polyfit(months, sbhp, 1)[0].")

# OD-003 is depleting fastest (steepest negative slope).
expect(fastest_depleting(survey), "OD-003", name="OD-003 is depleting fastest")

# The figure has a fitted trend line per well.
_ax = plt.gcf().get_axes()[0]
expect_true(len(_ax.lines) >= 3, name="a trend line per well",
            hint="For each well: ax.plot(months, slope*months + intercept).")
