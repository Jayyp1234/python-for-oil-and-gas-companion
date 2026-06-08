## Exercise 15.3: Gas Material Balance
For a volumetric gas reservoir (no water influx), the P/Z plot is linear: P/Z = (Pi/Zi)(1 - Gp/G). Given initial pressure 4,500 psia, temperature 220°F, and the following production data, estimate the original gas in place (G) and remaining reserves:

| Gp (Bscf) | P (psia) |
|:-:|:-:|
| 0 | 4,500 |
| 5 | 4,100 |
| 12 | 3,600 |
| 20 | 3,050 |
| 30 | 2,400 |

---

The classic depletion diagnostic for a **volumetric** gas reservoir (no water
influx, no rock compaction worth modelling) is the **P/Z plot**. Plot
`P/Z` against cumulative gas produced `Gp` and the points fall on a straight
line:

$$\frac{P}{Z} = \frac{P_i}{Z_i}\left(1 - \frac{G_p}{G}\right)$$

The intercept is `Pi/Zi` and the line hits zero `P/Z` exactly when `Gp = G`,
the **original gas in place (OGIP)**. So OGIP is just `-intercept / slope` of the
fitted line: extrapolate the depletion trend to abandonment and read off how
much gas the reservoir ever held.

The verified Sutton pseudo-critical correlation `pseudo_critical_properties` and
the Dranchuk-Abou-Kassem Z-factor solver `z_factor_DAK` are embedded for you;
**do not modify them or re-derive the physics.**

Write `gas_ogip(Gp_bscf, P_psia, T_F, gamma_g)` returning a `dict`:

1. `Ppc, Tpc = pseudo_critical_properties(gamma_g)` and
   `Tpr = (T_F + 459.67) / Tpc` (reservoir temperature is isothermal, so `Tpr`
   is the same for every point).
2. For each pressure `P` in `P_psia`, compute the reduced pressure
   `Ppr = P / Ppc`, get `Z = z_factor_DAK(Ppr, Tpr)`, and form `P / Z`.
3. Fit a straight line of `P/Z` versus `Gp` with `numpy.polyfit(Gp_bscf, PZ, 1)`,
   which returns `(slope, intercept)`. The slope is **negative** (depletion);
   the intercept is `Pi/Zi`.
4. OGIP is `G = -intercept / slope` (Bscf).

Return a dict with EXACTLY these keys:

- `'G_bscf'`: OGIP `G` (float, Bscf)
- `'PiZi'`: the fitted intercept `Pi/Zi` (float)
- `'slope'`: the fitted slope (float, negative)
- `'PZ'`: the list of `P/Z` values, one per input pressure

Embedded constants and the call the tests read:

```python
GP = [0.0, 5.0, 12.0, 20.0, 30.0]      # cumulative produced, Bscf
P  = [4500.0, 4100.0, 3600.0, 3050.0, 2400.0]  # reservoir pressure, psia
T_F = 220.0                             # reservoir temperature, deg F
GAMMA_G = 0.65                          # gas specific gravity (air = 1)

mb = gas_ogip(GP, P, T_F, GAMMA_G)
ogip_bscf = mb['G_bscf']
remaining_bscf = ogip_bscf - GP[-1]     # reserves left after the last Gp
```

> **Think about it:** the line *must* slope downward; produce gas, pressure
> drops, so `P/Z` falls. OGIP has to come out larger than anything you have
> already produced (`GP[-1] = 30` Bscf), and the remaining reserves are simply
> what is left between today's `Gp` and the extrapolated `G`. Why does using
> `P/Z` instead of raw `P` make the depletion trend a straight line you can
> safely extrapolate?
