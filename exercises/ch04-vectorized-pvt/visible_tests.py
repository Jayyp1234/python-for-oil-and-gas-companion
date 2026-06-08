import numpy as np

expect_true(isinstance(bo, np.ndarray), name="bo is a NumPy array",
            hint="Use np.where(...) so the whole calculation runs as one vector op.")
expect(bo.shape, (5,), name="bo has the same length as pressures")

expected = np.array([1.12, 1.06, 1.00, 1.00, 1.00])
expect_true(np.allclose(bo, expected, atol=1e-9),
            name="bo matches the reference values [1.12, 1.06, 1.00, 1.00, 1.00]",
            hint="Below P_b: 1 + 0.00012*(P_b - P). Above P_b: 1.0.")
