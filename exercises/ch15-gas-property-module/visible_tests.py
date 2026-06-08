import numpy as np

# ── Structure: the table builder exists and the frame is the right shape ─
expect_true(callable(gas_property_table), name="gas_property_table is a function")
expect_true(props is not None and props.shape[0] == 3,
            name="props has one row per pressure (3 rows)",
            hint="Loop over P_range and append one dict per pressure.")

_expected_cols = ["P (psia)", "Z", "Bg (rcf/scf)", "rho (lb/ft3)", "mu (cp)", "cg (1/psi)"]
for _c in _expected_cols:
    expect_true(_c in props.columns,
                name=f"column '{_c}' is present",
                hint="Match the column names EXACTLY, including units in parentheses.")

# ── Validation against the chapter's published 0.70-gravity / 250 F case ─
# These are the numbers the book asks you to reproduce.
expect(z_2000, 0.9145, tol={"abs": 0.003},
       name="Z at 2000 psia ~ 0.9145 (DAK, 0.70 gravity, 250 F)",
       hint="Z = z_factor_DAK(P / Ppc, Tpr) with Tpr = (250 + 459.67) / Tpc.")
expect(bg_2000, 0.009173, tol={"rel": 1e-3},
       name="Bg at 2000 psia ~ 0.009173 rcf/scf",
       hint="Bg = gas_fvf(P, T_F, Z) -- reservoir cubic feet per scf.")
expect(rho_4000, 11.054, tol={"rel": 1e-3},
       name="rho at 4000 psia ~ 11.054 lb/ft3",
       hint="rho = gas_density(P, T_F, Z, gamma_g) for the SECOND row (P = 4000).")

# ── Viscosity column is physical: positive and ~0.01-0.05 cp ────────────
_mu = np.asarray(props["mu (cp)"], dtype=float)
expect_true(np.all(_mu > 0.0),
            name="all gas viscosities are positive")
expect_true(np.all((_mu > 0.005) & (_mu < 0.05)),
            name="gas viscosities are field-realistic (~0.01-0.05 cp)",
            hint="Lee-Gonzalez-Eakin returns cp; values should be a few hundredths.")
