expect_true(callable(pressure_gradient), name="pressure_gradient is a function")

# (a) 4200 psi @ 10000 ft → 0.420 psi/ft → Underpressured
g, c = pressure_gradient(4200, 10000)
expect(g, 0.42, tol={"abs": 1e-9}, name="case (a) gradient")
expect(c, "Underpressured", name="case (a) classification")

# (b) 6800 psi @ 11500 ft → ~0.591 psi/ft → Overpressured
g, c = pressure_gradient(6800, 11500)
expect(g, 6800 / 11500, tol={"abs": 1e-9}, name="case (b) gradient")
expect(c, "Overpressured", name="case (b) classification")

# (c) 1600 psi @ 5000 ft → 0.320 psi/ft → Underpressured
g, c = pressure_gradient(1600, 5000)
expect(g, 0.32, tol={"abs": 1e-9}, name="case (c) gradient")
expect(c, "Underpressured", name="case (c) classification")
