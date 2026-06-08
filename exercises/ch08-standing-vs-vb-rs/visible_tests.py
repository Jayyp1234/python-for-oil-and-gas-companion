import numpy as np

# rs_from_standing_pb round-trips through standing_bubble_point.
_rs = rs_from_standing_pb(2500.0, gamma_g, T_F, API)
expect(standing_bubble_point(_rs, gamma_g, T_F, API), 2500.0,
       tol={"abs": 1e-4},
       name="rs_from_standing_pb round-trips to its input pressure")

# The table has one entry per pressure, each with both predictions.
expect(set(table.keys()), set(PRESSURES),
       name="table is keyed by every pressure")
expect_true(all({"rs_vb", "rs_standing"} <= set(table[P]) for P in PRESSURES),
            name="each entry has rs_vb and rs_standing")

# Both Rs predictions are positive at every pressure.
expect_true(all(table[P]["rs_vb"] > 0 and table[P]["rs_standing"] > 0
                for P in PRESSURES),
            name="all Rs predictions are positive")

# Both predictions rise with pressure (more P -> more gas in solution).
_vb = [table[P]["rs_vb"] for P in PRESSURES]
_st = [table[P]["rs_standing"] for P in PRESSURES]
expect_true(all(b > a for a, b in zip(_vb, _vb[1:])),
            name="Vasquez-Beggs Rs increases with pressure")
expect_true(all(b > a for a, b in zip(_st, _st[1:])),
            name="Standing-inverse Rs increases with pressure",
            hint="Higher pressure forces more gas into solution.")
