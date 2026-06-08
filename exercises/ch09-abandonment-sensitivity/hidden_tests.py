import numpy as np


# ── EUR strictly DECREASES as the abandonment rate increases ─────────────
# Q_AB_LIST is in ascending-rate order, so the EURs must be strictly
# descending. This is the core physical relationship: raising the economic
# limit strands barrels.
_eurs_in_order = [eur_table[q] for q in Q_AB_LIST]
expect_true(all(b < a for a, b in zip(_eurs_in_order, _eurs_in_order[1:])),
            name="EUR strictly decreases as q_abandon increases",
            hint="Higher abandonment rate -> well shut in sooner -> less EUR.")

# ── Independent recompute of one row (defeats a hardcoded table) ─────────
# eur_hyperbolic returns bopd*months; the booked EUR is in bbl after the
# DAYS_PER_MONTH (30.44) conversion.
_eur10_ref = float(eur_hyperbolic(QI_BOPD, DI_PER_MONTH, B_FACTOR, 10.0)) * DAYS_PER_MONTH
expect(eur_table[10.0], _eur10_ref, tol={"rel": 0.02},
       name="EUR at q_abandon=10 bopd matches independent eur_hyperbolic recompute")

# ── Call on a FRESH well + abandonment schedule (defeats hardcoding) ─────
# Well OD-027: different qi/Di/b and a different set of abandonment rates.
_qi_f, _di_f, _b_f = 2400.0, 0.22, 0.45
_q_ab_fresh = [8.0, 15.0, 40.0, 90.0]
_fresh = eur_vs_abandonment(_qi_f, _di_f, _b_f, _q_ab_fresh)

expect(len(_fresh), len(_q_ab_fresh),
       name="fresh-well table has one entry per abandonment rate")
expect_true(set(_fresh) == set(_q_ab_fresh),
            name="fresh-well keys are exactly the fresh abandonment rates")

for _q in _q_ab_fresh:
    _ref = float(eur_hyperbolic(_qi_f, _di_f, _b_f, _q)) * DAYS_PER_MONTH
    expect(_fresh[_q], _ref, tol={"rel": 0.02},
           name=f"fresh well q_abandon={_q:.0f}: EUR matches eur_hyperbolic * DAYS_PER_MONTH")

# Same monotonic ordering must hold on the fresh well.
_fresh_in_order = [_fresh[q] for q in _q_ab_fresh]
expect_true(all(b < a for a, b in zip(_fresh_in_order, _fresh_in_order[1:])),
            name="fresh well: EUR strictly decreases as q_abandon increases",
            hint="Lower economic limit -> longer life -> more reserves.")

# ── Anchored physical relationship ───────────────────────────────────────
# The conservative (high economic limit) case must book strictly less than
# the optimistic (low economic limit) case on both wells.
expect_true(eur_table[5.0] > eur_table[100.0],
            name="base well: EUR(5 bopd) > EUR(100 bopd)")
expect_true(_fresh[8.0] > _fresh[90.0],
            name="fresh well: EUR(8 bopd) > EUR(90 bopd)")
