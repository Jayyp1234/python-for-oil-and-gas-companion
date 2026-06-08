# Hints

## Hint 1

Work one well at a time with `df.groupby(well_col)`. Sort its dates, then
build the *expected* monthly calendar:
`pd.date_range(first, last, freq="MS")`. Anything in that range but not in
the well's actual dates is a missing month.

## Hint 2

Walk the missing months in order and group consecutive ones. A robust
"are these adjacent months?" test is to compare integer month indices:
`ts.year*12 + (ts.month-1)` differing by exactly 1.

## Hint 3

Each finished run becomes one row: `gap_start` = run[0], `gap_end` =
run[-1], `gap_months` = len(run). Don't forget to flush the final run after
the loop ends.
