# ── The economics function exists and reproduces the chapter's base case ──
expect_true(callable(field_npv), name="field_npv is a function")
expect(field_npv(75), 341, tol={"abs": 1.5},
       name="field NPV at $75/bbl ~ $341 MM (the base case)",
       hint="Sum npv_of(*FITS[w], 75) over the wells and divide by 1e6.")
expect(field_npv(55), 216, tol={"abs": 1.5},
       name="field NPV at $55/bbl ~ $216 MM (the stress case)")
expect(field_npv(50), 185, tol={"abs": 1.5},
       name="field NPV at $50/bbl ~ $185 MM")

# ── NPV falls as the oil price falls (revenue is linear in price) ────────
expect_true(field_npv(75) > field_npv(55) > field_npv(45),
            name="field NPV drops monotonically as oil price drops",
            hint="Lower price -> lower revenue -> lower NPV; fixed costs do not move.")

# ── Break-even oil price and the hurdle check ───────────────────────────
expect(breakeven, 21, tol={"abs": 1},
       name="break-even oil price ~ $21/bbl",
       hint="breakeven = min(p for p in range(10, 80) if field_npv(p) > 0).")
expect_true(clears_50 is True,
            name="the development clears a $50/bbl hurdle (NPV still positive)",
            hint="clears_50 = bool(field_npv(50) > 0); $185 MM > 0.")
