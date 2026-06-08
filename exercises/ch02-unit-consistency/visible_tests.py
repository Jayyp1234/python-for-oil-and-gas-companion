expect_true(callable(hydrostatic_psi), name="hydrostatic_psi is a function")

# Pure oilfield: 10.0 ppg × 10000 ft × 0.052 = 5200 psi.
a = hydrostatic_psi(10.0, 10000, "ppg", "ft")
expect(a, 5200.0, tol={"abs": 1e-6}, name="oilfield case → 5200 psi")

# Same well in SI units: round-trip should land within 1 psi.
b = hydrostatic_psi(1198.26, 3048, "kg/m3", "m")
expect_true(
    abs(a - b) < 1.0,
    name="SI inputs match oilfield inputs (within 1 psi)",
    hint="If the two diverge, your conversion factor for ppg ↔ kg/m³ or ft ↔ m is wrong.",
)
