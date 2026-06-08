# Hints

## Hint 1

`np.trapz(y, x)` integrates `y` against `x` using the trapezoidal rule.
Argument order matters: `y` first, `x` second. The result has units of
`y * x`, bopd × days = STB.

## Hint 2

For the exponential fit, take logs:
`slope, intercept = np.polyfit(t_days, np.log(q_bopd), 1)`. Then
`Di_per_day = -slope` (decline is positive, slope of ln(q) is negative)
and `qi = np.exp(intercept)`.

## Hint 3

EUR formula: `eur_stb = (qi - q_econ) / Di_per_day`. With
`q_econ = 30`, you should land somewhere in the 100,000–250,000 STB
range for this rate history.
