# dehydration exists and returns the three pieces in a dict.
expect_true(callable(dehydration), name="dehydration is a function")
expect_true(isinstance(dh, dict) and {"W_in", "W_out", "W_removed"} <= set(dh),
            name="dehydration returns a dict with W_in / W_out / W_removed",
            hint="Return {'W_in': ..., 'W_out': ..., 'W_removed': ...}.")

# ── Inlet saturation: McKetta-Wehe sweet-gas magnitude ──────────────────
# A 0.65-gravity sweet gas at 100 F / 1000 psia holds ~57 lb water/MMscf.
expect(w_in, 57.39, tol={"abs": 0.5},
       name="inlet water content ~ 57.4 lb/MMscf at 100 F / 1000 psia",
       hint="W_in = water_content(T_inlet_F, P_psia).")

# ── Residual water at the dew-point spec ────────────────────────────────
# Dried to a -10 F dew point (same 1000 psia) only ~3 lb/MMscf remains.
expect(w_out, 3.14, tol={"abs": 0.2},
       name="residual water ~ 3.1 lb/MMscf at the -10 F dew-point spec",
       hint="W_out = water_content(T_dewpoint_F, P_psia), same pressure.")

# ── Contactor duty ──────────────────────────────────────────────────────
expect(w_removed, 54.25, tol={"abs": 0.5},
       name="water removed ~ 54.2 lb/MMscf (contactor duty)",
       hint="W_removed = W_in - W_out.")

# ── Physical ordering ───────────────────────────────────────────────────
expect_true(w_in > w_out > 0,
            name="inlet > residual > 0 (drying the gas lowers its water load)")
expect_true(w_removed > 0,
            name="water removed is positive (dew point is far below inlet temp)")
