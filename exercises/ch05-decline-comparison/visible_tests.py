import numpy as np

t_arr = np.asarray(t, dtype=float)
expect(len(t_arr), 37, name="t has 37 monthly points (0..36 inclusive)")
expect(float(t_arr[0]), 0.0, tol={"abs": 1e-9}, name="t starts at 0")
expect(float(t_arr[-1]), 36.0, tol={"abs": 1e-9}, name="t ends at 36")

# Initial rates: all three start at qi=1000
expect(float(np.asarray(q_gentle)[0]),     1000.0, tol={"abs": 1e-6}, name="q_gentle(0) = 1000")
expect(float(np.asarray(q_moderate)[0]),   1000.0, tol={"abs": 1e-6}, name="q_moderate(0) = 1000")
expect(float(np.asarray(q_aggressive)[0]), 1000.0, tol={"abs": 1e-6}, name="q_aggressive(0) = 1000")

# Reference values at t=12 months
expect(float(np.asarray(q_gentle)[12]),     1000 * np.exp(-0.02 * 12), tol={"rel": 1e-9},
       name="q_gentle(12) matches qi·exp(-0.02·12)")
expect(float(np.asarray(q_moderate)[12]),   1000 * np.exp(-0.05 * 12), tol={"rel": 1e-9},
       name="q_moderate(12) matches qi·exp(-0.05·12)")
expect(float(np.asarray(q_aggressive)[12]), 1000 * np.exp(-0.10 * 12), tol={"rel": 1e-9},
       name="q_aggressive(12) matches qi·exp(-0.10·12)")
