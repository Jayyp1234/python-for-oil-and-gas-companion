import pandas as pd

df = pd.DataFrame({
    "month": [1, 2, 3, 4, 5, 6],
    "rate":  [1000, 920, 860, 800, 760, 720],
})

# TODO: add df["decline_pct"] using df["rate"].shift(1)

print(df)
