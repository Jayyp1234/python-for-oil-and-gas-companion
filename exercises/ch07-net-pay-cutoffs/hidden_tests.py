# Independent (definitional) recompute of the Base set: count passing samples
# straight from the columns, multiply by STEP_FT. A hardcoded answer fails this.
_pay = (logs["VSHALE"] < 0.40) & (logs["PHIE"] > 0.08) & (logs["SW"] < 0.60)
_expected_base = int(_pay.sum()) * STEP_FT
expect(net_pay_ft(logs, 0.40, 0.08, 0.60), _expected_base, tol={"abs": 1e-6},
       name="Base net pay matches an independent recount")

# step_ft is honoured, not assumed: doubling the sample thickness doubles the pay.
_base = net_pay_ft(logs, 0.40, 0.08, 0.60)
expect(net_pay_ft(logs, 0.40, 0.08, 0.60, step_ft=1.0), _base * 2.0, tol={"abs": 1e-6},
       name="net pay scales with step_ft")

# Physically meaningful anchor: the wet sands (high Sw) must be excluded.
# An absurd cutoff that admits everything equals the full logged interval.
_all = len(logs) * STEP_FT
expect(net_pay_ft(logs, 1.01, -0.01, 1.01), _all, tol={"abs": 1e-6},
       name="cutoffs that pass everything give the full interval")

# Impossible cutoffs yield zero pay (no sample can clear them).
expect(net_pay_ft(logs, 0.0, 0.50, 0.0), 0.0, tol={"abs": 1e-6},
       name="unsatisfiable cutoffs give zero pay")

# All three named sets, recomputed against the spec values.
_tight   = net_pay_ft(logs, 0.30, 0.12, 0.50)
_relaxed = net_pay_ft(logs, 0.50, 0.05, 0.70)
expect_true(_tight <= _base <= _relaxed,
            name="Tight <= Base <= Relaxed (monotonic)")
expect_true(_relaxed > _tight,
            name="loosening cutoffs actually adds pay here")

# pay_value_usd respects a custom per_ft rate.
expect(pay_value_usd(50.0, per_ft=3_000_000), 150_000_000.0, tol={"abs": 1e-6},
       name="pay_value_usd honours a custom per_ft rate")

# Dollar swing between Tight and Relaxed is the reserves at stake.
expect(pay_value_usd(_relaxed) - pay_value_usd(_tight),
       (_relaxed - _tight) * 2_000_000, tol={"abs": 1e-6},
       name="cutoff swing in dollars = footage swing * 2e6")
