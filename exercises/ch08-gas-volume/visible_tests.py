# Bg uses temperature in deg R: closed-form check on a clean input.
# Z=0.9, T_F=140 (-> 600 R), P=3000  ->  0.02829 * 0.9 * 600 / 3000 = 0.0050922
_bg_known = bg_rcf_scf(0.9, 140.0, 3000.0)
expect(_bg_known, 0.02829 * 0.9 * 600.0 / 3000.0, tol={"abs": 1e-9},
       name="bg_rcf_scf matches the closed-form Bg")

# reservoir_volume_rcf is just gas_scf * bg.
expect(reservoir_volume_rcf(1.0e6, 0.004), 4000.0, tol={"abs": 1e-6},
       name="reservoir_volume_rcf = gas_scf * bg")

# analyze returns the three keys for the initial pool.
expect_true(set(initial.keys()) == {"z", "bg", "res_volume_rcf"},
            name="analyze returns z / bg / res_volume_rcf")

# Real gas at 4500 psia is compressed below ideal: Z dips under 1.
expect_true(0.90 < initial["z"] < 1.0,
            name="initial Z dips below 1 (real-gas compression)",
            hint="At ~4500 psia / 220 F the DAK Z-factor is just under 1.")

# As pressure drops the gas expands: depleted Bg is larger.
expect_true(depleted["bg"] > initial["bg"],
            name="lower pressure -> larger Bg (gas expanded)")

# So the expansion ratio exceeds 1.
expect_true(expansion_ratio > 1.0,
            name="expansion_ratio > 1 (gas swells on drawdown)")
