expect_true(isinstance(scenarios, list), name="scenarios is a list")
expect(len(scenarios), 3, name="scenarios has 3 entries")

# Order matters - check the first scenario by name.
expect(scenarios[0]["name"], "Normal drilling", name="first scenario name")
expect(scenarios[2]["name"], "Shallow well",    name="third scenario name")

# Use FIXTURES (from meta.yaml) to validate every row generically.
for i, case in enumerate(FIXTURES):
    row = scenarios[i]
    hydro = 0.052 * case["mw"] * case["tvd"]
    bhp   = case["p_surface"] + hydro
    expect(row["hydro"], hydro, tol={"abs": 1e-6}, name=f"{case['name']}: hydro")
    expect(row["bhp"],   bhp,   tol={"abs": 1e-6}, name=f"{case['name']}: bhp")
