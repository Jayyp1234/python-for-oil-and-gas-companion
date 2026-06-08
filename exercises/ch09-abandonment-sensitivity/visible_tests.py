# One entry per abandonment rate, keyed exactly by the input rates.
expect(len(eur_table), len(Q_AB_LIST),
       name="eur_table has one entry per abandonment rate")
expect_true(set(eur_table) == set(Q_AB_LIST),
            name="eur_table keys are exactly the abandonment rates in Q_AB_LIST")
expect_true(all(eur_table[q] > 0.0 for q in Q_AB_LIST),
            name="every EUR is positive")

# Spot-check one row against eur_hyperbolic for the OD-014 fit.
# eur_hyperbolic returns bopd*months; the reported EUR is in bbl after the
# DAYS_PER_MONTH (30.44) day/month conversion.
_eur20 = float(eur_hyperbolic(QI_BOPD, DI_PER_MONTH, B_FACTOR, 20.0)) * DAYS_PER_MONTH
expect(eur_table[20.0], _eur20, tol={"rel": 0.02},
       name="EUR at q_abandon=20 bopd matches eur_hyperbolic * DAYS_PER_MONTH")

# The headline anchor: dropping the economic limit from 100 -> 5 bopd
# books materially more reserves.
expect_true(eur_table[5.0] > eur_table[100.0],
            name="EUR(5 bopd) > EUR(100 bopd)",
            hint="A lower abandonment rate keeps the well alive longer, so more "
                 "oil is swept into the EUR.")
