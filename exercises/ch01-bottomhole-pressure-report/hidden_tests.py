# Verify hydro_pct via FIXTURES - easy to miscompute as hydro/total instead
# of (hydro/bhp) × 100, or to forget the multiply by 100.
for i, case in enumerate(FIXTURES):
    row = scenarios[i]
    hydro = 0.052 * case["mw"] * case["tvd"]
    bhp   = case["p_surface"] + hydro
    pct   = hydro / bhp * 100
    expect(row["hydro_pct"], pct, tol={"abs": 1e-6},
           name=f"{case['name']}: hydro_pct",
           hint="hydro_pct = hydro / bhp * 100 (note: percent, not fraction).")

# Every dict has exactly the four required keys.
required = {"name", "bhp", "hydro", "hydro_pct"}
for i, row in enumerate(scenarios):
    expect_true(required.issubset(set(row.keys())),
                name=f"scenarios[{i}] has all required keys",
                hint="Each dict must have name, bhp, hydro, hydro_pct.")
