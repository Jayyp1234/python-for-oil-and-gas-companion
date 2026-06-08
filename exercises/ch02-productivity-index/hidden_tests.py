# Reversed-flow guard: must raise ValueError, not return.
expect_raises(productivity_index, ValueError, 1000, 3000, 3000,
              name="P_wf == P_e raises ValueError")
expect_raises(productivity_index, ValueError, 1000, 3000, 3500,
              name="P_wf > P_e raises ValueError",
              hint="Reversed flow is non-physical - guard the function with a ValueError.")

# Return type is a 2-tuple of numbers.
result = productivity_index(500, 4000, 2000)
expect_true(isinstance(result, tuple) and len(result) == 2,
            name="returns a 2-tuple")
J, aof = result
expect_true(isinstance(J, (int, float)) and isinstance(aof, (int, float)),
            name="both elements are numeric")

# AOF must equal J * P_e for any valid input.
J2, aof2 = productivity_index(2200, 6000, 4500)
expect(aof2, J2 * 6000, tol={"abs": 1e-9}, name="AOF = J * P_e (second case)")
