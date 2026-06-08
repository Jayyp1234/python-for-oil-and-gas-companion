import numpy as np

# The study returns the five headline keys an engineer reads out in review.
_required = {"ooip_stb", "r2", "drive", "rf", "withdrawal_rb"}
expect_true(_required <= set(study),
            name="study has ooip_stb, r2, drive, rf, withdrawal_rb")

# OOIP lands on the D-Block answer: 50 million STB.
expect(study["ooip_stb"], 50_000_000.0, tol={"rel": 0.01},
       name="OOIP ≈ 50,000,000 STB",
       hint="Slope of F vs (Eo + Efw) through the origin, dropping the t=0 row.")

# An essentially perfect Havlena-Odeh straight line.
expect_true(study["r2"] > 0.999,
            name="R^2 > 0.999 (clean straight line)",
            hint="A volumetric depletion reservoir falls on a near-perfect line.")

# No gas cap, no aquifer -> pure depletion drive (flat drive plot).
expect(study["drive"], "depletion",
       name="drive == 'depletion'",
       hint="F/(Eo + Efw) is flat across the producing steps -> no external energy.")

# Recovery factor so far = cumulative oil / OOIP (about 1.9% after this depletion).
expect(study["rf"], Np_stb[-1] / study["ooip_stb"], tol={"rel": 1e-9},
       name="rf = Np_last / ooip_stb")
expect_true(0.0 < study["rf"] < 0.05,
            name="RF is a small early-depletion fraction (< 5%)")

# Total underground withdrawal to date is the last F.
expect(study["withdrawal_rb"], 1_264_990.0, tol={"rel": 1e-4},
       name="withdrawal_rb = F[-1] ≈ 1,264,990 RB")
