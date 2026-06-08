expect_true(callable(productivity_index), name="productivity_index is a function")

# Reference case: q=1200 bopd, P_e=4500, P_wf=2800 → drawdown 1700 psi
J, aof = productivity_index(1200, 4500, 2800)
expect(J, 1200 / 1700, tol={"abs": 1e-9}, name="J for reference case")
expect(aof, J * 4500,   tol={"abs": 1e-6}, name="AOF = J * P_e")

# Higher drawdown → lower J for the same rate.
J_low, _ = productivity_index(1200, 5000, 2000)   # drawdown 3000 psi
expect_true(J_low < J,
            name="J decreases when drawdown grows for the same rate",
            hint="J = rate / (P_e - P_wf); a bigger denominator makes J smaller.")
