# Hints

## Hint 1

Build the differences with a list comprehension:
`diffs = [monthly_wc[i+1] - monthly_wc[i] for i in range(len(monthly_wc) - 1)]`.
Note `len(...) - 1`: there's one less difference than the number of
months.

## Hint 2

Average the differences: `mean_change = sum(diffs) / len(diffs)`. That's
the headline number you classify on.

## Hint 3

Order matters in the if-chain:
- `abs(mean_change) < 0.02` first → `"Stable"`
- `mean_change > 0.05` next → `"Rapid"`
- otherwise → `"Rising"`

The first two are strict (`<` and `>`); a falling series classifies as
Stable thanks to the `abs`.
