# Boundary tests: 0.433 and 0.465 must classify as Normal (inclusive bounds).
g, c = pressure_gradient(4330, 10000)
expect(g, 0.433, tol={"abs": 1e-9}, name="exact 0.433 gradient")
expect(c, "Normal",
       name="0.433 classified as Normal (lower boundary inclusive)",
       hint="The Normal range is 0.433–0.465 *inclusive* on both ends.")

g, c = pressure_gradient(4650, 10000)
expect(g, 0.465, tol={"abs": 1e-9}, name="exact 0.465 gradient")
expect(c, "Normal", name="0.465 classified as Normal (upper boundary inclusive)")

# Just above the upper boundary must classify Overpressured.
_, c = pressure_gradient(4651, 10000)
expect(c, "Overpressured", name="0.4651 classified as Overpressured")

# Just below the lower boundary must classify Underpressured.
_, c = pressure_gradient(4329, 10000)
expect(c, "Underpressured", name="0.4329 classified as Underpressured")

# Return type must be a 2-tuple.
result = pressure_gradient(5000, 10000)
expect_true(isinstance(result, tuple) and len(result) == 2,
            name="returns a 2-tuple",
            hint="Return both values together: `return gradient, classification`.")
