import copy

# Work on a copy so mutations don't leak between checks.
_inv = copy.deepcopy(inventory)

# A delivery of 200 sacks of CMC: 80 → 280, and the dict is mutated.
expect(add_shipment(_inv, "CMC", 200), 280, name="add_shipment returns new quantity")
expect(_inv["CMC"]["quantity_sacks"], 280, name="add_shipment mutates the record")

# Drawing barite down: 1200 → 1000.
expect(use_material(_inv, "Barite", 200), 1000, name="use_material draws Barite to 1000")

# Over-withdrawal must raise - you can't use stock you don't have.
expect_raises(use_material, ValueError, args_=(_inv, "CMC", 99999),
              name="over-withdrawal raises ValueError",
              hint="Check sacks > available BEFORE subtracting; raise ValueError if so.")

# ...and the failed withdrawal must leave the stock untouched (280, not negative).
expect(_inv["CMC"]["quantity_sacks"], 280, name="failed withdrawal leaves stock untouched")

# Consuming KCl (700 → 250) pushes it below its 300-sack reorder level.
use_material(_inv, "KCl", 450)
expect_true("KCl" in below_reorder(_inv),
            name="KCl appears in below_reorder after a 450-sack draw")
