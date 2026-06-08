# Hints

## Hint 1

`group_by_well`: build a dict with `setdefault(well, []).append(r)`, then
sort each well's list in place with `key=lambda r: r["month"]`. Sorting
matters; the input months are scrambled.

## Hint 2

`well_summary`: reuse `group_by_well`, then for each well pull the oil and
water lists. Averages are `sum / len`; cumulative volumes are `sum *
DAYS_PER_MONTH`; the latest water cut comes from `rows[-1]` (last month,
because you sorted).

## Hint 3

`round_trip_ok`: `restored = json.loads(json.dumps(group_by_well(records)))`,
then compare the total oil computed from `records` against the total
computed by walking `restored.values()`. They should be equal.
