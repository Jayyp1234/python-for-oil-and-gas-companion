# ── The benchmark exists and scores every well both ways ────────────────
expect_true(callable(benchmark), name="benchmark is a function")
expect_true(set(rows.keys()) == {"A", "B", "C", "D", "E", "F"},
            name="every well in the spec is scored")
expect_true(all({"cpf", "cpf_norm"} <= set(rows[w]) for w in rows),
            name="each well has a raw cpf and a difficulty-normalised cpf")

# ── The two rankings DISAGREE -- that is the whole point ─────────────────
expect_true(raw_worst == "B",
            name="raw cost/ft wrongly flags well B (just the hardest hole)",
            hint="raw_worst = max(rows, key=lambda w: rows[w]['cpf']).")
expect_true(norm_worst == "E",
            name="difficulty-normalised, the real underperformer is well E",
            hint="norm_worst = max(rows, key=lambda w: rows[w]['cpf_norm']).")
expect_true(raw_worst != norm_worst,
            name="raw and normalised rankings name DIFFERENT wells -- the lesson")

# ── Verified cost numbers (chapter values) ──────────────────────────────
expect(rows["B"]["cpf"], 389, tol={"abs": 2},
       name="well B raw cost/ft ~ $389 (highest raw -- deep and hard)")
expect(rows["E"]["cpf_norm"], 315.7, tol={"abs": 2},
       name="well E normalised cost/ft ~ 316 (highest once difficulty is removed)")
expect(rows["D"]["cpf_norm"], 151.9, tol={"abs": 2},
       name="well D has the LOWEST normalised cost/ft -- the technical limit",
       hint="The deepest, hardest hole was actually drilled best.")

# ── E is genuinely worst on the controllable measure ────────────────────
expect_true(rows["E"]["cpf_norm"] > rows["B"]["cpf_norm"],
            name="E's normalised cost/ft exceeds B's -- inefficiency, not depth",
            hint="B's raw cost is high because of hardness; E's normalised cost is high because of how it was drilled.")
