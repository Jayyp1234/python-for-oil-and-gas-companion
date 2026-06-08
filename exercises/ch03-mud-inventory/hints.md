# Hints

## Hint 1

Every additive's record is a dict. `total_weight_lb` is a `sum(...)` over
`inv.values()`; `below_reorder` is a list comprehension over `inv.items()`
that keeps names where `quantity_sacks < reorder_sacks`.

## Hint 2

`add_shipment` and `use_material` both reach into `inv[material]
["quantity_sacks"]` and change it in place, then return the new value.

## Hint 3

In `use_material`, read the available quantity *first*. If the requested
`sacks` exceeds it, `raise ValueError(...)` before you subtract anything.
That way a failed call never corrupts the stock level.
