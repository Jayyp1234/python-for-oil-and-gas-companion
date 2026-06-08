import numpy as np

# campbell() drops t=0, so five producing surveys remain.
_np = np.asarray(np_array, float)
_r = np.asarray(f_over_et, float)
expect(len(_np), 5, name="np_array has 5 producing points (t=0 dropped)")
expect(len(_r), 5, name="f_over_et has 5 points")

# The producing Np values line up with surveys 2..6.
expect(float(_np[0]), 192666.0, tol={"abs": 1.0},
       name="first producing Np = 192,666 STB",
       hint="Skip the t=0 survey; the first kept point is the 3800 psi step.")
expect(float(_np[-1]), 954191.0, tol={"abs": 1.0},
       name="last producing Np = 954,191 STB")

# Mean of F/Et reads the OOIP straight off the y-axis: ~50 million STB.
_mean = float(np.mean(_r))
expect(_mean, 50_000_000.0, tol={"rel": 0.01},
       name="mean F/Et ≈ 50,000,000 STB (the OOIP)",
       hint="A pure-depletion reservoir has F = N·Et, so F/Et is the OOIP N.")

# Flatness test: the whole spread is a tiny fraction of the mean.
_spread = float(np.max(_r) - np.min(_r))
expect_true(_spread / _mean < 0.01,
            name="F/Et is flat - spread is under 1% of the mean",
            hint="A flat Campbell plot says the OOIP and depletion-drive "
                 "assumption are consistent; a rising trend would flag an "
                 "unmodelled aquifer or gas cap.")
