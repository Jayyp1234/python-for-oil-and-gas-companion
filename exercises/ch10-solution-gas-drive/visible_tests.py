# below_pb_terms returns two arrays of the right length.
expect_true(F_full is not None and Eo is not None,
            name="F_full and Eo were computed")
expect(len(F_full), 3, name="F_full has one value per pressure step")
expect(len(Eo), 3, name="Eo has one value per pressure step")

# At the bubble point (2800 psi) Rp = Rs = 600, so the gas term cancels:
# the full underground withdrawal equals the naive Np*Bo there.
expect(F_full[0], 1_100_000.0 * 1.330, tol={"rel": 1e-9},
       name="F_full at Pb = Np*Bo (gas term cancels, Rp=Rs)",
       hint="At 2800 psi Rp - Rs = 0, so (Rp - Rs)*Bg drops out of F.")
expect(F_gap[0], 0.0, tol={"abs": 1e-6},
       name="F_gap = 0 at the bubble point")

# Below Pb the produced/liberated gas opens a real gap between full and naive F.
expect(F_gap[1], 171_600.0, tol={"rel": 1e-6},
       name="F_gap = 171,600 RB at 2600 psi",
       hint="gap = Np * (Rp - Rs) * Bg = 1.3e6 * (650-540) * 0.00120.")
expect(F_gap[2], 540_000.0, tol={"rel": 1e-6},
       name="F_gap = 540,000 RB at 2400 psi")

# The full F always meets or exceeds the naive F (you never withdraw less).
expect_true(bool((F_full >= F_naive - 1e-6).all()),
            name="F_full >= F_naive at every step")

# Eo includes the liberated-gas term and grows once Rs drops below Rsi.
expect(Eo[2], (1.290 - 1.31000) + (600.0 - 480.0) * 0.00150, tol={"rel": 1e-9},
       name="Eo at 2400 psi = (Bo-Boi) + (Rsi-Rs)*Bg",
       hint="(1.290-1.310) + (600-480)*0.00150 = -0.020 + 0.180 = 0.160.")
expect_true(bool((Eo > 0).all()),
            name="every Eo is positive")
expect_true(Eo[0] < Eo[1] < Eo[2],
            name="Eo rises as more gas comes out of solution")

# Every full underground withdrawal is positive.
expect_true(bool((F_full > 0).all()),
            name="every F_full is positive")
