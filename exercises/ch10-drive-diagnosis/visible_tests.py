# ── Shape: one F/Et ratio per produced step (t=0 dropped) ────────────────
expect(len(ratios), len(P_psi) - 1,
       name="ratios has one value per step after t=0",
       hint="Skip the first row - at initial conditions Et == 0.")

# ── The drive diagnosis itself ───────────────────────────────────────────
expect(label, "depletion",
       name="OD-014 reads as a depletion drive",
       hint="A flat F/Et (CoV < 0.02) means no aquifer and no gas cap.")

# ── F/Et is essentially flat: coefficient of variation is tiny ───────────
_cov = float(ratios.std() / ratios.mean())
expect_true(_cov < 0.02,
            name="F/Et is flat (std/mean < 0.02)",
            hint="Pure depletion pins F/Et at the OOIP step after step.")

# ── ...and that flat level IS the OOIP, ~= 50 million STB ─────────────────
expect(float(ratios.mean()), 50_000_000.0, tol={"rel": 0.01},
       name="mean F/Et lands on the OOIP (~50,000,000 STB)",
       hint="Rearranged MBE with no external drive: F / Et = N.")

# ── Every individual step sits on that same ~50e6 line ───────────────────
expect_true(bool((abs(ratios - 50_000_000.0) < 0.01 * 50_000_000.0).all()),
            name="every F/Et step is within 1% of 50,000,000 STB")
