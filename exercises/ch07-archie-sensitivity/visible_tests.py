import numpy as np

# archie_sw is vectorized and clips to [0, 1].
_sw = archie_sw(np.array([0.20, 0.25, 0.30]),
                np.array([35.0, 35.0, 35.0]),
                a=0.81, m=2.0, n=2.0, Rw=0.04)
expect_true(np.all((_sw >= 0.0) & (_sw <= 1.0)),
            name="archie_sw output stays within 0..1")

# PHIE <= 0.01 means no reservoir -> Sw pinned at 1.0 (fully wet).
_sw_tight = archie_sw(np.array([0.0, 0.005]),
                      np.array([10.0, 10.0]),
                      a=0.81, m=2.0, n=2.0, Rw=0.04)
expect(float(_sw_tight[0]), 1.0, tol={"abs": 1e-9},
       name="zero-porosity rows read as fully wet (Sw=1)")

# The base pay zone is an oil sand: mean Sw is low.
expect_true(sens["base"] < 0.30,
            name="base-case pay-zone Sw < 0.30 (oil zone)",
            hint="The 7400-7600 ft sand is the OIL PAY zone - expect low Sw.")

# Raising cementation exponent m and raising Rw both push Sw UP.
expect_true(sens["high_m"] > sens["base"],
            name="higher m raises Sw (less favourable)")
expect_true(sens["high_rw"] > sens["base"],
            name="higher Rw raises Sw (less favourable)")
