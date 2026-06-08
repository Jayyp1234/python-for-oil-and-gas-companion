import matplotlib.pyplot as plt

# Field peaks in the first month (everything declines from there).
expect(peak_month(df), pd.Timestamp("2023-01-01"), name="peak field rate is month 1")

# Month-1 field rate = 2400 + 1800 + 3100.
fm = field_monthly_oil(df)
expect(int(fm.loc[pd.Timestamp("2023-01-01")]), 7300, name="month-1 field rate = 7300 bopd")

# Cumulative volume matches its definition (Σ oil*days).
expect(field_cum_oil_bbl(df), float((df["oil_bopd"] * df["days_on"]).sum()),
       tol={"abs": 1.0}, name="field cum = sum(oil_bopd * days_on)",
       hint="A rate (bopd) times days_on is a volume (bbl).")

# The field-rate plot exists.
_ax = plt.gcf().get_axes()
expect_true(len(_ax) >= 1 and len(_ax[0].lines) >= 1,
            name="field oil-rate plot drawn")
