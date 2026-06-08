drilled = {"OD-001", "OD-002", "OD-003", "OD-004", "OD-005",
           "OD-006", "OD-007", "OD-008", "OD-009", "OD-010"}
produced = {"OD-001", "OD-003", "OD-005", "OD-007", "OD-008",
            "OD-009", "OD-011", "OD-012"}

both          = drilled & produced
drilled_only  = drilled - produced
produced_only = produced - drilled
all_known     = drilled | produced

print(f"Both:          {sorted(both)}")
print(f"Drilled only:  {sorted(drilled_only)}")
print(f"Produced only: {sorted(produced_only)}")
print(f"All known:     {sorted(all_known)}  ({len(all_known)} wells)")
