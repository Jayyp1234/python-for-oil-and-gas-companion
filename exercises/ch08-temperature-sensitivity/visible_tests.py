import numpy as np

# pb_by_temp covers every swept temperature, keyed by the temps themselves.
expect(sorted(pb_by_temp.keys()), list(range(100, 301, 20)),
       name="pb_by_temp has one entry per 20degF step from 100 to 300")

# Anchor: Pb at 100 degF for this fluid (Standing, API=30, gg=0.78, Rs=500).
expect(float(pb_by_temp[100]), 1996.51, tol={"abs": 0.1},
       name="Pb(100 degF) matches Standing reference (~1997 psia)")

# Bubble point climbs with temperature: the 300 degF value beats 100 degF.
expect_true(pb_by_temp[300] > pb_by_temp[100],
            name="Pb(300 degF) > Pb(100 degF)",
            hint="Standing's 10**(0.00091*T) term grows with temperature.")

# Strictly increasing across every consecutive step.
_t = sorted(pb_by_temp.keys())
expect_true(all(pb_by_temp[_t[i + 1]] > pb_by_temp[_t[i]]
                for i in range(len(_t) - 1)),
            name="Pb strictly increases with temperature",
            hint="Hotter oil holds less gas, so it needs a higher Pb.")
