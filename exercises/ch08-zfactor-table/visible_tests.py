import numpy as np

# The grid is 12 pressures x 3 temperatures = 36 points.
expect(len(z_grid), 36, name="z_grid has 12 x 3 = 36 (P,T) entries")

# Every Z must sit in a physically sane band for this lean gas.
_zs = list(z_grid.values())
expect_true(all(0.6 <= z <= 1.2 for z in _zs),
            name="every Z lands in the sane 0.6..1.2 band",
            hint="DAK Z for a 0.65-gravity gas dips to ~0.85 and tops out near 1.1.")

# At low pressure the gas is nearly ideal: Z(500 psia) sits just under 1.
expect(z_grid[(500, 200)], 0.9627, tol={"abs": 1e-3},
       name="Z at 500 psia, 200 F is near-ideal (~0.96)")

# Mid-pressure dip: Z(2000) should be BELOW Z(500) on the same row.
expect_true(z_grid[(2000, 200)] < z_grid[(500, 200)],
            name="Z dips below its low-pressure value through mid pressures")

# The most non-ideal corner is reported as a (P, T, Z) triple.
expect_true(isinstance(worst, tuple) and len(worst) == 3,
            name="worst is a (P, T, Z) tuple")

# That corner lives on the coldest (most non-ideal) row, 150 F.
expect(worst[1], 150, name="worst-case corner is on the 150 F row")
