# Both functions exist.
expect_true(callable(net_pay_ft), name="net_pay_ft is a function")
expect_true(callable(pay_value_usd), name="pay_value_usd is a function")

# Base set lands in the oil-pay sand (7400-7600), roughly 150-260 ft.
base = net_pay_ft(logs, 0.40, 0.08, 0.60)
expect_true(150.0 <= base <= 260.0, name="Base net pay is ~the oil-pay zone (150-260 ft)",
            hint="Base cutoffs should isolate the 7400-7600 oil sand, near 200 ft.")

# Dollar value: net pay feet * $2e6.
expect(pay_value_usd(base), base * 2_000_000, tol={"abs": 1e-6},
       name="pay_value_usd = net_pay_ft * 2e6")
expect(pay_value_usd(100.0), 200_000_000.0, tol={"abs": 1e-6},
       name="100 ft of pay is worth $200M")

# Monotonic: looser cutoffs never reduce pay.
tight   = net_pay_ft(logs, 0.30, 0.12, 0.50)
relaxed = net_pay_ft(logs, 0.50, 0.05, 0.70)
expect_true(tight <= base <= relaxed,
            name="net pay is monotonic: Tight <= Base <= Relaxed",
            hint="Relaxing every cutoff can only let more samples through.")
