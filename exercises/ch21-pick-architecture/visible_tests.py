# ── Both functions exist ────────────────────────────────────────────────
expect_true(callable(monthly_cost) and callable(breakeven_requests_per_day),
            name="monthly_cost and breakeven_requests_per_day are functions")

# ── Verified costs at three volumes (self-hosted is flat $330) ──────────
expect(monthly_cost(2_000)["managed"], 12.0, tol={"abs": 0.01}, name="managed cost at 2,000/day is $12")
expect(monthly_cost(2_000)["self_hosted"], 330.0, tol={"abs": 0.01}, name="self-hosted is a flat $330/month")
expect(monthly_cost(20_000)["managed"], 120.0, tol={"abs": 0.01}, name="managed cost at 20,000/day is $120")
expect(monthly_cost(200_000)["managed"], 1200.0, tol={"abs": 0.01}, name="managed cost at 200,000/day is $1,200")

# ── Break-even volume ───────────────────────────────────────────────────
expect(breakeven, 55000, tol={"abs": 1},
       name="break-even is ~55,000 requests/day",
       hint="managed == self_hosted when reqs/day * 30 / 1000 * 0.20 == 330.")
