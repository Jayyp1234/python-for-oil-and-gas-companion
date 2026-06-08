import numpy as np

# ── Shape / structure of the returned dict ──────────────────────────────
expect_true(callable(gas_ogip), name="gas_ogip is a function")
expect_true(isinstance(mb, dict), name="gas_ogip returns a dict")
expect_true(
    all(k in mb for k in ("G_bscf", "PiZi", "slope", "PZ")),
    name="dict has keys G_bscf, PiZi, slope, PZ",
    hint="Return {'G_bscf':..., 'PiZi':..., 'slope':..., 'PZ':[...]}.",
)
expect_true(
    len(mb["PZ"]) == len(GP),
    name="PZ has one P/Z value per input pressure",
    hint="Append P/Z once per pressure in P_psia.",
)

# ── The P/Z column (real DAK numbers, depletion order) ──────────────────
expected_PZ = [4569.0, 4257.8, 3831.6, 3313.2, 2638.0]
for i, ev in enumerate(expected_PZ):
    expect(
        mb["PZ"][i], ev, tol={"rel": 1e-3},
        name=f"P/Z[{i}] matches DAK material-balance value",
        hint="P/Z = P / z_factor_DAK(P/Ppc, Tpr) with Tpr from (T_F+459.67)/Tpc.",
    )

# ── OGIP and intercept (the headline answers) ───────────────────────────
expect(
    ogip_bscf, 71.33, tol={"abs": 0.5},
    name="OGIP G ~ 71.3 Bscf",
    hint="G = -intercept / slope of the P/Z-vs-Gp line.",
)
expect(
    mb["PiZi"], 4582.8, tol={"abs": 5.0},
    name="Pi/Zi intercept ~ 4583",
    hint="The fitted intercept of P/Z at Gp = 0.",
)
expect(
    remaining_bscf, 41.3, tol={"abs": 0.5},
    name="remaining reserves ~ 41.3 Bscf",
    hint="remaining = OGIP - GP[-1] (the last cumulative produced).",
)

# ── Sanity relationships ────────────────────────────────────────────────
expect_true(
    mb["slope"] < 0,
    name="slope is negative (P/Z falls as gas is produced)",
    hint="Depletion makes the P/Z line slope downward.",
)
expect_true(
    ogip_bscf > GP[-1],
    name="OGIP exceeds what has already been produced",
    hint="You cannot produce more gas than the reservoir ever held.",
)
