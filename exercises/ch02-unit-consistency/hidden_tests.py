# Bad units must raise ValueError (not return a wrong number).
expect_raises(hydrostatic_psi, ValueError, 10, 10000, "sg", "ft",
              name="unknown mw_unit raises ValueError")
expect_raises(hydrostatic_psi, ValueError, 10, 10000, "ppg", "yards",
              name="unknown depth_unit raises ValueError",
              hint="Reject unrecognised unit strings instead of guessing.")

# Mixed-unit cases: ppg + m and kg/m3 + ft must both work.
mix1 = hydrostatic_psi(10.0, 3048, "ppg", "m")            # mud in ppg, depth in m
expect(mix1, 0.052 * 10.0 * (3048 / 0.3048), tol={"abs": 1e-6},
       name="ppg + m mixed units")

mix2 = hydrostatic_psi(1198.26, 10000, "kg/m3", "ft")     # mud in kg/m3, depth in ft
expect(mix2, 0.052 * (1198.26 / 119.826) * 10000, tol={"abs": 1e-3},
       name="kg/m3 + ft mixed units")

# Linearity check: doubling either input doubles the output.
base = hydrostatic_psi(10.0, 10000, "ppg", "ft")
double_mw = hydrostatic_psi(20.0, 10000, "ppg", "ft")
double_d = hydrostatic_psi(10.0, 20000, "ppg", "ft")
expect(double_mw, 2 * base, tol={"abs": 1e-6}, name="doubling MW doubles psi")
expect(double_d,  2 * base, tol={"abs": 1e-6}, name="doubling depth doubles psi")
