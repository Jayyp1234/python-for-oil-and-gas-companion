# Hints

## Hint 1

`field_monthly_oil` is `df.groupby("date")["oil_bopd"].sum()`. `peak_month`
is that Series' `.idxmax()`. `well_date_ranges` loops `df.groupby("well_id")`
and records each group's min/max date.

## Hint 2

Cumulative *volume* is rate × time: `(df["oil_bopd"] * df["days_on"]).sum()`.
Don't sum the rates directly; that would add bopd values that each cover a
different number of days.

## Hint 3

For the secant decline, take the field series, find `q_peak` at the peak
month and `q_final` at the last month, count the months between them, and
return `(ln(q_peak) - ln(q_final)) / months`. Guard against zero months or a
zero final rate.
