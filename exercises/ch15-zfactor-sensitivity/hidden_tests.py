import numpy as np

# ── Fresh inputs: gravities AND pressures the visible test never touched ──
# A solution that returns a hardcoded 5-element array cannot answer these.
_z055 = z_curve(0.55, 200.0, [2000.0, 6000.0])
_z075 = z_curve(0.75, 200.0, [2000.0, 6000.0])
expect_true(len(_z055) == 2 and len(_z075) == 2,
            name="fresh inputs: z_curve returns one Z per pressure")
expect(float(_z055[0]), 0.9283, tol={"rel": 1e-3},
       name="fresh sg=0.55 @ 2000 psia matches DAK")
expect(float(_z055[1]), 1.0845, tol={"rel": 1e-3},
       name="fresh sg=0.55 @ 6000 psia matches DAK")
expect(float(_z075[0]), 0.8624, tol={"rel": 1e-3},
       name="fresh sg=0.75 @ 2000 psia matches DAK")
expect(float(_z075[1]), 1.0787, tol={"rel": 1e-3},
       name="fresh sg=0.75 @ 6000 psia matches DAK")


# ── Independent recompute of the reduced coordinates ─────────────────────
# Re-derive Ppc/Tpc inline from the Sutton formulas (NOT via the embedded
# helper) and confirm z_curve reproduces z_factor_DAK on those coords. This
# checks the wrapper's Ppr/Tpr math independently of pseudo_critical_properties.
def _sutton(sg):
    Ppc = 756.8 - 131.0 * sg - 3.6 * sg**2
    Tpc = 169.2 + 349.5 * sg - 74.0 * sg**2
    return Ppc, Tpc

_sg, _P = 0.70, np.array([1500.0, 4500.0, 9000.0])   # all-new gravity + pressures
_Ppc, _Tpc = _sutton(_sg)
_Tpr = (200.0 + 459.67) / _Tpc
_ref = np.array([z_factor_DAK(p / _Ppc, _Tpr) for p in _P])
_got = np.asarray(z_curve(_sg, 200.0, _P), dtype=float)
expect_true(np.allclose(_got, _ref, rtol=1e-3),
            name="z_curve matches z_factor_DAK on independently-derived reduced coords",
            hint="Tpr must use (T_F + 459.67); Ppr must be P/Ppc.")


# ── Closed-form sanity: ideal-gas limit (does NOT call z_factor_DAK) ──────
# At very low pressure (Ppr ~ 0.08) real gas behaves ideally, so Z -> 1.
# This anchor is a known physical limit, independent of the DAK solver.
_z_low = float(z_curve(0.85, 200.0, [50.0])[0])     # Ppr ~ 0.078
expect(_z_low, 1.0, tol={"abs": 0.03},
       name="ideal-gas limit: Z -> 1 at 50 psia (Ppr ~ 0.08)",
       hint="As pressure -> 0 the gas is ideal and Z approaches 1.0.")


# ── Physical relationship 1: heavier gas dips lower at fixed pressure ─────
# Lower Tpc (heavier gas) -> smaller Tpr at fixed T -> deeper Z dip.
# At 3000 psia, Z must decrease MONOTONICALLY with gravity.
_z_at_3000 = [float(z_curve(sg, 200.0, [3000.0])[0]) for sg in (0.55, 0.65, 0.75, 0.85)]
expect_true(_z_at_3000[0] > _z_at_3000[1] > _z_at_3000[2] > _z_at_3000[3],
            name="Z at 3000 psia decreases monotonically with gas gravity",
            hint="Heavier gas (higher SG) has lower Tpr and dips deeper.")


# ── Physical relationship 2: dip-then-rise (curve is non-monotonic in P) ──
# For every gravity the Z curve sags below 1 then climbs above 1 at high P,
# so Z at 10000 psia must exceed Z at 3000 psia. A constant-return fails this.
for sg in (0.55, 0.65, 0.75, 0.85):
    _zc = z_curve(sg, 200.0, [3000.0, 10000.0])
    expect_true(float(_zc[1]) > float(_zc[0]),
                name=f"sg={sg}: Z rebounds upward by 10000 psia (dip then rise)",
                hint="High pressure pushes Z back above 1 - the curve is U-shaped.")


# ── Physical relationship 3: the dip minimum is sub-unity but not collapsed ─
expect_true(0.5 < min_z_sg85 < 1.0,
            name="min_z_sg85 is a genuine sub-unity dip (0.5 < Z < 1.0)",
            hint="The deepest point of the Z curve sits below 1 but well above 0.5.")
