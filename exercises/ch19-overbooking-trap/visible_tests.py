# ── The functions exist and the trap dict covers the swept b values ─────
expect_true(callable(eur), name="eur is a function")
expect_true(callable(field_inflation), name="field_inflation is a function")
expect_true(set(trap.keys()) == {0.3, 0.6, 0.9, 0.99},
            name="trap reports an entry for each swept b (0.3, 0.6, 0.9, 0.99)")

# ── Part 1: the REAL field is safe -- removing the cap barely moves it ──
expect(field_inflation_pct, 0.0, tol={"abs": 0.5},
       name="real field EUR rises ~0% when the cap is removed (these wells decline fast)",
       hint="Project 2's wells hit the economic limit before the terminal switch ever fires.")

# ── Part 2: the trap -- uncapped EUR explodes as b -> 1 ─────────────────
# Verified inflation %: b=0.3 ~ 7.5, b=0.6 ~ 48.6, b=0.9 ~ 143.7, b=0.99 ~ 191.4.
expect(trap[0.3]["inflation_pct"], 7.5, tol={"abs": 1.5},
       name="b=0.3: uncapped EUR ~7% above capped (a mild tail)")
expect(trap[0.9]["inflation_pct"], 143.7, tol={"abs": 4},
       name="b=0.9: uncapped EUR ~144% above capped (the tail runs away)")
expect(trap[0.99]["inflation_pct"], 191.4, tol={"abs": 5},
       name="b=0.99: uncapped EUR ~191% above capped -- nearly triple-booked",
       hint="An uncapped hyperbolic with b near 1 flows above the economic limit for centuries.")

# ── For every trap well, uncapped over-books vs capped ──────────────────
for _b in (0.3, 0.6, 0.9, 0.99):
    expect_true(trap[_b]["uncapped"] >= trap[_b]["capped"],
                name=f"b={_b}: uncapped EUR is never below capped EUR")

# ── The headline: the trap deepens monotonically with b ─────────────────
_infl = [trap[b]["inflation_pct"] for b in (0.3, 0.6, 0.9, 0.99)]
expect_true(all(b > a for a, b in zip(_infl, _infl[1:])),
            name="over-booking grows monotonically as b approaches 1",
            hint="Higher b = fatter, longer-lived tail = more phantom barrels.")
