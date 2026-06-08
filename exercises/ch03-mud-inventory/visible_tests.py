expect_true(isinstance(inventory, dict), name="inventory is a dict")
expect(len(inventory), 8, name="eight additives on location")

# 1200*100 + 250*100 + 80*55 + 60*55 + 90*50 + 700*110 + 120*55 + 200*50
expect(total_weight_lb(inventory), 250800, name="total_weight_lb → 250,800 lb")

# Bentonite (250 < 300) and CMC (80 < 100) are below their reorder levels.
expect_true(set(below_reorder(inventory)) == {"Bentonite", "CMC"},
            name="below_reorder → {Bentonite, CMC}",
            hint="Compare each item's quantity_sacks against its reorder_sacks.")
