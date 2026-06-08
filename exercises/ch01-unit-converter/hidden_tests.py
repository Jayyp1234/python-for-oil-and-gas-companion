# Sanity-check the SG value matches the published 35° API → SG ≈ 0.8498.
expect(sg, 0.8498, tol={"abs": 1e-3}, name="sg matches 35° API ≈ 0.8498")

# Type checks: each variable must be a number, not None or a string.
for name in ("p_kpa", "depth_m", "vol_m3", "rho_kgm3", "sg", "api_back"):
    val = globals().get(name)
    expect_true(isinstance(val, (int, float)),
                name=f"{name} is numeric",
                hint="Did you forget to assign a value?")
