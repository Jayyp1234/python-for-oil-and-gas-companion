import numpy as np

# Anchor values: Larionov passes through the origin and through ~1 at IGR=1.
expect(float(np.asarray(vshale_larionov(np.array([0.0])))[0]), 0.0,
       tol={"abs": 1e-9}, name="Larionov(IGR=0) = 0 (clean rock, no shale)")
expect(float(np.asarray(vshale_larionov(np.array([1.0])))[0]), 0.9956711823610809,
       tol={"abs": 5e-3}, name="Larionov(IGR=1) ~= 0.996 (full shale)")

# IGR clips into 0..1 regardless of GR magnitude.
expect(float(np.asarray(igr(np.array([10.0]), 40.0, 100.0))[0]), 0.0,
       tol={"abs": 1e-9}, name="IGR below clean clips to 0")
expect(float(np.asarray(igr(np.array([130.0]), 40.0, 100.0))[0]), 1.0,
       tol={"abs": 1e-9}, name="IGR above shale clips to 1")

# KEY relationship on OD-003: Larionov reads <= linear everywhere on the log.
expect_true(bool(np.all(vsh_larionov_log <= vsh_linear_log + 1e-9)),
            name="Larionov Vsh <= linear Vsh across the whole log",
            hint="Larionov bends the index down in the mid-range; it should never exceed the linear value.")
