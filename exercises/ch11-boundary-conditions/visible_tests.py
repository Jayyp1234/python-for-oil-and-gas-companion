import numpy as np

# The function exists and both results are 2-tuples.
expect_true(callable(run_bc), name="run_bc is a function")
expect_true(isinstance(sealed, tuple) and len(sealed) == 2,
            name="sealed is a (Pavg, Pbnd) tuple")
expect_true(isinstance(supported, tuple) and len(supported) == 2,
            name="supported is a (Pavg, Pbnd) tuple")

_Pi = make_reservoir().Pi  # 4000 psi

# ── Headline physics: the aquifer supports pressure ──────────────────────
# With the constant-pressure boundary the reservoir depletes LESS, so its
# final average pressure is HIGHER than the sealed (no-flow) case.
expect_true(supported[0] > sealed[0],
            name="aquifer keeps Pavg higher than the sealed case (pressure support)",
            hint="A constant-P boundary feeds fluid in; the sealed tank can only deplete.")

# The aquifer boundary cell stays right at the initial pressure Pi (~4000 psi).
expect(supported[1], _Pi, tol={"rel": 0.01},
       name="aquifer boundary cell stays ~Pi (4000 psi)",
       hint="The high-PI BHP well at the last cell is pinned to sim.Pi.")

# The sealed reservoir actually drew down well below Pi (it depleted).
expect_true(sealed[0] < _Pi - 500.0,
            name="sealed reservoir depleted well below Pi",
            hint="No boundary support: producer OD-021 just bleeds the tank down.")

# ── Reference magnitudes (psi) for OML 58, 720 days at dt=10 d ────────────
expect(sealed[0], 2059.456, tol={"rel": 0.01}, name="sealed Pavg ~ 2059 psi")
expect(sealed[1], 2110.545, tol={"rel": 0.01}, name="sealed boundary-cell P ~ 2111 psi")
expect(supported[0], 3828.999, tol={"rel": 0.01}, name="aquifer Pavg ~ 3829 psi")
expect(supported[1], 3979.259, tol={"rel": 0.01}, name="aquifer boundary-cell P ~ 3979 psi")
