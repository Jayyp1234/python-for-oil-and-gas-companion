# Hints

## Hint 1

Check the required keys first. Loop a tuple of names and `if key not in
kwargs: raise ValueError(...)`. Reject the bad input *before* you start
validating values.

## Hint 2

Use `set` membership for the enum-style validations:
`{"Exploration", "Appraisal", "Development"}` and `{"Drilling",
"Completing", "Producing", "Shut-in", "Abandoned"}`. Membership against a
small set is O(1).

## Hint 3

Return `dict(kwargs)` rather than the original `kwargs`. That way the
caller can't mutate the function's view of its own input later.
