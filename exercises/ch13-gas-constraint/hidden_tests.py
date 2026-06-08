import numpy as np


# ── Independent recompute: greedy water-fill by ASCENDING GOR ────────────
# The LP has a closed-form greedy optimum: spend the gas budget on the
# cheapest-gas oil first. Sort wells by GOR ascending; fill each to the
# smallest of (well cap, remaining liquid budget, remaining gas budget),
# decrementing both budgets. This NEVER calls allocate_with_gas, so a
# hardcoded constant cannot survive it.
def _greedy_total(gas_max):
    order = np.argsort(GOR)                 # cheapest gas per STB first
    rates = np.zeros(len(GOR))
    gas_left = gas_max * 1e6                # scf budget
    liq_left = PIPELINE_BPD                 # STB budget
    for i in order:
        if gas_left <= 0.0 or liq_left <= 0.0:
            break
        cap = min(MAX_OIL[i], liq_left)     # well + liquid budget
        gas_cap = gas_left / GOR[i]         # gas budget -> max STB this well
        take = min(cap, gas_cap)
        rates[i] = take
        gas_left -= take * GOR[i]
        liq_left -= take
    return float(rates.sum())


# FRESH gas limits the visible tests never used (0.8 and 2.5 are visible).
# Expected totals from the independent greedy recompute:
#   G=0.8 -> 1833.333,  G=1.0 -> 2166.667,  G=1.2 -> 2500.0,  G=2.5 -> 2500.0
for _G in [1.0, 1.2]:
    _rates, _tot = allocate_with_gas(MAX_OIL, GOR, PIPELINE_BPD, _G)
    _ref = _greedy_total(_G)
    expect(_tot, _ref, tol={"abs": 1.0},
           name=f"fresh gas cap {_G} MMscf/d: total oil matches independent greedy fill",
           hint="Fill cheapest-gas oil first until liquid or gas budget runs out.")

# Spot-check the exact magnitudes a fabricated 2500 cannot fake.
_r10, _t10 = allocate_with_gas(MAX_OIL, GOR, PIPELINE_BPD, 1.0)
expect(_t10, 2166.667, tol={"abs": 1.0},
       name="gas cap 1.0 MMscf/d -> 2166.67 STB/d (not the book 2500)",
       hint="Between 0.8 and 1.2 the gas constraint binds below the pipeline.")
_r12, _t12 = allocate_with_gas(MAX_OIL, GOR, PIPELINE_BPD, 1.2)
expect(_t12, 2500.0, tol={"abs": 1.0},
       name="gas cap 1.2 MMscf/d -> 2500 STB/d (gas just stops binding)")

# ── Verify the whole greedy/LP equivalence across the binding ladder ─────
for _G in [0.8, 1.0, 1.2, 1.5, 2.5]:
    _rates, _tot = allocate_with_gas(MAX_OIL, GOR, PIPELINE_BPD, _G)
    expect(_tot, _greedy_total(_G), tol={"abs": 1.0},
           name=f"LP total matches greedy closed form at gas cap {_G} MMscf/d")

# ── Relationship anchor 1: total oil is NON-DECREASING in gas_max ────────
# More gas-handling capacity can only ever help (or do nothing) -- it can
# never reduce the achievable oil. Monotonicity a constant cannot fake
# (a constant would be flat, which passes <=, so we also assert STRICT
# increase across the binding region below).
_grid = [0.8, 1.0, 1.2, 1.5, 2.5]
_totals = [allocate_with_gas(MAX_OIL, GOR, PIPELINE_BPD, g)[1] for g in _grid]
for _a, _b in zip(_totals, _totals[1:]):
    expect_true(_b >= _a - 1e-6,
                name="total oil is non-decreasing as the gas cap is relaxed")

# Strict increase where the gas constraint genuinely binds (0.8 -> 1.0 -> 1.2).
expect_true(_totals[1] > _totals[0] + 1.0,
            name="relaxing gas 0.8 -> 1.0 strictly raises oil (constraint binds)")
expect_true(_totals[2] > _totals[1] + 1.0,
            name="relaxing gas 1.0 -> 1.2 strictly raises oil (constraint binds)")

# ── Relationship anchor 2: once slack, the answer is pinned at 2500 ──────
# For any gas cap at or above the slack threshold, oil is pipeline-limited.
for _G in [1.2, 1.5, 2.5, 5.0]:
    _rates, _tot = allocate_with_gas(MAX_OIL, GOR, PIPELINE_BPD, _G)
    expect(_tot, 2500.0, tol={"abs": 1.0},
           name=f"gas cap {_G} MMscf/d is slack -> oil pinned at pipeline 2500")

# ── Relationship anchor 3: feasibility holds for a FRESH binding cap ─────
# The gas-lean well (index 2, GOR 400) should be the LP's favorite: at a
# binding cap it stays at or near its 1500 max while gassier wells are choked.
_rb, _tb = allocate_with_gas(MAX_OIL, GOR, PIPELINE_BPD, 0.9)
_rb = np.asarray(_rb, float)
expect_true(float((_rb * GOR).sum() / 1e6) <= 0.9 + 1e-6,
            name="fresh binding cap 0.9: gas used within the cap")
expect_true(float(_rb.sum()) <= PIPELINE_BPD + 1e-6,
            name="fresh binding cap 0.9: liquid within the pipeline cap")
expect_true(_rb[2] >= _rb[0] - 1e-6 and _rb[2] >= _rb[1] - 1e-6,
            name="gas-lean well (GOR 400) is filled most when gas binds",
            hint="LP spends scarce gas on the lowest-GOR oil first.")

# ── Anti-hardcoding: total_oil really is sum(rates) for a fresh case ─────
_rc, _tc = allocate_with_gas(MAX_OIL, GOR, PIPELINE_BPD, 1.1)
expect(_tc, float(np.sum(_rc)), tol={"abs": 1e-6},
       name="returned total_oil equals sum of returned rates")
