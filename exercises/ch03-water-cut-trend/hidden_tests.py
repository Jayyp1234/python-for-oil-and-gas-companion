# Falling series with magnitude > 0.02 must classify as Stable, because the
# threshold is on absolute mean change.
expect(classify_wc_trend([0.50, 0.49, 0.48, 0.47]), "Stable",
       name="slowly falling → Stable",
       hint="Compare abs(mean_change) to 0.02 - direction doesn't matter for Stable.")

# Boundary at 0.05 - mean exactly 0.05 should NOT be Rapid (rule is > 0.05)
expect(classify_wc_trend([0.10, 0.15, 0.20, 0.25]), "Rising",
       name="exact 0.05 mean change → Rising (Rapid is strict >)")

# Just above 0.05 → Rapid
expect(classify_wc_trend([0.10, 0.16, 0.22, 0.28]), "Rapid",
       name="0.06 mean change → Rapid")

# Boundary at 0.02 - exact 0.02 → Rising (Stable is strict <)
expect(classify_wc_trend([0.10, 0.12, 0.14, 0.16]), "Rising",
       name="exact 0.02 mean change → Rising (Stable is strict <)")
