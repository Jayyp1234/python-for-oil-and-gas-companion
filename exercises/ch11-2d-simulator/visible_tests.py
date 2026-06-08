import numpy as np

# solve_2d exists and returns a 2D field of the right shape.
expect_true(callable(solve_2d), name="solve_2d is a function")
expect_true(hasattr(P, "shape") and P.ndim == 2, name="solve_2d returns a 2D array")
expect(P.shape, (NY, NX), name="field shape is (ny, nx) = (20, 20)")

# The implicit system is N x N with N = nx*ny. A 20x20 grid -> 400 unknowns.
expect(int(P.size), NX * NY, name="field has nx*ny = 400 cells (matrix is 400x400)")

# Smooth, finite field - a correct steady solve has no NaN/inf.
expect_true(bool(np.all(np.isfinite(P))), name="pressure field is finite (no NaN)")

# Pressure is HIGHEST at the injector corner (0,0) and LOWEST at the producer
# corner (nx-1, ny-1) - the whole point of pinning BHPs high and low.
_imax = np.unravel_index(int(np.argmax(P)), P.shape)
_imin = np.unravel_index(int(np.argmin(P)), P.shape)
expect(_imax, (0, 0), name="pressure is highest at the injector corner (0,0)",
       hint="The injector is held at the high BHP p_inj_psi.")
expect(_imin, (NY - 1, NX - 1),
       name="pressure is lowest at the producer corner (nx-1, ny-1)",
       hint="The producer is held at the low BHP p_prod_psi.")

# The injector corner sits below its BHP and the producer corner above its BHP
# (the cell pressure is not the wellbore pressure - there is a Peaceman drop),
# but the field must stay strictly between the two controls everywhere.
expect_true(float(P.max()) < P_INJ_PSI and float(P.min()) > P_PROD_PSI,
            name="field lies strictly between producer and injector BHP",
            hint="Cell pressure differs from BHP by the Peaceman well drop.")

# By symmetry of the square homogeneous quarter-five-spot, P[i,j] == P[j,i].
expect(P, P.T, tol={"rel": 1e-6, "abs": 1e-6},
       name="field is symmetric across the main diagonal (P[i,j] == P[j,i])",
       hint="Swapping x and y maps injector->injector and producer->producer.")
