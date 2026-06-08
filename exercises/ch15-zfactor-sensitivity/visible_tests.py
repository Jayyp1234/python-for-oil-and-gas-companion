import numpy as np

# z_curve exists and z_sg65 is the 5-element array for the 0.65 gas.
expect_true(callable(z_curve), name="z_curve is a function")
expect_true(z_sg65 is not None and len(z_sg65) == 5,
            name="z_sg65 has one Z per pressure (5 elements)",
            hint="Return a numpy array of z_factor_DAK values, one per pressure.")

# ── Element-by-element DAK anchors for the 0.65 gas at 200 deg F ──────────
# Real Standing-Katz / DAK values at 1k / 3k / 5k / 8k / 10k psia.
_expected_sg65 = [0.9317, 0.9048, 1.0064, 1.2408, 1.4112]
for i, _z in enumerate(_expected_sg65):
    expect(float(z_sg65[i]), _z, tol={"rel": 1e-3},
           name=f"z_sg65[{i}] matches the DAK chart at {int(PRESSURES[i])} psia",
           hint="Tpr = (T_F + 459.67)/Tpc and Ppr = P/Ppc feed z_factor_DAK.")

# ── The classic Z dip: deepest point for the heavy 0.85 gas ──────────────
expect(min_z_sg85, 0.8210, tol={"abs": 0.005},
       name="min_z_sg85 ~ 0.821 (bottom of the Z dip for the 0.85 gas)",
       hint="Sweep np.arange(100, 10001, 100) for sg=0.85 and take np.min.")

# ── Physical band: every Z is positive and inside the realistic 0.3–1.6 box ─
_z = np.asarray(z_sg65, dtype=float)
expect_true(np.all(_z > 0.0),
            name="all Z values are positive")
expect_true(np.all((_z >= 0.3) & (_z <= 1.6)),
            name="all Z values sit in the physical 0.3–1.6 band",
            hint="DAK Z for these conditions never leaves roughly 0.8–1.5.")
