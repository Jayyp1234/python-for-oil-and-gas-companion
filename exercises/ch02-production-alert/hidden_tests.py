def starts(actual, prefix, name, hint=None):
    expect_true(
        isinstance(actual, str) and actual.startswith(prefix),
        name=name,
        hint=hint,
    )

# Boundary: water_cut == 0.90 must NOT trigger Watered Out (rule is > 0.90).
# But 0.90 IS > 0.75, so it falls through into High Water Cut - that is the
# expected behaviour given the priority order in the spec.
starts(production_alert("A", 1000, 1000, 0.90), "Warning: High Water Cut",
       "water_cut == 0.90 falls into High Water Cut (Watered-Out rule is strict >)",
       hint="0.90 is not > 0.90 (so no Watered Out) but is > 0.75 (so High Water Cut).")

# Boundary: rate drop of exactly 30% must NOT trigger Rapid Decline.
starts(production_alert("A", 700, 1000, 0.10), "Warning: Significant Decline",
       "exact 30% drop falls into Significant Decline (rule is > 30%)")

# Watered out must outrank Significant Decline too (priority = water-cut first).
starts(production_alert("A", 800, 1000, 0.95), "Critical: Watered Out",
       "watered-out beats significant decline")

# A 25% rate rise with high water cut → still High Water Cut, because
# decline checks come first only for *drops*, but high water cut beats Info.
starts(production_alert("A", 1300, 1000, 0.80), "Warning: High Water Cut",
       "high water cut beats Info: Rate Increase",
       hint="Priority order: critical → high water cut → significant decline → info → normal.")

# Rate increase exactly at 20% should NOT trigger Info (rule is > 20%).
starts(production_alert("A", 1200, 1000, 0.10), "Normal",
       "exact 20% rise stays Normal (rule is > 20%)")
