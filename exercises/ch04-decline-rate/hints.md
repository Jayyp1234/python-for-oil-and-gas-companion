# Hints

## Hint 1

`df["rate"].shift(1)` returns the previous month's rate as a new
Series, with `NaN` in row 0. That is exactly what the formula needs.

## Hint 2

The whole column is one expression:
`df["decline_pct"] = (prev - df["rate"]) / prev * 100`
where `prev = df["rate"].shift(1)`.

## Hint 3

NaN propagates through arithmetic, and that is *good news*. You don't need
to special-case row 0. The shift puts NaN in row 0, the subtraction and
division preserve it, and you end up with NaN where it belongs.
