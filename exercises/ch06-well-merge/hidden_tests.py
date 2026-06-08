contrib = well_contribution(prod)
_by = {r["well"]: r for _, r in contrib.iterrows()}

# Exact cumulative volumes.
expect(float(_by["OD-003"]["cum_oil_bbl"]), 271550.0, tol={"abs": 1.0}, name="OD-003 cum = 271,550 bbl")
expect(float(_by["OD-001"]["cum_oil_bbl"]), 211500.0, tol={"abs": 1.0}, name="OD-001 cum = 211,500 bbl")
expect(float(_by["OD-002"]["cum_oil_bbl"]), 157500.0, tol={"abs": 1.0}, name="OD-002 cum = 157,500 bbl")

# Contributions sum to 100% and are sorted descending.
expect(float(contrib["pct_of_field"].sum()), 100.0, tol={"abs": 1e-6}, name="contributions sum to 100%")
_vols = list(contrib["cum_oil_bbl"])
expect_true(all(_vols[i] >= _vols[i + 1] for i in range(len(_vols) - 1)),
            name="contribution table sorted by volume descending")

# Field oil rate for the first month = 2400 + 1800 + 3100.
fm = field_monthly_oil(prod)
expect(int(fm.loc[pd.Timestamp("2023-01-01")]), 7300, name="field oil rate Jan-2023 = 7300 bopd")
