import math

# Every row except the first must equal the closed-form value.
rates = [1000, 920, 860, 800, 760, 720]
for i in range(1, 6):
    expected = (rates[i - 1] - rates[i]) / rates[i - 1] * 100
    expect(float(df["decline_pct"].iloc[i]), expected, tol={"abs": 1e-9},
           name=f"month {i + 1} decline matches (prev - curr)/prev * 100")

# Column is on the original df, not a separate table.
expect_true(len(df) == 6, name="df still has 6 rows")
expect_true(set(["month", "rate", "decline_pct"]).issubset(df.columns),
            name="all three columns present")
