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

# Fiscal totals run a few percent above the allocated sums (1.05, 1.04, 1.03).
fiscal = pd.DataFrame([
    {"month": 1, "fiscal_oil_bopd": 3150.0},
    {"month": 2, "fiscal_oil_bopd": 2995.2},
    {"month": 3, "fiscal_oil_bopd": 2842.8},
])


def allocation_factor(allocated, fiscal):
    """Series indexed by month: fiscal_total / allocated_total."""
    # TODO
    pass


def reconcile(allocated, fiscal):
    """Copy of allocated with a reconciled_oil_bopd column."""
    # TODO
    pass


print(allocation_factor(allocated, fiscal))
print(reconcile(allocated, fiscal))
