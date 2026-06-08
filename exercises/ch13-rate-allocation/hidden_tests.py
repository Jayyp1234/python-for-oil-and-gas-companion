import numpy as np


# ── (a) FRESH inputs the visible tests never used ───────────────────────
# Max-oil capacity is min(sum(max_oil), pipeline). Recompute that closed form
# independently and compare -- a "return 2500" stub cannot pass these.
_r1, _t1 = allocate_max_oil(np.array([500.0, 500.0, 500.0]), 900.0)
expect(_t1, min(1500.0, 900.0), tol={"abs": 1e-6},
       name="fresh: capped by pipeline (900 < sum=1500) -> total_oil = 900",
       hint="When the pipeline is the binding limit, total_oil = pipeline.")
expect_true(_r1.sum() <= 900.0 + 1e-6 and np.all(_r1 <= 500.0 + 1e-6),
            name="fresh: rates_oil stays feasible at pipeline=900")

_r2, _t2 = allocate_max_oil(np.array([500.0, 500.0, 500.0]), 2000.0)
expect(_t2, min(1500.0, 2000.0), tol={"abs": 1e-6},
       name="fresh: capped by well maxima (sum=1500 < 2000) -> total_oil = 1500",
       hint="When wells are the binding limit, total_oil = sum(max_oil).")

# Slack-constraint case on the original wells: a pipeline far above sum(MAX_OIL)
# lets every well run flat out -> total_oil = 3300, NOT 2500. Kills a hardcode.
_r3, _t3 = allocate_max_oil(MAX_OIL, 4000.0)
expect(_t3, float(np.sum(MAX_OIL)), tol={"abs": 1e-6},
       name="slack pipeline (4000) -> all wells at max, total_oil = 3300",
       hint="With the cap non-binding the answer is sum(MAX_OIL) = 3300, not 2500.")


# ── (b) Independent profit optimum WITHOUT calling the student function ──
# Greedy fill by DESCENDING margin, capped by the pipeline. This is a wholly
# separate implementation of the same LP (the LP optimum of a single knapsack
# capacity with box bounds IS the greedy-by-margin fill).
def _greedy_profit(max_oil, op_cost, price, pipeline):
    margin = price - op_cost
    order = np.argsort(-margin)          # best margin first
    rates = np.zeros(len(max_oil), float)
    remaining = pipeline
    for i in order:
        take = min(max_oil[i], remaining)
        rates[i] = take
        remaining -= take
        if remaining <= 0:
            break
    profit = float(np.sum(margin * rates))
    return rates, profit

_, _gp75 = _greedy_profit(MAX_OIL, OP_COST, OIL_PRICE, PIPELINE_BPD)
expect(total_profit, _gp75, tol={"abs": 1e-3},
       name="profit matches an independent greedy-by-margin recompute (price=75)",
       hint="LP with one capacity + box bounds == greedy fill by descending margin.")
# Sanity: that independent number is the hand-computed 67*1500 + 65*1000.
expect(_gp75, 67.0 * 1500.0 + 65.0 * 1000.0, tol={"abs": 1e-6},
       name="independent greedy profit equals the closed-form 165,500")

# Fresh PRICE the visible tests never used: margins [40, 36, 42] at price=50.
# Same greedy order (well3, well1, well2) -> 42*1500 + 40*1000 = 103,000.
_rp50, _tp50 = allocate_max_profit(MAX_OIL, OP_COST, 50.0, PIPELINE_BPD)
_, _gp50 = _greedy_profit(MAX_OIL, OP_COST, 50.0, PIPELINE_BPD)
expect(_tp50, _gp50, tol={"abs": 1e-3},
       name="fresh price=50: profit matches the independent greedy recompute")
expect(_tp50, 42.0 * 1500.0 + 40.0 * 1000.0, tol={"abs": 1e-6},
       name="fresh price=50: profit = 103,000 (closed form)")
expect_true(_rp50[1] < 1.0,
            name="fresh price=50: the lowest-margin well is still dropped")


# ── (c) Physical relationships that defeat hardcoding ───────────────────
# Monotonicity: more pipeline capacity can never REDUCE total oil produced.
_caps = [1000.0, 2000.0, 3000.0]
_totals = [allocate_max_oil(MAX_OIL, p)[1] for p in _caps]
for p, t in zip(_caps, _totals):
    # Below sum(MAX_OIL)=3300 each cap is binding, so total_oil == cap exactly.
    expect(t, min(p, float(np.sum(MAX_OIL))), tol={"abs": 1e-6},
           name=f"total_oil tracks the binding limit at pipeline={p:.0f}")
expect_true(_totals[0] <= _totals[1] <= _totals[2],
            name="total_oil is non-decreasing in pipeline capacity (monotonic)",
            hint="Relaxing the capacity constraint can only help.")

# The reported total_profit really is the margin-weighted sum of rates_profit
# (not a detached constant): recompute from the returned rates.
_rp = np.asarray(rates_profit, dtype=float)
_margin = OIL_PRICE - OP_COST
expect(total_profit, float(np.sum(_margin * _rp)), tol={"abs": 1e-6},
       name="reported total_profit equals sum(margin * rates_profit)")

# Profit-optimal throughput also fills the pipeline (capacity is scarce here).
expect(_rp.sum(), PIPELINE_BPD, tol={"abs": 0.5},
       name="profit-optimal allocation also uses the full pipeline (2500 STB/d)")
