## Exercise 15.1: Z-Factor Sensitivity
Calculate and plot Z vs. pressure (100–10,000 psia) for gas gravities of 0.55, 0.65, 0.75, and 0.85 at 200°F. How does gas composition (heavier = higher SG) affect the Z-factor behaviour?

---

You'll build the **Z-factor sensitivity sweep** for a typical Niger Delta dry-gas
stream on OML 58. The gas compressibility factor `Z` controls everything
downstream (`Bg`, gas-in-place, deliverability), so getting its shape right is
the foundation of the whole gas-engineering chapter.

The two verified chapter functions are embedded for you; **do not modify them or
re-derive the physics.** `pseudo_critical_properties(gas_sg)` returns the Sutton
(1985) pseudo-criticals `(Ppc, Tpc)`, and `z_factor_DAK(Ppr, Tpr)` solves the
eleven-coefficient Dranchuk–Abou-Kassem equation for `Z` at a reduced-coordinate
pair.

Your job is the thin wrapper that turns real field pressures into a Z curve:

1. Write `z_curve(gas_sg, T_F, pressures)`:
   - Get `Ppc, Tpc = pseudo_critical_properties(gas_sg)`.
   - Convert the reservoir temperature to a pseudo-reduced temperature:
     `Tpr = (T_F + 459.67) / Tpc` (Rankine over pseudo-critical temperature).
   - For each pressure `P` in `pressures`, the pseudo-reduced pressure is
     `Ppr = P / Ppc`; evaluate `z_factor_DAK(Ppr, Tpr)`.
   - Return a **numpy array** of the `Z` values, one per input pressure.

2. Using the embedded constants `T_F = 200.0` (deg F),
   `GRAVITIES = [0.55, 0.65, 0.75, 0.85]`, and
   `PRESSURES = np.array([1000.0, 3000.0, 5000.0, 8000.0, 10000.0])`:
   - Assign `z_sg65 = z_curve(0.65, T_F, PRESSURES)`: the 5-element Z array for
     the 0.65-gravity gas.
   - Sweep a fine pressure grid `np.arange(100.0, 10001.0, 100.0)` for the
     **0.85**-gravity gas at 200 deg F and assign
     `min_z_sg85 = float(...)`: the **minimum** Z over that sweep, i.e. the
     deepest point of the Z dip.

> **Think about it:** the Z curve is *not* monotonic; it dips below 1 at
> low-to-mid pressure (real-gas attraction wins) and then climbs above 1 at high
> pressure (repulsion / reduced volume wins). A heavier gas (higher gravity) has
> a lower pseudo-critical temperature, so at fixed reservoir temperature its `Tpr`
> is smaller and it dips deeper. Why does the *mean* reservoir temperature, not
> the absolute pressure, decide how far the curve sags?
