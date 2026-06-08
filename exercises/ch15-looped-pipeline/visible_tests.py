import numpy as np

# loop_design exists and the unpacked outputs are present.
expect_true(callable(loop_design), name="loop_design is a function")
expect_true(ld is not None and isinstance(ld, dict),
            name="loop_design returns a dict",
            hint="Return {'q_loop': ..., 'D_loop': ..., 'D_single': ...}.")

# ── The loop only has to add the deficit ─────────────────────────────────
# 180 MMscf/d demand minus 120 MMscf/d existing = 60 MMscf/d for the loop.
expect(q_loop, 60.0, tol={"abs": 1e-6},
       name="loop capacity is the demand deficit (180 - 120 = 60 MMscf/d)",
       hint="q_loop = q_demand - q_existing.")

# ── Loop diameter from the D**(8/3) scaling ──────────────────────────────
# D_loop = 20 * (60/120)**(3/8) = 15.42 in.
expect(d_loop, 15.4221, tol={"abs": 0.05},
       name="loop diameter ~ 15.42 in for the 60 MMscf/d top-up",
       hint="D_loop = D_existing * (q_loop / q_existing)**(3/8).")

# ── Single full-replacement diameter ─────────────────────────────────────
# D_single = 20 * (180/120)**(3/8) = 23.28 in.
expect(d_single, 23.2844, tol={"abs": 0.05},
       name="single-pipe replacement diameter ~ 23.28 in for full 180 MMscf/d",
       hint="D_single = D_existing * (q_demand / q_existing)**(3/8).")

# ── Sanity on the geometry ───────────────────────────────────────────────
# A loop only topping up the deficit is SMALLER than the existing line; the
# lone replacement must beat the existing line outright.
expect_true(d_loop < D_EXISTING,
            name="the loop is smaller than the existing 20-in line (it only adds the deficit)")
expect_true(d_single > D_EXISTING,
            name="the single replacement is larger than the existing 20-in line")
