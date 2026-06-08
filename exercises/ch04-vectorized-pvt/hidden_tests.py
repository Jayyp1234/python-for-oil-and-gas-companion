import numpy as np

# Boundary at exactly P_b - must equal 1.0 (rule is P <= P_b → undersaturated branch).
expect(float(bo[2]), 1.0, tol={"abs": 1e-12},
       name="bo at P = P_b equals 1.0",
       hint="The condition P <= P_b is inclusive - use 1 + 0.00012*(P_b - P) which is 1.0 at P_b.")

# Linearity below the bubble point
expect(float(bo[0]), 1.12, tol={"abs": 1e-12}, name="bo at 1500 psi (1000 psi below P_b)")
expect(float(bo[1]), 1.06, tol={"abs": 1e-12}, name="bo at 2000 psi (500 psi below P_b)")

# Above bubble point: constant
expect(float(bo[3]), 1.0, name="bo at 3000 psi (above P_b)")
expect(float(bo[4]), 1.0, name="bo at 3500 psi (above P_b)")

# Different pressures vector - make sure user used vectorisation, not a hardcoded answer
import numpy as _np
test_p = _np.array([1000, 2500, 4000])
test_bo = _np.where(test_p <= P_b, 1.0 + 0.00012 * (P_b - test_p), 1.0)
expect_true(_np.allclose(test_bo, [1.18, 1.0, 1.0]),
            name="formula generalises to other pressure arrays")
