Once the data is clean, the first real question is: how is the *field*
doing? You roll the wells up to a field profile, find the peak, total the
production, and put a number on the decline.

The starter builds a year of monthly oil for three OML 58 wells (`df` with
`well_id`, `date`, `oil_bopd`, `days_on`). Write five functions and a plot:

1. `well_date_ranges(df)`: dict `well → (first_date, last_date)`.
2. `field_monthly_oil(df)`: total field oil **rate** per month (a Series
   indexed by date).
3. `peak_month(df)`: the month with the highest field rate.
4. `field_cum_oil_bbl(df)`: total field oil **volume** = Σ `oil_bopd × days_on`.
5. `avg_decline_rate(df)`: the secant exponential decline from peak to the
   final month: `ln(q_peak / q_final) / months_elapsed` (per month).

Then plot field monthly oil rate over time. The secant decline is exactly
the back-of-envelope number an engineer quotes in a review ("the field's
declining about 5% a month").
