expect(both,          {"OD-001","OD-003","OD-005","OD-007","OD-008","OD-009"},
       name="both = drilled ∩ produced")
expect(drilled_only,  {"OD-002","OD-004","OD-006","OD-010"},
       name="drilled_only = drilled − produced")
expect(produced_only, {"OD-011","OD-012"},
       name="produced_only = produced − drilled")
expect(all_known,     drilled | produced,
       name="all_known = drilled ∪ produced")
expect(len(all_known), 12, name="union has 12 distinct wells")
