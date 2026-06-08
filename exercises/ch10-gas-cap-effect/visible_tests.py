import numpy as np

# ── The result dict carries the three comparison keys. ───────────────────
_required = {"n_with_cap", "n_no_cap", "overestimate"}
expect_true(_required <= set(result),
            name="result has n_with_cap, n_no_cap, overestimate")

# ── mbe_terms returns the four named length-6 arrays. ────────────────────
_t = mbe_terms()
expect_true({"F", "Eo", "Eg", "Efw"} <= set(_t),
            name="mbe_terms returns F, Eo, Eg, Efw")
expect(len(np.asarray(_t["Eg"])), 6, name="Eg has all 6 pressure points")

# ── Gas-cap expansion Eg is positive and GROWS as Bg rises. ──────────────
_Eg = np.asarray(_t["Eg"], float)
expect_true(np.all(_Eg[1:] > 0.0),
            name="Eg > 0 once pressure drops (gas cap expands)",
            hint="Eg = Boi/Bgi*(Bg - Bgi); Bg rises below Pi so Eg climbs.")
expect_true(np.all(np.diff(_Eg) > 0.0),
            name="Eg grows monotonically with declining pressure")

# ── Ignoring the gas cap recovers the ~50 MM STB depletion-style slope. ──
expect(result["n_no_cap"], 50_000_000.0, tol={"rel": 0.01},
       name="no-cap OOIP ≈ 50,000,000 STB",
       hint="With m=0, F vs (Eo+Efw) through the origin is the pure-oil fit.")

# ── Booking the gas cap pulls OOIP DOWN - a smaller, honest number. ──────
expect(result["n_with_cap"], 6_549_235.0, tol={"rel": 0.01},
       name="with-cap OOIP ≈ 6.55 MM STB")
expect_true(result["n_with_cap"] < result["n_no_cap"],
            name="including the gas cap gives a SMALLER OOIP",
            hint="Adding m*Eg enlarges x, so the slope (N) of F vs x falls.")

# ── overestimate is exactly the gap the no-cap fit over-books. ───────────
expect(result["overestimate"], result["n_no_cap"] - result["n_with_cap"],
       tol={"rel": 1e-9},
       name="overestimate = n_no_cap - n_with_cap")
expect_true(result["overestimate"] > 0.0,
            name="ignoring a real gas cap OVERESTIMATES OOIP")
