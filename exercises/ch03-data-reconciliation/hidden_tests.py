# All four results must be sets - using lists would still get the right
# elements but loses the "set semantics" point.
for name, value in [("both", both), ("drilled_only", drilled_only),
                    ("produced_only", produced_only), ("all_known", all_known)]:
    expect_true(isinstance(value, set), name=f"{name} is a set",
                hint="Use the set operators &, -, |. Don't convert to a list.")

# Disjoint partitioning: union = both ∪ drilled_only ∪ produced_only.
expect(both | drilled_only | produced_only, all_known,
       name="union of the three buckets equals all_known")

# both is disjoint from each side-only bucket.
expect_true(both.isdisjoint(drilled_only),
            name="both ∩ drilled_only = ∅")
expect_true(both.isdisjoint(produced_only),
            name="both ∩ produced_only = ∅")
