A drilling operation tracks its mud chemicals as a **dictionary of
dictionaries**: each additive name maps to a record of how much is on
location, the sack weight, the reorder level, and what the additive does.
The starter gives you an 8-item `inventory`.

Write four functions:

1. `total_weight_lb(inv)`: total weight on location:
   `quantity_sacks × unit_weight_lb`, summed over every additive.
2. `below_reorder(inv)`: the names of additives whose `quantity_sacks`
   has dropped **below** their `reorder_sacks` level (time to order more).
3. `add_shipment(inv, material, sacks)`: a delivery arrives: increase that
   additive's `quantity_sacks` and return the new quantity.
4. `use_material(inv, material, sacks)`: the rig consumes material:
   decrease the quantity and return the new amount. If there isn't enough
   on location, **raise `ValueError`** instead of going negative. You
   can't pump barite you don't have.

The last one is the real lesson: a function that silently lets stock go
negative will quietly corrupt every report downstream. Failing loudly is
the correct engineering behaviour.
