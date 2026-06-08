import math

expect_true("decline_pct" in df.columns,
            name="decline_pct column exists",
            hint="Add it with df['decline_pct'] = ...")

# First row must be NaN - no previous month exists
expect_true(math.isnan(df["decline_pct"].iloc[0]),
            name="first row decline_pct is NaN",
            hint="df['rate'].shift(1) puts NaN in row 0; that propagates through the formula.")

# Row 1: (1000 - 920)/1000 * 100 = 8.0
expect(float(df["decline_pct"].iloc[1]), 8.0, tol={"abs": 1e-9},
       name="month 2 decline = 8.0%")

# Row 5: (760 - 720)/760 * 100 ≈ 5.263158
expect(float(df["decline_pct"].iloc[5]), 40 / 760 * 100, tol={"abs": 1e-9},
       name="month 6 decline ≈ 5.26%")
