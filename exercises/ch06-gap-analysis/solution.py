import pandas as pd

prod = pd.DataFrame([
    {"well_id": "OD-001", "date": "2023-01-01", "oil_bopd": 2400},
    {"well_id": "OD-001", "date": "2023-02-01", "oil_bopd": 2350},
    {"well_id": "OD-001", "date": "2023-03-01", "oil_bopd": 2300},
    {"well_id": "OD-001", "date": "2023-04-01", "oil_bopd": 2260},
    {"well_id": "OD-001", "date": "2023-05-01", "oil_bopd": 2220},
    {"well_id": "OD-001", "date": "2023-06-01", "oil_bopd": 2180},
    {"well_id": "OD-002", "date": "2023-01-01", "oil_bopd": 1800},
    {"well_id": "OD-002", "date": "2023-02-01", "oil_bopd": 1760},
    {"well_id": "OD-002", "date": "2023-05-01", "oil_bopd": 1680},
    {"well_id": "OD-002", "date": "2023-06-01", "oil_bopd": 1650},
    {"well_id": "OD-003", "date": "2023-01-01", "oil_bopd": 3100},
    {"well_id": "OD-003", "date": "2023-02-01", "oil_bopd": 3050},
    {"well_id": "OD-003", "date": "2023-04-01", "oil_bopd": 2980},
])
prod["date"] = pd.to_datetime(prod["date"])


def _month_index(ts):
    return ts.year * 12 + (ts.month - 1)


def find_production_gaps(df, well_col, date_col):
    rows = []
    for well, g in df.groupby(well_col):
        dates = sorted(pd.to_datetime(g[date_col]).tolist())
        expected = pd.date_range(dates[0], dates[-1], freq="MS")
        present = set(dates)
        missing = [d for d in expected if d not in present]

        run = []
        for d in missing:
            if run and _month_index(d) - _month_index(run[-1]) == 1:
                run.append(d)
            else:
                if run:
                    rows.append({well_col: well, "gap_start": run[0], "gap_end": run[-1], "gap_months": len(run)})
                run = [d]
        if run:
            rows.append({well_col: well, "gap_start": run[0], "gap_end": run[-1], "gap_months": len(run)})

    return pd.DataFrame(rows, columns=[well_col, "gap_start", "gap_end", "gap_months"])


gaps = find_production_gaps(prod, "well_id", "date")
for _, r in gaps.iterrows():
    print(f"{r['well_id']}: {r['gap_start'].strftime('%Y-%m')} -> "
          f"{r['gap_end'].strftime('%Y-%m')} ({r['gap_months']} month gap)")
