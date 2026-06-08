import numpy as np

# staged_hp exists and the comparison list was built.
expect_true(callable(staged_hp), name="staged_hp is a function")
expect_true(hp_by_stage is not None and len(hp_by_stage) == 4,
            name="hp_by_stage has one HP value per stage count [1,2,3,4]",
            hint="hp_by_stage = [staged_hp(R, n, Q, ...)['hp_per_mmscfd'] for n in [1,2,3,4]].")
expect_true(all(h > 0 for h in hp_by_stage),
            name="every horsepower value is positive")

# ── Magnitude anchors at R=20, T_suction=80F, Z=0.95 ─────────────────────
# Splitting the 20:1 ratio across more stages lowers the HP/MMscf/d.
expect(hp_by_stage[0], 226.759, tol={"rel": 5e-3},
       name="1 stage ~ 226.8 HP per MMscf/d",
       hint="r_per_stage = 20, n_stages = 1.")
expect(hp_by_stage[1], 189.938, tol={"rel": 5e-3},
       name="2 stages ~ 189.9 HP per MMscf/d",
       hint="r_per_stage = 20**(1/2) ~ 4.47.")
expect(hp_by_stage[2], 179.398, tol={"rel": 5e-3},
       name="3 stages ~ 179.4 HP per MMscf/d",
       hint="r_per_stage = 20**(1/3) ~ 2.71.")
expect(hp_by_stage[3], 174.414, tol={"rel": 5e-3},
       name="4 stages ~ 174.4 HP per MMscf/d",
       hint="r_per_stage = 20**(1/4) ~ 2.11.")

# ── Single-stage discharge runs dangerously hot ─────────────────────────
expect(tdisch1, 579.6, tol={"abs": 1.0},
       name="single-stage discharge ~ 580 deg F (too hot for one cylinder)",
       hint="T_discharge_F = (T_suction_F + 459.67) * r**((k-1)/k) - 459.67, with r = 20.")
