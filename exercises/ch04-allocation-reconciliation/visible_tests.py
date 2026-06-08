import pandas as pd

factor = allocation_factor(allocated, fiscal)

# Month 1: fiscal 3150 / allocated 3000 = 1.05.
expect(float(factor.loc[1]), 1.05, tol={"abs": 1e-6},
       name="month 1 allocation factor → 1.05",
       hint="groupby('month')['oil_bopd'].sum() gives the allocated totals.")

reconciled = reconcile(allocated, fiscal)

# Each month's reconciled rates now sum to the fiscal total.
_m1 = reconciled[reconciled["month"] == 1]["reconciled_oil_bopd"].sum()
expect(float(_m1), 3150.0, tol={"abs": 1e-6},
       name="reconciled month 1 sums to fiscal 3150")

# A single well scales by its month factor: OD-001 month 1 = 1000 * 1.05.
_od1 = reconciled[(reconciled["well"] == "OD-001") & (reconciled["month"] == 1)].iloc[0]
expect(float(_od1["reconciled_oil_bopd"]), 1050.0, tol={"abs": 1e-6},
       name="OD-001 month 1 reconciled → 1050")
