import numpy as np

# field_development exists and the unpacked outputs are present.
expect_true(callable(field_development), name="field_development is a function")
expect_true(fd is not None and isinstance(fd, dict),
            name="field_development returns a dict",
            hint="Return dict(n_wells=..., plateau_years=..., D_transmission=..., station=..., total_hp=...).")

# ── Well count: ceil(200 / 25) = 8 (exact integer, no tol) ───────────────
expect(n_wells, 8,
       name="8 wells hold the 200 MMscf/d plateau (ceil(200/25))",
       hint="n_wells = math.ceil(plateau_mmscfd / per_well_mmscfd); round UP.")
expect_true(isinstance(n_wells, int),
            name="n_wells is an integer",
            hint="math.ceil returns an int.")

# ── Plateau life: 400000 MMscf / 200 / 365 ~ 5.48 yr ─────────────────────
expect(plateau_years, 5.479452, tol={"abs": 0.1},
       name="plateau life ~ 5.48 yr (0.80*500*1000 MMscf at 200 MMscf/d)",
       hint="plateau_years = recovery_factor*reserves_bscf*1000 / plateau / 365.")

# ── Volume conservation: years*365*plateau == recoverable gas ────────────
expect(plateau_years * 365 * 200.0, 0.80 * 500.0 * 1000.0, tol={"rel": 1e-3},
       name="plateau_years*365*plateau == recoverable gas (400000 MMscf)",
       hint="Plateau life is just volume conservation -- no rounding fudge.")

# ── Transmission diameter is a real candidate that delivers the plateau ──
expect_true(d_transmission in [24, 30, 36, 42, 48],
            name="D_transmission is one of the standard line sizes",
            hint="Pick from DIAMETERS = [24, 30, 36, 42, 48].")
expect_true(d_transmission >= 24,
            name="D_transmission is at least 24 in (a 200-km transmission duty)")
expect(d_transmission, 24,
       name="smallest Weymouth-adequate line at P_in=1200, P_out=800 is 24 in",
       hint="A 24-in line carries ~301 MMscf/d here, already above the 200 plateau.")

# ── Compression horsepower is positive and O(1e4) hp ─────────────────────
expect_true(total_hp > 0,
            name="compression total_hp is positive")
expect(total_hp, 7767.0, tol={"abs": 5.0},
       name="station total_hp ~ 7767 hp (boost 600 -> 1200 psia at 200 MMscf/d)",
       hint="station = compression_power(plateau, P_suction, P_in, T_F, Z, gamma).")
expect_true(1e3 < total_hp < 1e5,
            name="total_hp is field-realistic O(1e4) hp, not a unit-bug magnitude")
