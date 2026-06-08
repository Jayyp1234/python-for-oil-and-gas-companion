import pandas as pd
import matplotlib.pyplot as plt

# top10 is the right shape and ordered descending
expect_true(isinstance(top10, pd.DataFrame), name="top10 is a DataFrame")
expect(len(top10), 10, name="top10 has exactly 10 rows")
rates = list(top10["oil_bopd"])
expect_true(rates == sorted(rates, reverse=True),
            name="top10 sorted by oil_bopd descending",
            hint="wells.sort_values('oil_bopd', ascending=False).head(10)")
expect(rates[0], 2950, name="top well is OD-007 at 2950 bopd")
