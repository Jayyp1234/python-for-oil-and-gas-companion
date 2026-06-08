Write `production_alert(well_name, current_rate, previous_rate, water_cut)`
that returns one of the alert strings below, **checked in this priority
order**:

1. `"Critical: Watered Out"`: water_cut > 0.90
2. `"Critical: Rapid Decline"`: current_rate dropped more than 30% below previous_rate
3. `"Warning: High Water Cut"`: water_cut > 0.75
4. `"Warning: Significant Decline"`: current_rate dropped more than 15% below previous_rate
5. `"Info: Rate Increase"`: current_rate rose by more than 20%
6. `"Normal"`: none of the above

`well_name` is informational only. You can include it in the returned
string if you like (the grader matches with `startswith`, so prefixes
matter and suffixes don't). Apply your function to a portfolio of wells
and verify that the order of `if/elif` statements matters: a well at
4 bopd with 95% water cut should be classified as **Watered Out** before
**Rapid Decline**.

> **Think about it:** what additional data would you want before
> escalating any of these alerts to a workover decision? When does an
> alert mean "investigate" vs "act"?
