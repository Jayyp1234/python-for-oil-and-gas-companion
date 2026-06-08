import pandas as pd

factor = allocation_factor(allocated, fiscal)
expect(float(factor.loc[2]), 1.04, tol={"abs": 1e-6}, name="month 2 factor → 1.04")
expect(float(factor.loc[3]), 1.03, tol={"abs": 1e-6}, name="month 3 factor → 1.03")

reconciled = reconcile(allocated, fiscal)

# Every month's reconciled total matches its fiscal total.
_fis = fiscal.set_index("month")["fiscal_oil_bopd"]
for _m in [1, 2, 3]:
    _tot = reconciled[reconciled["month"] == _m]["reconciled_oil_bopd"].sum()
    expect(float(_tot), float(_fis.loc[_m]), tol={"abs": 1e-6},
           name=f"reconciled month {_m} == fiscal")

# Shares preserved: OD-001's fraction of month 1 is unchanged by scaling.
_alloc_share = 1000 / 3000
_rec_m1 = reconciled[reconciled["month"] == 1]
_rec_share = float(_rec_m1[_rec_m1["well"] == "OD-001"]["reconciled_oil_bopd"].iloc[0]) / float(_rec_m1["reconciled_oil_bopd"].sum())
expect(_rec_share, _alloc_share, tol={"abs": 1e-9},
       name="reconciliation preserves each well's share")

# Original frame untouched (worked on a copy).
expect_true("reconciled_oil_bopd" not in allocated.columns,
            name="reconcile works on a copy")
