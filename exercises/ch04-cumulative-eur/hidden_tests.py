import numpy as np

# Sanity bounds - answers should land in expected ballparks
expect_true(150_000 < float(cum_stb) < 220_000,
            name="cum_stb is plausible (~180,000 STB for these inputs)")
expect_true(0.001 < float(Di_per_day) < 0.01,
            name="Di_per_day is in the right magnitude (~5e-3)")
expect_true(50_000 < float(eur_stb) < 300_000,
            name="EUR lands in a sensible range")

# qi (recovered from intercept) should be in the same order as the first observed rate.
implied_qi = float(eur_stb) * float(Di_per_day) + 30
expect_true(800 < implied_qi < 1300,
            name="implied qi is consistent with observed first-month rate (~1000 bopd)")
