# ── (a) breakeven is a true crossover: managed >= self at it, < just below ──
_lo = monthly_cost(breakeven - 1)
_at = monthly_cost(breakeven)
expect_true(_lo["managed"] < _lo["self_hosted"],
            name="one request/day below break-even, managed is still cheaper")
expect_true(_at["managed"] >= _at["self_hosted"],
            name="at break-even, the self-hosted box is at least as cheap")

# ── (b) RESPONDS to many prices -- a finite lookup table cannot ─────────
# Probe break-even across several per-call prices the visible test never used, and
# verify the TRUE crossover property at each. A 2-entry lookup (0.20, 0.10) fails here.
for _p in (0.05, 0.13, 0.30, 0.42):
    _be = breakeven_requests_per_day(managed_per_1k=_p)
    _at = monthly_cost(_be, managed_per_1k=_p)
    _lo = monthly_cost(_be - 1, managed_per_1k=_p)
    expect_true(_at["managed"] >= _at["self_hosted"] and _lo["managed"] < _lo["self_hosted"],
                name=f"break-even at managed_per_1k={_p} is a true crossover (not a lookup)",
                hint="At the returned volume managed must be >= self-hosted, and < it one request below.")
# A cheaper per-call price must push break-even strictly higher than the dearer one.
expect_true(breakeven_requests_per_day(managed_per_1k=0.05) >
            breakeven_requests_per_day(managed_per_1k=0.30),
            name="a cheaper per-call price yields a higher break-even (function uses its args)")
# Also responds to the OPS cost knob, not just price.
_be_ops = breakeven_requests_per_day(ops_per_month=600.0)
_at_ops = monthly_cost(_be_ops, ops_per_month=600.0)
expect_true(_at_ops["managed"] >= _at_ops["self_hosted"] and
            monthly_cost(_be_ops - 1, ops_per_month=600.0)["managed"] < _at_ops["self_hosted"],
            name="break-even is a true crossover when ops cost changes too")

# ── (c) Costs scale as specified (independent recompute) ────────────────
for _v in (3_500, 41_000, 123_456):
    expect(monthly_cost(_v)["managed"], round(_v * 30 / 1000 * 0.20, 2), tol={"abs": 0.01},
           name=f"managed cost at {_v}/day matches an independent recompute")
expect_true(monthly_cost(10)["self_hosted"] == monthly_cost(10_000_000)["self_hosted"],
            name="self-hosted cost is volume-independent (an always-on box)")
