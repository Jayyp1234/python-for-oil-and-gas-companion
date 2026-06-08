import numpy as np

# --- Fresh random shaly interval: Simandoux must equal the quadratic root ---
rng = np.random.default_rng(2024)
phie_f = rng.uniform(0.08, 0.30, 200)
rt_f   = rng.uniform(2.0, 80.0, 200)
vsh_f  = rng.uniform(0.05, 0.45, 200)
a_f, m_f, Rw_f, Rsh_f = 0.62, 2.0, 0.05, 1.8

sw_s = simandoux_sw(phie_f, rt_f, vsh_f, a_f, m_f, Rw_f, Rsh_f)
Acoef = phie_f ** m_f / (a_f * Rw_f)
Bcoef = vsh_f / Rsh_f
root = (-Bcoef + np.sqrt(Bcoef ** 2 + 4.0 * Acoef / rt_f)) / (2.0 * Acoef)
expect_true(np.allclose(sw_s, np.clip(root, 0.0, 1.0), atol=1e-9),
            name="Simandoux matches independent quadratic root (fresh inputs)")

# --- Fresh Archie recompute (n=2) -------------------------------------------
sw_a = archie_sw(phie_f, rt_f, a_f, m_f, Rw_f)
expect_true(np.allclose(sw_a, np.clip(np.sqrt((a_f * Rw_f) / (phie_f ** m_f * rt_f)),
                                      0.0, 1.0), atol=1e-9),
            name="Archie matches sqrt((a*Rw)/(phie^m*rt)) (fresh inputs)")

# --- KEY relationship (anchored, fresh): shaly sand => Simandoux <= Archie --
# The +B*Sw conductivity term Archie omits can only pull Sw down.
expect_true(bool(np.all(sw_s <= sw_a + 1e-12)),
            name="Vsh>0: Simandoux Sw never exceeds Archie Sw")
# And the gap is real, not a rounding tie, somewhere in the interval.
expect_true(bool(np.any(sw_a - sw_s > 1e-3)),
            name="the Archie-Simandoux gap is materially positive")

# --- KEY limit: clean sand (Vsh -> 0) => the two converge -------------------
phie_c = np.array([0.10, 0.18, 0.27])
rt_c   = np.array([5.0, 20.0, 60.0])
sw_s_clean = simandoux_sw(phie_c, rt_c, np.zeros_like(phie_c), 0.81, 2.0, 0.04, 2.0)
sw_a_clean = archie_sw(phie_c, rt_c, 0.81, 2.0, 0.04)
expect_true(np.allclose(sw_s_clean, sw_a_clean, atol=1e-9),
            name="clean sand (Vsh=0): Simandoux coincides with Archie")

# --- Monotonic shale effect: more shale -> lower Simandoux Sw ---------------
# Hold phie/rt fixed, raise Vsh; the second saturation must be the lower one.
sw_low  = simandoux_sw(np.array([0.22]), np.array([25.0]), np.array([0.10]),
                       0.81, 2.0, 0.04, 2.0)
sw_high = simandoux_sw(np.array([0.22]), np.array([25.0]), np.array([0.40]),
                       0.81, 2.0, 0.04, 2.0)
expect_true(float(sw_high[0]) < float(sw_low[0]),
            name="more shale lowers Simandoux Sw (Vsh 0.40 < Vsh 0.10)")

# --- Clipping: tiny porosity / low Rt must not exceed 1.0 -------------------
sw_clip = simandoux_sw(np.array([0.02]), np.array([1.0]), np.array([0.30]),
                       0.81, 2.0, 0.04, 2.0)
expect_true(float(sw_clip[0]) <= 1.0,
            name="Simandoux Sw is clipped at 1.0")
expect(float(archie_sw(np.array([0.02]), np.array([1.0]), 0.81, 2.0, 0.04)[0]),
       1.0, tol={"abs": 1e-12}, name="Archie Sw clipped at 1.0 for low phie/Rt")

# --- Pay-zone dict: definitional recompute over the OIL PAY sand ------------
res = pay_zone(logs, GR_CLEAN, GR_SHALE, A, M, RW, RSH)
sand = logs[(logs["DEPTH"] >= 7400.0) & (logs["DEPTH"] < 7600.0)]
vsh_z = np.clip((sand["GR"].to_numpy() - GR_CLEAN) / (GR_SHALE - GR_CLEAN), 0.0, 1.0)
phid_z = np.clip((2.65 - sand["RHOB"].to_numpy()) / (2.65 - 1.0), 0.0, 0.45)
phie_z = np.clip((phid_z + sand["NPHI"].to_numpy()) / 2.0 * (1.0 - vsh_z), 0.0, 0.40)
rt_z = sand["RT"].to_numpy()
exp_a = float(np.mean(np.clip(np.sqrt((A * RW) / (phie_z ** M * rt_z)), 0.0, 1.0)))
Az = phie_z ** M / (A * RW)
Bz = vsh_z / RSH
exp_s = float(np.mean(np.clip((-Bz + np.sqrt(Bz ** 2 + 4.0 * Az / rt_z)) / (2.0 * Az),
                              0.0, 1.0)))
expect(res["vsh_mean"], float(np.mean(vsh_z)), tol={"abs": 1e-9},
       name="vsh_mean recomputed over OIL PAY sand")
expect(res["sw_archie_mean"], exp_a, tol={"abs": 1e-9},
       name="sw_archie_mean recomputed over OIL PAY sand")
expect(res["sw_simandoux_mean"], exp_s, tol={"abs": 1e-9},
       name="sw_simandoux_mean recomputed over OIL PAY sand")
expect_true(res["sw_simandoux_mean"] <= res["sw_archie_mean"],
            name="pay-zone Simandoux mean <= Archie mean")
