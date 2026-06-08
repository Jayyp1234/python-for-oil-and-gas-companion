import numpy as np

# terms carries the four MBE arrays, one value per pressure step.
_required = {"F", "Eo", "Eg", "Efw"}
expect_true(_required <= set(terms),
            name="terms has F, Eo, Eg, Efw")
for _k in _required:
    expect(len(np.asarray(terms[_k])), len(P_psi),
           name=f"terms['{_k}'] has one value per pressure step")

# Above the bubble point the gas term cancels, so F = Np * Bo exactly.
expect(np.asarray(terms["F"]), Np_stb * Bo, tol={"abs": 1e-6},
       name="F == Np*Bo above the bubble point",
       hint="Rp - Rs = 0 and Wp = 0, so the gas and water terms drop out.")

# Undersaturated physics: Eo = Bo - Boi, positive and rising as P drops.
expect(np.asarray(terms["Eo"]), Bo - Boi, tol={"abs": 1e-9},
       name="Eo == Bo - Boi (Rsi - Rs = 0 above Pb)")
expect_true(terms["Eo"][-1] > 0,
            name="Eo at the last step is strictly positive",
            hint="Undersaturated oil expands as P drops, so Bo rises above Boi.")
expect_true(bool(np.all(np.diff(terms["Eo"]) > 0)),
            name="Eo strictly increases with drawdown")

# Rock + connate-water expansion is positive and grows with dP.
expect_true(bool(np.all(terms["Efw"][1:] > 0)),
            name="Efw > 0 once pressure has dropped")
expect_true(bool(np.all(np.diff(terms["Efw"]) > 0)),
            name="Efw increases as dP = Pi - P grows")

# Oil expansion dominates the rock/water term at the last step.
expect(drive, "Eo", name="dominant drive term at last step is 'Eo'",
       hint="Compare Eo[-1] to Efw[-1]; for undersaturated oil Eo is far larger.")
