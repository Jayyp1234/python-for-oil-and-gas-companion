import numpy as np

# Each well spans the full year.
ranges = well_date_ranges(df)
expect(ranges["OD-001"][0], pd.Timestamp("2023-01-01"), name="OD-001 starts 2023-01")
expect(ranges["OD-001"][1], pd.Timestamp("2023-12-01"), name="OD-001 ends 2023-12")

# Field rate declines month over month (no later month beats month 1).
fm = field_monthly_oil(df)
expect_true(fm.iloc[0] == fm.max(), name="field rate is highest in month 1")

# Decline rate matches the secant-exponential definition and is a sane field number.
_pm = fm.idxmax()
_months = (fm.index[-1].year - _pm.year) * 12 + (fm.index[-1].month - _pm.month)
_ref = (np.log(float(fm.loc[_pm])) - np.log(float(fm.iloc[-1]))) / _months
expect(avg_decline_rate(df), _ref, tol={"abs": 1e-9},
       name="avg_decline_rate matches ln(q_peak/q_final)/months")
expect_true(0.02 < avg_decline_rate(df) < 0.08,
            name="field decline is a few percent per month")
