import pandas as pd

allocated = pd.DataFrame([
    {"well": "OD-001", "month": 1, "oil_bopd": 1000},
    {"well": "OD-001", "month": 2, "oil_bopd":  950},
    {"well": "OD-001", "month": 3, "oil_bopd":  900},
    {"well": "OD-003", "month": 1, "oil_bopd":  800},
    {"well": "OD-003", "month": 2, "oil_bopd":  780},
    {"well": "OD-003", "month": 3, "oil_bopd":  760},
    {"well": "OD-005", "month": 1, "oil_bopd": 1200},
    {"well": "OD-005", "month": 2, "oil_bopd": 1150},
    {"well": "OD-005", "month": 3, "oil_bopd": 1100},
])

fiscal = pd.DataFrame([
    {"month": 1, "fiscal_oil_bopd": 3150.0},
    {"month": 2, "fiscal_oil_bopd": 2995.2},
    {"month": 3, "fiscal_oil_bopd": 2842.8},
])


def allocation_factor(allocated, fiscal):
    allocated_total = allocated.groupby("month")["oil_bopd"].sum()
    fiscal_total = fiscal.set_index("month")["fiscal_oil_bopd"]
    return fiscal_total / allocated_total


def reconcile(allocated, fiscal):
    out = allocated.copy()
    factor = allocation_factor(allocated, fiscal)
    out["reconciled_oil_bopd"] = out["oil_bopd"] * out["month"].map(factor)
    return out


factor = allocation_factor(allocated, fiscal)
print("Allocation factors by month:")
print(factor)
reconciled = reconcile(allocated, fiscal)
print("\nMonthly reconciled totals (should equal fiscal):")
print(reconciled.groupby("month")["reconciled_oil_bopd"].sum())
